"""构建 SnowMod v6.5 离线套件。只读取已登记镜像，不调用 FPT。"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import sys
from datetime import datetime, timezone

if __package__:
    from .hardware import load_catalog
    from . import board_metadata as bm
else:
    from hardware import load_catalog
    import board_metadata as bm

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMMON = ROOT / "common"
TOOLS = ("fptw64.exe", "idrvdll32e.dll", "pmxdll32e.dll", "fparts.txt")
M = 1024 * 1024
FLASH_BAT = "一键刷写BIOS.bat"
COMPAT_BAT = "兼容性体检.bat"
STAGE_TOOLS = (
    "运行态诊断.bat",
    "鸡血超频检测.bat",
    "微码开关工具.bat",
    "性能模式切换.bat",
    "分线程测试.bat",
)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def allowed(name):
    return bool(re.fullmatch(r"[A-Za-z0-9][\w.-]*(?:_8M\.bin|\.ROM)", name, re.ASCII)
                and not re.search(r"backup|verify|tmp|temp|diag|dump|recovery|^bak", name, re.I))


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


def bios_region(data, allow_zero_start=False):
    # Intel IFD FLMAP0.FRBA 以 16 字节为单位，FREG1 的上限包含最后一页。
    if len(data) != 16*M or data[16:20] != bytes.fromhex("5aa5f00f"):
        raise ValueError("Invalid Intel descriptor")
    table = data[22] << 4
    if table < 32 or table + 20 > 4096:
        raise ValueError("Invalid FRBA")
    reg = int.from_bytes(data[table+4:table+8], "little")
    start, end = (reg & 0xffff)*4096, ((reg >> 16)+1)*4096
    if not ((0 <= start if allow_zero_start else 0 < start) and start < end == len(data)):
        raise ValueError("Invalid BIOS range")
    return start, end


def config(entry, tag, *, image_root=None, hardware_by_id=None):
    board = entry["board"]
    meta_errs = bm.validate_entry(entry, require_reviewed=True)
    if meta_errs:
        raise ValueError("Invalid board metadata: " + "; ".join(meta_errs))
    if hardware_by_id is None:
        hardware_by_id = load_catalog(COMMON, json.loads((COMMON/"boards.json").read_bytes())["boards"])
    folder = (image_root or ROOT) / board
    images = entry["images"]
    pc = entry["flash_precheck"]
    bios = images["all_8m"]
    rom = images["all_rom"]
    programmer = bool(entry.get("programmer_only"))
    if programmer == bool(bios) or not (bios or rom):
        raise ValueError(board + ": inconsistent layout")
    variants = []
    seen = set()
    for name in bios + rom:
        if not allowed(name) or name.lower() in seen:
            raise ValueError(f"{board}: invalid image {name}")
        seen.add(name.lower())
        path = folder / name
        size = path.stat().st_size
        region = "bios_8m" if name in bios else "full_rom"
        if path.is_symlink() or size != (8 if name in bios else 16)*M or (name in bios) != name.lower().endswith("_8m.bin"):
            raise ValueError(str(path))
        content = path.read_bytes()
        if not entry["fid"] or entry["fid"].encode("ascii") not in content:
            raise ValueError(f"{path}: missing FID marker")
        default = bool(re.search(r"_DEF[_.]", name, re.I))
        role = region + ("_default" if default else "_primary" if name in bios else "")
        variants.append(dict(name=name, size=size, role=role, sha256=hashlib.sha256(content).hexdigest(),
                             url=f"https://github.com/snow930/SnowMod-X99BIOS/releases/download/{tag}/{name}"))
    indexed = {v["name"]: v for v in variants}
    for name in rom:
        raw = (folder/name).read_bytes()
        start, end = bios_region(raw, allow_zero_start=programmer)
        v = indexed[name]
        v.update(biosOffset=start, biosSize=end-start)
        if programmer:
            continue
        pair = pathlib.Path(name).stem + "_8M.bin"
        if start != 8*M or pair not in indexed or hashlib.sha256(raw[start:end]).hexdigest() != indexed[pair]["sha256"]:
            raise ValueError(f"{folder/name}: missing or inconsistent BIOS pair")
        v["biosName"] = pair
        v["prefixSha256"] = hashlib.sha256(raw[:start]).hexdigest()
    policy = dict(programmerOnly=programmer, biosOnly=bool(bios),
                  full=False, windowsFull=bool(rom and not programmer and entry.get("allow_full") is True
                         and not pc["shared_fid_siblings"] and pc["expected_product_regex"]
                         and pc["expected_product_regex"].upper() not in ("X99","X99M")))
    result = dict(id=board, name=board, fid=entry["fid"], status=entry["status"],
                  sockets=pc["expected_sockets"], expectedMemory=pc["expected_memory"],
                  expectedProductRegex=pc["expected_product_regex"], sharedFidSiblings=pc["shared_fid_siblings"],
                  pcbCheckNote=pc["pcb_check_note"], flash=policy, variants=variants)
    compat_fids = list(pc.get("compatible_fids") or [])
    if compat_fids:
        result["compatibleFids"] = compat_fids
    for k in ("product_regex", "version_regex", "bios_date"):
        result["danger" + k.title().replace("_","")] = pc["danger_"+k]
    if bios:
        profiles = []
        for tool in [{"folder": ".", "pch": []}] + entry.get("windows_tools", []):
            sub = tool["folder"]
            if profiles and (not re.fullmatch(r"tools/[\w-]+", sub) or not tool["pch"]):
                raise ValueError(sub)
            files = {p.name.lower(): p for p in (folder/sub).iterdir()}
            hashes = {files[n].name: digest(files[n]) for n in TOOLS}
            if sub != ".":
                catalog = json.loads((COMMON/"fpt-catalog.json").read_bytes())
                approved = next((x for x in catalog if x["id"] == tool.get("catalog")), None)
                if not approved or not tool.get("verified_on") or not all(re.fullmatch("[0-9A-F]{4}", i) for i in tool["pch"]):
                    raise ValueError("Missing verified tool mapping")
                known = {i["path"].split("/")[1].lower():i["sha256"] for i in approved["files"] if i["path"].startswith("win64/")}
                if known != {n.lower():v for n,v in hashes.items()}:
                    raise ValueError("Tool set mismatch")
            profiles.append(dict(folder=sub, pch=tool["pch"], hashes=hashes))
        result["tools"] = profiles
    # 只附加选板资料，绝不覆盖刷写策略、镜像、工具或身份字段。
    if board in hardware_by_id:
        result["hardware"] = hardware_by_id[board]
    return result


def stage(cfg, dest, rom_only=False):
    folder = ROOT / cfg["id"]
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError("stage must be empty")
    paired = {v.get("biosName") for v in cfg["variants"]} if rom_only else set()
    shutil.copyfile(ROOT/"tools"/COMPAT_BAT, dest/COMPAT_BAT)
    names = ["board.json", "README.md", "README_EN.md"] + [v["name"] for v in cfg["variants"] if v["name"] not in paired]
    if (folder / "ReBarState.exe").is_file():
        names.append("ReBarState.exe")
    if cfg["flash"]["biosOnly"]:
        names += [FLASH_BAT, "fpt.exe"]
        names += [p.name for p in folder.glob("X_*.bat") if re.fullmatch(r"X_[A-Za-z0-9_.-]+\.bat", p.name)
                  and not re.search("tmp|verify|diag|temp|(?<!NO)backup", p.name, re.I)]
        for tool in cfg["tools"]:
            names += [pathlib.Path(tool["folder"])/n for n in tool["hashes"]]
        for name in STAGE_TOOLS:
            shutil.copyfile(ROOT/"tools"/name, dest/name)
    for n in names:
        (dest/n).parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(folder/n, dest/n)


def source(name):
    return (COMMON / ("flash-" + name)).read_text(encoding="utf8") + "\n"


def windows_template():
    script = source("header.bat.in") + source("core.ps1") + source("compat.ps1") + source("menu.ps1").replace("# HARDWARE", source("hardware.ps1"))
    if "\ufeff" in script:
        raise ValueError("UTF-8 BOM not allowed in flash template")
    return script.replace("\n", "\r\n").encode()


def build(board=None, check=False, output=None, dry=False, rom_only=False):
    boards_data = json.loads((COMMON/"boards.json").read_bytes())
    bm.validate_manifest(boards_data, require_reviewed=True, check_top_level=False)
    entries = boards_data["boards"]
    hardware_by_id = load_catalog(COMMON, entries)
    workflow = (ROOT/".github/workflows/build-flash-kits.yml").read_text(encoding="utf8")
    tags = {b:t for t,b in re.findall(r'package_and_upload "([^"]+)" "([^"]+)"', workflow)}
    if len(tags) != len(set(tags.values())) or len(tags) != len(entries) or set(tags) != {e["board"] for e in entries}:
        raise ValueError("CI and board list differ")
    if board and board not in tags:
        raise ValueError(board)
    template = windows_template()
    index = ROOT/"manifest.json"
    manifest = json.loads(index.read_bytes())
    existing = {b["id"]:b for b in manifest["boards"]}
    changes = []
    def sync(path, data):
        actual = path.read_bytes() if path.exists() else b""
        if path.suffix != ".bat":
            actual = actual.replace(b"\r\n", b"\n")
        if actual != data:
            changes.append(str(path.relative_to(ROOT)))
            if not (check or dry):
                path.write_bytes(data)
    shell = source("header.bat.in")
    header = shell[:shell.index("fltmc")] + shell[shell.index("powershell -NoProfile -ExecutionPolicy"):]
    checker = (header.replace("Flash Kit", "Compatibility Check")
               .replace("SnowMod X99 BIOS 刷写套件 v6.5", "SnowMod X99 兼容性体检 v6.5")
               + source("compat.ps1") + source("readonly.ps1"))
    sync(ROOT/"tools"/COMPAT_BAT, checker.replace("\n", "\r\n").encode())
    for e in entries:
        key = e["board"]
        if board and key != board:
            continue
        cfg = config(e, tags[key], hardware_by_id=hardware_by_id)
        folder = ROOT/key
        sync(folder/"board.json", encode(cfg))
        if cfg["flash"]["biosOnly"]:
            sync(folder/FLASH_BAT, template)
        existing[key] = {k:v for k,v in cfg.items() if k != "tools"}
        if output and not dry and not (check and changes):
            stage(cfg, output if board else output/key, rom_only)
    new = [existing[e["board"]] for e in entries]
    if manifest["boards"] != new or manifest["boardCount"] != len(new):
        manifest.update(boards=new, boardCount=len(new), generatedAt=datetime.now(timezone.utc).isoformat())
        sync(index, encode(manifest))
    print(f"{board or len(entries)}: {len(changes)} changed", changes[:5])
    if check and changes:
        raise SystemExit("stale kit")


def sync_gui_manifest(gui_dir: pathlib.Path, check: bool = False) -> bool:
    target = gui_dir/"manifest.json"
    source = ROOT/"manifest.json"
    same = target.is_file() and json.loads(target.read_bytes()) == json.loads(source.read_bytes())
    if check:
        if not same:
            raise SystemExit("stale GUI manifest")
        return False
    if same:
        return False
    shutil.copyfile(source, target)
    return True


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--board")
    p.add_argument("--register", nargs="+")
    p.add_argument("--gui", type=pathlib.Path, help="同步 GUI 内置索引，或与 --check 一起核验")
    p.add_argument("--no-gui-sync", action="store_true", help="跳过自动同步同级 SnowMod-X99-Safe-Flasher/source/manifest.json")
    p.add_argument("--rom-only", action="store_true")
    p.add_argument("--stage", type=pathlib.Path)
    p.add_argument("--check", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    if a.gui and a.register:
        p.error("Run --gui separately after registration")
    if a.register:
        if not a.board or a.check or a.dry_run or a.stage:
            p.error("--register requires --board only")
        path = COMMON / "boards.json"
        data = json.loads(path.read_bytes())
        entry = next(e for e in data["boards"] if e["board"] == a.board)
        for name in a.register:
            if not allowed(name):
                p.error("Invalid firmware name")
            group = "all_rom" if name.endswith(".ROM") else "all_8m"
            if name not in entry["images"][group]:
                entry["images"][group].append(name)
        bm.validate_manifest(data, require_reviewed=True, check_top_level=False)
        config(entry, "validate")
        path.write_bytes(encode(data))
    if a.gui and (a.board or a.dry_run or not (a.gui/"src-tauri/src/manifest.rs").is_file()):
        p.error("--gui requires full build and GUI source directory")
    if a.rom_only and not a.stage:
        p.error("--rom-only requires --stage")
    build(a.board, a.check, a.stage, a.dry_run, a.rom_only)
    if a.gui:
        compat = (COMMON/"flash-compat.ps1").read_text(encoding="utf8")
        shared = compat.split("function Show-CompatReport")[0] + "function Get-CompatIntegrity" + compat.split("function Get-CompatIntegrity")[1]
        helper = a.gui/"src-tauri/src/compat.ps1"
        if a.check:
            if helper.read_text(encoding="utf8") != shared:
                raise SystemExit("stale GUI compat.ps1")
        else:
            helper.write_text(shared, encoding="utf8", newline="\n")
        sync_gui_manifest(a.gui, check=a.check)
    elif not a.check and not a.dry_run and not a.no_gui_sync:
        default_gui = ROOT.parent/"SnowMod-X99-Safe-Flasher"/"source"
        if (default_gui/"src-tauri/src/manifest.rs").is_file():
            if sync_gui_manifest(default_gui, check=False):
                print(f"auto-synced GUI manifest: {default_gui/'manifest.json'}")
