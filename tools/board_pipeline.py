#!/usr/bin/env python3
"""
SnowMod-X99BIOS unified manifest-driven build, relocation, sync, verify & script pipeline.

Commands:
    python tools/board_pipeline.py sync-manifest
    python tools/board_pipeline.py verify-all
    python tools/board_pipeline.py build-drivers --board <BoardDir> [--out-dir <Dir>]
    python tools/board_pipeline.py gen-flash-scripts [--board <BoardDir>] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import board_metadata as bm
import converge_roms as cr
import x99_bios_localize as xbl
import x99_rom_inspect as xri

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMON_DIR = ROOT / "common"
COMMON_SRC = COMMON_DIR / "src"
MANIFEST_PATH = COMMON_DIR / "boards.json"

def _extract_brand_fields(brand_pe: bytes) -> dict:
    strs = [s.decode("ascii", "ignore") for s in re.findall(rb"[A-Za-z0-9][A-Za-z0-9 \-_/\.\(\)\|:\+]{3,120}", brand_pe)]
    vendor = next((s for s in strs if "SnowMod-X99BIOS (" in s), "SnowMod-X99BIOS (AMI)")
    oem = next((s for s in strs if "SnowMod-X99BIOS | Build:" in s), "")
    tag = ""
    if oem:
        m = re.search(r"Build:\s*([^\s|]+)", oem)
        if m:
            tag = m.group(1)
    if not tag:
        tag = next((s for s in strs if s.startswith("SnowMod-") and " (" not in s and " |" not in s), "")
    sys_prod = next((s for s in strs if "(SnowMod-X99BIOS)" in s), "")
    bios_date = next((s for s in strs if re.fullmatch(r"\d{2}/\d{2}/\d{4}", s)), "")
    bb_ver = next((s for s in strs if " / " in s and "Build:" not in s), "")
    return {
        "brand_vendor": vendor,
        "brand_tag": tag,
        "brand_bios_date": bios_date,
        "brand_sys_product": sys_prod,
        "brand_bb_version": bb_ver,
        "brand_oem_string": oem,
    }


def _detect_rebar_info(mods: dict, baks: dict, extra_bins: list[str]) -> dict:
    has_rebar_dxe = any("rebar" in (m.get("ui") or "").lower() for m in mods.values())
    pcibus_same = mods.get(ac.GUID_PCIBUS, {}).get("pe") == baks.get(ac.GUID_PCIBUS, {}).get("pe")
    has_native_variant = any("_NATIVE_" in x for x in extra_bins)
    if has_rebar_dxe and has_native_variant:
        strategy = "hybrid_rebar_dxe_and_native"
    elif has_rebar_dxe:
        strategy = "rebar_dxe"
    elif pcibus_same:
        strategy = "native_stock_pcibus"
    else:
        strategy = "native_transplanted_pcibus"
    return {
        "strategy": strategy,
        "has_rebar_dxe": has_rebar_dxe,
        "pcibus_modified": not pcibus_same,
    }


def build_board_entry(
    bdir: pathlib.Path,
    *,
    previous: dict | None,
    allow_fid_change: bool = False,
) -> dict:
    if previous is not None and previous.get("bak_file"):
        reg_bak = bdir / previous["bak_file"]
        bak_f = reg_bak if reg_bak.is_file() else cr._find_bak_rom(bdir)
    else:
        bak_f = cr._find_bak_rom(bdir)
    bak_raw = bak_f.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw

    reg_p8m_name = ((previous or {}).get("images") or {}).get("primary_8m")
    if reg_p8m_name and (bdir / reg_p8m_name).is_file():
        p8m = bdir / reg_p8m_name
    else:
        p8m = ac.find_primary_8m(bdir)
    mod8 = p8m.read_bytes()

    fid = xri.extract_fid(bak8)
    intel_sz = cr.get_intelsetup_size(bak8)
    intel_profile = cr.INTEL_SETUP_PROFILES[intel_sz]

    ffs0 = mod8[0x48 + 0x17] if mod8[0x28:0x2C] == b"_FVH" else 0
    rs = 0x000000 if ffs0 == 0xF8 else 0x040000
    bak_std = xri.extract_stddef_vars(bak8, rs)
    mod_std = xri.extract_stddef_vars(mod8, rs)
    bs_setup = bak_std.get("Setup", b"")
    ms_setup = mod_std.get("Setup", b"")
    setup_deltas = [
        {"offset": f"0x{i:X}", "stock": bs_setup[i], "sweetspot": ms_setup[i]}
        for i in range(min(len(bs_setup), len(ms_setup)))
        if bs_setup[i] != ms_setup[i]
    ]

    mods, _ = ac.extract_modules(mod8)
    baks, _ = ac.extract_modules(bak8)

    a134_info = ac.analyze_a134(mods[ac.GUID_A134]["pe"])
    ppm_info = ac.analyze_ppm(baks[ac.GUID_PPM]["pe"], mods[ac.GUID_PPM]["pe"])
    mp_mod = mods.get(ac.GUID_MPALL)
    mp_ui = mp_mod["ui"] if mp_mod else None
    mp_prefix = mp_ui.replace("MpAll", "") if mp_ui and mp_ui.endswith("MpAll") else None

    brand_pe = mods.get(ac.GUID_BRAND, {}).get("pe") or b""
    brand_fields = _extract_brand_fields(brand_pe)

    bak_fit = xri.parse_fit_entries(bak8)
    mod_fit = xri.parse_fit_entries(mod8)
    bak_uc = [f"{u['cpuid']}:{u['rev']}" for u in bak_fit["ucodes"]]
    mod_uc = [f"{u['cpuid']}:{u['rev']}" for u in mod_fit["ucodes"]]

    from flash_kit import allowed
    bins_8m = sorted(p.name for p in bdir.glob("*_8M.bin") if allowed(p.name))
    roms = sorted(p.name for p in bdir.glob("*.ROM") if allowed(p.name))
    bat_prefix = p8m.stem.removesuffix("_8M")
    spec = xri.inspect_special_ffs(bak8)
    static_smbios = spec.get("DAF4BF89", {}).get("strings", [])[:15]

    precheck, reviewed = bm.merge_board_precheck(
        previous,
        fid=fid,
        static_smbios=static_smbios,
        shared_siblings=[],
        allow_fid_change=allow_fid_change,
    )

    readme = (bdir / "README.md").read_text(encoding="utf-8")
    status = "verified" if "✅ 已实机验证" in readme else ("community" if "✅" in readme else "untested")

    entry: dict = {
        "board": bdir.name,
        "status": status,
        "fid": fid,
        "bak_file": f"原厂底包/{bak_f.name}",
        "bak_size": len(bak_raw),
        "images": {
            "primary_8m": None,
            "def_8m": None,
            "all_8m": [],
            "all_rom": [],
        },
        "flash_script_prefix": bat_prefix,
        "sockets": precheck["expected_sockets"],
        "a134": {
            "primary_gen": "Classic" if bdir.name in cr.CLASSIC_BOARDS else "v5-C",
            "diag_tag": None if a134_info["diag"] == "-" else a134_info["diag"],
            "has_opt_v5": any("_V5_8M.bin" in x for x in bins_8m),
            "intel_setup_size": f"0x{intel_sz:04X}",
            "intel_setup_offsets": {k: f"0x{v:04X}" for k, v in intel_profile.items()},
        },
        "mp_all": {
            "enabled": mp_ui is not None,
            "module_name": mp_ui,
            "var_prefix": mp_prefix,
            "has_sa_csr": bool(mp_ui and bdir.name not in cr.CLASSIC_BOARDS),
        } if mp_ui else {"enabled": False},
        "ppm": {
            "strategy": "patched_3site" if ppm_info["patched"] else "stock",
            "sig": ppm_info["sig"],
        },
        "setup": {
            "setup_size": f"0x{len(bs_setup):X}",
            "sweetspot_deltas": setup_deltas,
        },
        "rebar": _detect_rebar_info(mods, baks, bins_8m),
        "microcode": {
            "strategy": "remove_0x306F2_keep_v4_mpdt",
            "removed": [u for u in bak_uc if u not in mod_uc],
            "kept": mod_uc,
            "has_mpdt": mod_fit["has_mpdt"],
        },
        "brand": brand_fields,
        "flash_precheck": precheck,
    }

    if previous is None:
        entry["precheck_reviewed"] = False
        print(
            f"[NEW BOARD] {bdir.name}: added unreviewed skeleton (precheck_reviewed=false, empty images whitelist). "
            f"Scanned candidates: 8M={bins_8m}, ROM={roms}. "
            "Curate common/boards.json, set precheck_reviewed=true, and register images via flash_kit.py --register."
        )
    else:
        for k in bm.PRESERVED_BOARD_KEYS:
            if k in previous:
                entry[k] = previous[k]
        if reviewed is not None:
            entry["precheck_reviewed"] = reviewed
            if reviewed is False:
                print(f"[UNREVIEWED] {bdir.name}: precheck_reviewed is false")
    return entry


def load_manifest() -> dict:
    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(
            f"Missing manifest {MANIFEST_PATH}; pass --bootstrap to sync-manifest only when initializing from scratch"
        )
    raw = MANIFEST_PATH.read_text(encoding="utf-8")
    if not raw.strip():
        raise ValueError(f"Empty manifest: {MANIFEST_PATH}")
    data = json.loads(raw)
    if not isinstance(data, dict) or not isinstance(data.get("boards"), list):
        raise ValueError(f"Malformed manifest (expected object with 'boards' list): {MANIFEST_PATH}")
    return data


def cmd_sync_manifest(args: argparse.Namespace) -> int:
    bootstrap = bool(getattr(args, "bootstrap", False))
    allow_fid_change = bool(getattr(args, "allow_fid_change", False))
    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    previous = {} if bootstrap else {b["board"]: b for b in load_manifest()["boards"]}
    entries: list[dict] = []
    for old_b in previous.values():
        if old_b.get("programmer_only"):
            old_b = json.loads(json.dumps(old_b))
            old_b["sockets"] = old_b["flash_precheck"]["expected_sockets"]
            entries.append(old_b)
    for d in bdirs:
        old = previous.get(d.name)
        if old is not None and old.get("programmer_only"):
            continue
        entries.append(
            build_board_entry(d, previous=old, allow_fid_change=allow_fid_change)
        )
    missing = previous.keys() - {b["board"] for b in entries}
    if missing:
        raise ValueError(f"Missing registered board(s): {sorted(missing)}")

    # Pass 2: auto-derive symmetric, sorted shared_fid_groups & per-board siblings across ALL boards.
    groups, siblings = bm.derive_shared_fid_groups(entries)
    for entry in entries:
        entry["flash_precheck"]["shared_fid_siblings"] = siblings[entry["board"]]

    payload = {
        "schema_version": 1,
        "board_count": len(entries),
        "shared_fid_groups": groups,
        "intel_setup_profiles": {
            f"0x{sz:04X}": {k: f"0x{v:04X}" for k, v in prof.items()}
            for sz, prof in cr.INTEL_SETUP_PROFILES.items()
        },
        "boards": entries,
    }
    bm.validate_manifest(payload, require_reviewed=False, check_top_level=True, strict_order=True)
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    eol = "\r\n" if (MANIFEST_PATH.exists() and b"\r\n" in MANIFEST_PATH.read_bytes()) else "\n"
    manifest_text = json.dumps(payload, indent=2, ensure_ascii=False).replace("\n", eol) + eol
    MANIFEST_PATH.write_bytes(manifest_text.encode("utf-8"))
    print(f"Wrote manifest with {len(entries)} boards -> {MANIFEST_PATH}")
    return 0


def compile_from_common(board_entry: dict, out_dir: pathlib.Path) -> list[pathlib.Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")

    chk_obj = out_dir / "chkstk.obj"
    proc = subprocess.run(
        [ml64, "/nologo", "/c", f"/Fo{chk_obj}", str(COMMON_SRC / "chkstk.asm")],
        cwd=out_dir, capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ml64 failed:\n{proc.stdout}\n{proc.stderr}")

    built: list[pathlib.Path] = []
    offsets = board_entry["a134"]["intel_setup_offsets"]

    def _compile_link(src_c: pathlib.Path, out_name: str, defs: list[str]) -> pathlib.Path:
        obj = out_dir / f"{out_name}.obj"
        efi = out_dir / f"{out_name}.efi"
        cmd_cl = [cl, "/nologo", "/c", "/utf-8", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", "/D_AMD64_"] + defs + [
            f"/Fo{obj}", str(src_c)
        ]
        p1 = subprocess.run(cmd_cl, cwd=out_dir, capture_output=True, text=True)
        if p1.returncode != 0:
            raise RuntimeError(f"cl failed for {out_name}:\n{p1.stdout}\n{p1.stderr}")
        cmd_lk = [
            link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0",
            "/ENTRY:EfiDriverEntry", "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF",
            "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
            str(obj), str(chk_obj), f"/OUT:{efi}",
        ]
        p2 = subprocess.run(cmd_lk, cwd=out_dir, capture_output=True, text=True)
        if p2.returncode != 0:
            raise RuntimeError(f"link failed for {out_name}:\n{p2.stdout}\n{p2.stderr}")
        pe = cr.recompute_pe_checksum(efi.read_bytes())
        efi.write_bytes(pe)
        pe_audit = ad.audit_pe_bytes(pe)
        if not pe_audit["passed"]:
            raise AssertionError(f"PE audit failed for {out_name}: {pe_audit['issues']}")
        return efi

    # 1. A134C001 v5-C (when primary_gen == v5-C or has_opt_v5)
    a134_cfg = board_entry["a134"]
    if a134_cfg["primary_gen"] == "v5-C" or a134_cfg["has_opt_v5"]:
        diag_tag = a134_cfg["diag_tag"] or f"{re.sub(r'[^A-Za-z0-9]', '', board_entry['board'])[:5]}A134Dig"
        defs = [f"/D{k}={v}U" for k, v in offsets.items()] + [f'/DDIAG_VAR_NAME="{diag_tag}"']
        built.append(_compile_link(COMMON_SRC / "A134C001.c", "A134C001", defs))

    # 2. SnowModBrandDxe
    br = board_entry["brand"]
    if br.get("brand_tag"):
        bdefs = [
            f'/DBRAND_VENDOR="{br["brand_vendor"]}"',
            f'/DBRAND_TAG="{br["brand_tag"]}"',
            f'/DBRAND_BIOS_DATE="{br["brand_bios_date"] or "12/11/2026"}"',
            f'/DBRAND_SYS_PRODUCT="{br["brand_sys_product"]}"',
            f'/DBRAND_BB_VERSION="{br["brand_bb_version"]}"',
        ]
        if br.get("brand_oem_string"):
            bdefs.append(f'/DBRAND_OEM_STRING="{br["brand_oem_string"]}"')
        built.append(_compile_link(COMMON_SRC / "SnowModBrandDxe.c", "SnowModBrandDxe", bdefs))

    # 3. X99MpAll (if board uses MpAll)
    mp_cfg = board_entry["mp_all"]
    if mp_cfg.get("enabled"):
        mdefs = [f"/D{k}={v}U" for k, v in offsets.items() if k in (
            "INTEL_SETUP_SIZE", "OFF_OC_FEATURE", "OFF_PL1_VAL", "OFF_CORE_VOLT_MV", "OFF_CORE_VOLT_NEG",
            "OFF_CLR_VOLT_MV", "OFF_CLR_VOLT_NEG", "OFF_SA_VOLT_MV", "OFF_SA_VOLT_NEG",
        )]
        mdefs.append(f'/DMP_VAR_PREFIX="{mp_cfg["var_prefix"]}"')
        mdefs.append(f'/DMP_ENABLE_SA_CSR={1 if mp_cfg.get("has_sa_csr", True) else 0}')
        built.append(_compile_link(COMMON_SRC / "X99MpAll.c", mp_cfg["module_name"], mdefs))

    return built


def cmd_build_drivers(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    if args.out_dir:
        out_dir = args.out_dir
        built = compile_from_common(entry, out_dir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            built = compile_from_common(entry, pathlib.Path(tmp))
            for p in built:
                print(f"[BUILT+PASS] {args.board}: {p.name} ({p.stat().st_size}B)")
            return 0
    for p in built:
        print(f"[BUILT+PASS] {args.board}: {p} ({p.stat().st_size}B)")
    return 0


def _apply_pack_and_sync(entry: dict, apply_changes: bool) -> int:
    """Manifest-driven compile -> FFS pack/relocate -> Ppm patch -> NVRAM sync -> verify."""
    bdir = ROOT / entry["board"]
    bak_path = bdir / entry["bak_file"]
    bak_raw = bak_path.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw
    ifd_me = bak_raw[:0x800000] if len(bak_raw) == 0x1000000 else None
    baks, _ = ac.extract_modules(bak8)
    keep_stock_ppm = (entry["board"] in cr.ORIG_PPM_BOARDS) or (
        entry.get("ppm", {}).get("strategy") == "stock"
    )

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        built = {p.stem: p.read_bytes() for p in compile_from_common(entry, tmp_dir)}

        for img_name in entry["images"]["all_8m"]:
            path8 = bdir / img_name
            orig_8m = path8.read_bytes()
            buf = bytearray(orig_8m)
            changes: list[str] = []

            is_classic = entry["a134"]["primary_gen"] == "Classic" and "_V5_" not in img_name
            if not is_classic and "A134C001" in built:
                mods, errs = ac.extract_modules(bytes(buf))
                if errs:
                    raise RuntimeError(f"Pre-existing error in {path8}: {errs}")
                cur_pe = mods[ac.GUID_A134]["pe"]
                if cur_pe != built["A134C001"]:
                    ui = "A134C001\x00".encode("utf-16le")
                    body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, built["A134C001"]), (0x15, ui)])
                    new_ffs = cr.build_ffs(cr.G_A134_LE, 0x07, 0x00, body, state=0xF8)
                    cr.replace_or_relocate_ffs(buf, cr.G_A134_LE, new_ffs)
                    changes.append(f"A134C001({len(built['A134C001'])}B)")

                if not keep_stock_ppm and ac.GUID_PPM in mods:
                    new_ppm_pe, ppm_changed = cr.patch_ppm_pe(mods[ac.GUID_PPM]["pe"])
                    if ppm_changed:
                        orig_ftype, orig_attr, orig_body = 0x07, 0x00, b""
                        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
                            fv_sub = bytes(buf[fv_s : fv_s + fv_l])
                            for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                                if fguid == cr.G_PPM_LE:
                                    orig_ftype = ft
                                    orig_attr = fv_sub[fpos + 0x13]
                                    orig_body = fb
                                    break
                        new_body = cr.rebuild_ppm_body_with_pe(orig_body, new_ppm_pe)
                        new_ffs = cr.build_ffs(cr.G_PPM_LE, orig_ftype, orig_attr, new_body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, cr.G_PPM_LE, new_ffs)
                        changes.append(f"PpmInit({len(new_ppm_pe)}B)")

            nv_actions = cr.sync_nvram(buf, bak8, is_def=("_DEF_" in img_name))
            changes.extend(nv_actions)
            changes.extend(cr.normalize_fvs_pads_and_alignment(buf))

            post_bytes = bytes(buf)
            fit_ok, fit_msg = ac.check_fit_and_ucode(post_bytes)
            if not fit_ok:
                raise AssertionError(f"FIT check failed on {path8}: {fit_msg}")
            p_mods, p_errs = ac.extract_modules(post_bytes)
            p_errs.extend(ac.check_spf_integrity(bak8, post_bytes, baks, p_mods))
            if p_errs:
                raise AssertionError(f"Post container/SPF errors on {path8}: {p_errs}")
            nv_chk = ac.audit_nvram(bak8, post_bytes, is_def=("_DEF_" in img_name))
            if nv_chk["issues"]:
                raise AssertionError(f"Post NVRAM errors on {path8}: {nv_chk['issues']}")
            dxe_items = ad.audit_rom_ffs(post_bytes)
            dxe_bad = [it for it in dxe_items if not it["passed"]]
            if dxe_bad:
                raise AssertionError(f"DXE audit failed on {path8}: {dxe_bad}")
            loc_res = xbl.verify_localization(post_bytes)
            if not loc_res["passed"]:
                raise AssertionError(f"Localization check failed on {path8}: {loc_res['issues']}")

            if post_bytes != orig_8m:
                print(f"[{'WRITE' if apply_changes else 'DRY'}] {entry['board']}/{img_name}: {', '.join(changes)}")
                if apply_changes:
                    path8.write_bytes(post_bytes)
                    rom_path = path8.with_name(img_name.replace("_8M.bin", ".ROM"))
                    if rom_path.exists():
                        use_prefix = ifd_me if ifd_me is not None else rom_path.read_bytes()[:0x800000]
                        rom_path.write_bytes(use_prefix + post_bytes)
            else:
                print(f"[CLEAN] {entry['board']}/{img_name}: converged (no diff)")
    return 0


def cmd_pack_and_sync(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    return _apply_pack_and_sync(entry, apply_changes=args.apply)


def cmd_verify_all(_args: argparse.Namespace) -> int:
    manifest = load_manifest()
    bm.validate_manifest(manifest, require_reviewed=True, check_top_level=True)
    failures = 0
    for entry in manifest["boards"]:
        if entry.get("programmer_only") or not entry.get("images", {}).get("primary_8m"):
            print(f"[SKIP] {entry['board']} (programmer_only / non-standard layout)")
            continue
        bdir = ROOT / entry["board"]
        bak_path = bdir / entry["bak_file"]
        p8m = bdir / entry["images"]["primary_8m"]
        rom_p = bdir / p8m.name.replace("_8M.bin", ".ROM")
        target = rom_p if rom_p.exists() else p8m

        r_ver = xri.verify_image(target, bak_path)
        dxe_items = ad.audit_rom_ffs(p8m.read_bytes())
        dxe_bad = [it for it in dxe_items if not it["passed"]]
        loc_res = xbl.verify_localization(p8m.read_bytes())

        errs = list(r_ver["errors"])
        for it in dxe_bad:
            errs.append(f"DXE {it['label']}: {it['issues']}")
        if not loc_res["passed"]:
            errs.extend(f"Localize: {x}" for x in loc_res["issues"])

        # Verify no outer 0x13 (DXE_DEPEX) section present in bak was dropped
        bak_bytes = bak_path.read_bytes()
        bak8 = bak_bytes[0x800000:] if len(bak_bytes) == 0x1000000 else bak_bytes
        cur8 = p8m.read_bytes()
        bak_depex: dict[bytes, bytes] = {}
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
            fv_sub = bak8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0:
                    for st, sd in cr.parse_outer_sections(fb):
                        if st == 0x13:
                            bak_depex[fg] = sd
                            break
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(cur8):
            fv_sub = cur8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0 and fg in bak_depex:
                    cur_depex = next((sd for st, sd in cr.parse_outer_sections(fb) if st == 0x13), None)
                    if cur_depex != bak_depex[fg]:
                        errs.append(f"Missing/mismatched outer DXE_DEPEX on {uuid.UUID(bytes_le=fg)}")

        if entry["fid"] != r_ver["fid"]:
            errs.append(f"Manifest FID mismatch: {entry['fid']} != {r_ver['fid']}")

        if errs:
            failures += 1
            print(f"[FAIL] {entry['board']}: {errs}")
        else:
            print(
                f"[PASS] {entry['board']:35} | $FID={entry['fid']:9} | "
                f"DXE={len(dxe_items)} | Glyphs={loc_res['total_glyphs']}(miss=0)"
            )
    print(f"\nVerified {len(manifest['boards'])} boards: {failures} failed.")
    return 1 if failures else 0


def cmd_gen_flash_scripts(args: argparse.Namespace) -> int:
    from flash_kit import build
    build(args.board, dry=args.dry_run)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SnowMod-X99BIOS unified board pipeline")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sm = sub.add_parser("sync-manifest", help="Generate/refresh common/boards.json from repo")
    p_sm.add_argument("--bootstrap", action="store_true", help="Initialize draft manifest from scratch (all precheck_reviewed=false)")
    p_sm.add_argument("--allow-fid-change", action="store_true", help="Allow updating an existing board when its stock FID changed")
    p_sm.set_defaults(func=cmd_sync_manifest)

    p_va = sub.add_parser("verify-all", help="Verify all boards against common/boards.json")
    p_va.set_defaults(func=cmd_verify_all)

    p_bd = sub.add_parser("build-drivers", help="Compile DXE drivers for a board from common/src/")
    p_bd.add_argument("--board", required=True)
    p_bd.add_argument("--out-dir", type=pathlib.Path, default=None)
    p_bd.set_defaults(func=cmd_build_drivers)

    p_ps = sub.add_parser("pack-and-sync", help="Compile, relocate, sync NVRAM, and verify a board")
    p_ps.add_argument("--board", required=True)
    p_ps.add_argument("--apply", action="store_true", help="Write changes to disk (default dry-run)")
    p_ps.set_defaults(func=cmd_pack_and_sync)

    p_gf = sub.add_parser("gen-flash-scripts", help="Build v6.5 flash kits")
    p_gf.add_argument("--board", default=None)
    p_gf.add_argument("--dry-run", action="store_true")
    p_gf.set_defaults(func=cmd_gen_flash_scripts)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
