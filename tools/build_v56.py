"""从已登记镜像构建独立 v5.6 候选，禁止覆盖仓库原件。"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import shutil
import uuid
import zipfile
import flash_kit as kit
import tempfile

import upgrade_v55 as v
from upgrade_v55 import ac, ad, bp, cr, u51, xbl


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def package(folder, out, tmp, label="RC4", make_zip=False):
    """将已登记的本地候选套件直接写入单层板卡目录，仅在显式开启 make_zip 时另行打包。"""
    board = folder.name
    entry = v.load_board_meta(board)
    source = json.loads((folder/"board.json").read_bytes())
    require(source["flash"]["biosOnly"] and not source["flash"]["programmerOnly"],board)
    stage = tmp/"local"/board
    stage.mkdir(parents=True)
    for profile in source["tools"]:
        for name, expected in profile["hashes"].items():
            rel = pathlib.Path(profile["folder"])/name
            require(not rel.is_absolute() and ".." not in rel.parts and
                    name.lower() in kit.TOOLS and kit.digest(folder/rel)==expected,rel)
            (stage/rel).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(folder/rel,stage/rel)
    variant_names = {variant["name"] for variant in source["variants"]}
    for variant in source["variants"]:
        name = variant["name"]
        require(kit.allowed(name), name)
        shutil.copyfile(out/name,stage/name)
    cfg = kit.config(entry,None,image_root=stage.parent)
    require(cfg["tools"]==source["tools"],"tool mapping changed")
    cfg["flash"]["windowsFull"] = False
    for variant in cfg["variants"]:
        variant.pop("url",None)
    (stage/"board.json").write_bytes(kit.encode(cfg))
    script = kit.windows_template()
    require(script==(folder/kit.FLASH_BAT).read_bytes(),"out-of-date Windows entry")
    (stage/kit.FLASH_BAT).write_bytes(script)
    for name in (kit.COMPAT_BAT,"性能模式切换.bat","分线程测试.bat","运行态诊断.bat","鸡血超频检测.bat"):
        shutil.copyfile(v.ROOT/"tools"/name,stage/name)
    shutil.copyfile(v.ROOT/"docs"/"v5.6.md",stage/"v5.6.md")
    for p in sorted(stage.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(stage)
        if rel.as_posix() in variant_names:
            continue
        target = out/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p,target)
    for variant in cfg["variants"]:
        if variant["size"]==8*kit.M:
            require(sha((out/variant["name"]).read_bytes())==variant["sha256"],"output image hash")
    for profile in source["tools"]:
        for name, expected in profile["hashes"].items():
            rel = pathlib.Path(profile["folder"])/name
            require(kit.digest(out/rel)==expected, f"tool hash mismatch {rel}")
    if make_zip:
        archive = out.parent/f"{board}-v5.6-{label}.zip"
        with zipfile.ZipFile(archive,"x",zipfile.ZIP_DEFLATED) as z:
            for p in sorted(stage.rglob("*")):
                # 配置保留完整备份能力，Windows 包里不提供整片目标。
                if p.is_file() and p.suffix.lower() != ".rom":
                    z.write(p,p.relative_to(stage.parent))
        with zipfile.ZipFile(archive) as z:
            require(z.testzip() is None, "zip CRC")
            for variant in cfg["variants"]:
                if variant["size"]==8*kit.M:
                    require(sha(z.read(board+"/"+variant["name"]))==variant["sha256"],"zip hash")


def build(folder, out, tmp, caches, label="RC4"):
    meta = json.loads((folder / "board.json").read_text(encoding="utf-8"))
    require(folder.name == meta["id"], "board ID mismatch")
    stock = cr.get_bak8(folder)
    baks, errors = ac.extract_modules(stock)
    require(not errors, errors)
    size = cr.get_intelsetup_size(stock)
    offsets = v.resolve_intel_offsets(size, v.load_board_meta(folder.name))
    require(all(offsets.get(k) == val for k, val in cr.INTEL_SETUP_PROFILES[size].items()),
            "IntelSetup offsets require dedicated profile")
    variants = {item["name"]: item for item in meta["variants"]}
    results = []
    for src, _ in cr.find_target_8ms(folder):
        old = src.read_bytes()
        require(sha(old) == variants[src.name]["sha256"], f"source hash mismatch {src}")
        modules, errors = ac.extract_modules(old)
        require(not errors, errors)
        info = ac.analyze_a134(modules[ac.GUID_A134]["pe"])
        tag = info["diag"]
        require(re.fullmatch(r"\w{1,24}",tag) and info["gen"].startswith(("v5.5", "v5.6")), info)
        buf = bytearray(old)
        updated = {}

        def replace(guid, pe, ui, depex):
            raw = uuid.UUID(guid).bytes_le
            body = cr.build_sections([(0x13,depex),(0x10,pe),(0x15,(ui+"\0").encode("utf-16le"))])
            cr.replace_or_relocate_ffs(buf,raw,cr.build_ffs(raw,7,0,body,state=0xF8))
            updated[guid] = pe

        replace(ac.GUID_A134,cr.compile_a134(size,tag,caches[0],tmp),"A134C001",cr.A134_DEPEX)
        if ac.GUID_MPALL in modules:
            ui = modules[ac.GUID_MPALL]["ui"]
            replace(ac.GUID_MPALL,u51.compile_mpall(size,ui.removesuffix("MpAll"),caches[1],tmp),
                    ui,cr.A134_DEPEX)
        elif meta["sockets"] > 1:
            raise ValueError("dual socket companion missing")
        brand = v.make_v55_brand(bp._extract_brand_fields(modules[ac.GUID_BRAND]["pe"]),folder.name,
                                 "v5.6",datetime.date.today().strftime("%m/%d/%Y"))
        replace(ac.GUID_BRAND,u51.compile_brand(brand,caches[2],tmp),"SnowModBrandDxe",u51.BRAND_DEPEX)
        u51.inject_a134s3pei(buf,u51.compile_a134s3_base(size,caches[3],tmp))
        cr.normalize_fvs_pads_and_alignment(buf)
        data = bytes(buf)
        require(len(data)==8388608 and data[:0x80000]==old[:0x80000],"size or NVRAM changed")
        post, errors = ac.extract_modules(data)
        require(not errors,errors)
        for key,pe in updated.items():
            require(post[key]["pe"]==pe and ac.pe_checksum_valid(pe)[0], key)
        require(post.keys()==modules.keys(), "module list changed")
        require(all(post[k]==modules[k] for k in modules if k not in updated and k!=u51.GUID_A134S3),
                "unrelated module changed")
        s3 = post[u51.GUID_A134S3]["pe"]
        at = data.find(s3)
        require(at >= 0 and ac.pe_checksum_valid(s3)[0] and
                u51.pe_logical_equal(s3,u51.rebase_pe32_xip(caches[3][size],0xFF800000+at)),
                "S3 checksum or XIP base")
        require(bp._extract_brand_fields(post[ac.GUID_BRAND]["pe"])["brand_tag"].endswith("-v5.6"),
                "SMBIOS version")
        require(b"SmPerfSnap" in post[ac.GUID_A134]["pe"],"snapshot missing")
        fit, msg = ac.check_fit_and_ucode(data)
        require(fit,msg)
        errors = (u51.check_outer_depex_preserved(stock,data) +
                  ac.check_spf_integrity(stock,data,baks,post) +
                  ac.audit_nvram(stock,data,is_def="_DEF_" in src.name)["issues"])
        if "_DEF_" not in src.name:
            errors += v.verify_v55_4stores(data,offsets)
        errors += [item for item in ad.audit_rom_ffs(data) if not item["passed"]]
        require(not errors,errors)
        if not src.name.endswith(("EN_8M.bin","EN_DEF_8M.bin")):
            loc = xbl.verify_localization(data)
            require(loc["passed"],loc["issues"])
        def save(path, image):
            dest = out / path.name
            with dest.open("xb") as file:
                file.write(image)
            require(dest.read_bytes()==image,"output verification")
            results.append(dict(file=dest.name,sha256=sha(image),source=variants[path.name]["sha256"]))
        save(src,data)
        rom = src.with_name(src.name.replace("_8M.bin",".ROM"))
        if rom.exists():
            original = rom.read_bytes()
            require(sha(original)==variants[rom.name]["sha256"] and len(original)==16777216 and
                    original[8388608:]==old,"source ROM mismatch")
            save(rom,original[:8388608]+data)
        print("PASS",folder.name,src.name,tag,msg,flush=True)
    require(results, "no images")
    (out/"candidate.json").write_text(json.dumps(dict(board=folder.name,version="v5.6",
        candidate=label,hardware_tested=False,images=results),indent=2),encoding="utf-8")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("boards",nargs="+")
    parser.add_argument("--out",type=pathlib.Path,required=True)
    parser.add_argument("--kit",action="store_true",help="将 Windows 刷写套件直接写入单层板卡目录（不打包 zip）")
    parser.add_argument("--zip",action="store_true",help="配合 --kit 使用时额外生成 zip 压缩包")
    parser.add_argument("--label",default="RC4",help="候选包标签，例如 RC5")
    args = parser.parse_args()
    require(re.fullmatch(r"[A-Za-z0-9._-]{1,24}", args.label), f"invalid label {args.label}")
    require(not args.zip or args.kit, "--zip requires --kit")
    dest = args.out.resolve()
    require(not dest.is_relative_to(v.ROOT.resolve()),"choose a new directory outside repo")
    caches = [{},{},{},{}]
    with tempfile.TemporaryDirectory() as tmp:
        for name in args.boards:
            folder = (v.ROOT/name).resolve()
            require(folder.parent==v.ROOT and folder.name==name, "invalid board")
            target = dest/name
            target.mkdir(parents=True,exist_ok=False)
            build(folder,target,pathlib.Path(tmp),caches,label=args.label)
            if args.kit:
                package(folder,target,pathlib.Path(tmp),label=args.label,make_zip=args.zip)
