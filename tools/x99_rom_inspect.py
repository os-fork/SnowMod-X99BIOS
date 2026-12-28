#!/usr/bin/env python3
"""
SnowMod-X99BIOS ROM / FV / FFS / FIT / NVRAM / SMBIOS / $FID inspector & verifier.

Usage:
    python tools/x99_rom_inspect.py inspect <rom_or_8m>
    python tools/x99_rom_inspect.py verify  <rom_or_8m> [--bak <bak_file>] [--json]
    python tools/x99_rom_inspect.py fit     <rom_or_8m>
    python tools/x99_rom_inspect.py nvram   <rom_or_8m> [--bak <bak_file>]
    python tools/x99_rom_inspect.py smbios  <rom_or_8m>
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import struct
import sys
import uuid

import audit_convergence as ac

GUID_SMBIOS_STATIC = "DAF4BF89-CE71-4917-B522-C89D32FBC59F"
GUID_STD_DEFAULTS_FFS = "9221315B-30BB-46B5-813E-1B1BF4712BD3"
GUID_SPF_FFS = "FE612B72-203C-47B1-8560-A66D946EB371"
GUID_SETUP = "899407D7-99FE-43D8-9A21-79EC328CAC21"
GUID_PLATFORM = "ABBCE13D-E25A-4D9F-A1F9-2F7710786892"
GUID_AMITSE = "B1DA0ADF-4F77-4070-A88E-BFFE1C60529A"


def load_rom_slice(path: pathlib.Path) -> tuple[bytes, bytes]:
    """Return (full_bytes, bios_bytes), honoring board.json biosOffset when BIOS > 8MB."""
    raw = path.read_bytes()
    if len(raw) == 0x1000000:
        if b"_FVH" in raw[:0x800000]:
            bj = path.parent / "board.json"
            if bj.exists():
                try:
                    import json as _json
                    meta = _json.loads(bj.read_text(encoding="utf-8"))
                    for v in meta.get("variants", []):
                        if v.get("name") == path.name and isinstance(v.get("biosOffset"), int):
                            off = v["biosOffset"]
                            if 0 <= off < len(raw):
                                return raw, raw[off:]
                except Exception:
                    pass
            idx = raw.find(b"_FVH")
            if idx >= 0x28:
                cand = (idx - 0x28) & ~0xFFF
                if 0 <= cand < 0x800000:
                    return raw, raw[cand:]
        return raw, raw[0x800000:]
    if len(raw) == 0x800000:
        return raw, raw
    raise ValueError(f"Unsupported firmware image size {len(raw)} bytes: {path}")


def extract_fid(buf8: bytes) -> str:
    idx = buf8.find(b"$FID")
    if idx == -1:
        return "-"
    m = re.search(rb"[A-Za-z0-9][A-Za-z0-9_\-]{4,12}", buf8[idx + 4 : idx + 24])
    return m.group(0).decode("ascii", "ignore") if m else "-"


def parse_fit_entries(buf8: bytes) -> dict:
    fit_phys = struct.unpack_from("<I", buf8, 0x7FFFC0)[0]
    fit_off = fit_phys - 0xFF800000
    if not (0 <= fit_off < 0x7FFF00) or buf8[fit_off : fit_off + 8] != b"_FIT_   ":
        return {"valid": False, "fit_phys": fit_phys, "entries": [], "ucodes": [], "has_mpdt": b"MPDT" in buf8[0x5A0000:]}
    cnt = struct.unpack_from("<I", buf8, fit_off + 8)[0] & 0xFFFFFF
    entries = []
    ucodes = []
    for k in range(1, cnt):
        eoff = fit_off + k * 16
        if eoff + 16 > len(buf8):
            break
        addr, size_raw = struct.unpack_from("<QI", buf8, eoff)
        ver, etype_raw, csum = struct.unpack_from("<HBB", buf8, eoff + 12)
        etype = etype_raw & 0x7F
        ent = {"idx": k, "addr": addr, "size": size_raw & 0xFFFFFF, "type": etype, "ver": ver}
        entries.append(ent)
        if etype == 0x01:
            moff = addr - 0xFF800000
            if 0 <= moff < 0x800000 - 48:
                hdr_ver, rev, date_bcd, cpuid, _csum, ldr_ver, pf, dsz, tsz = struct.unpack_from(
                    "<IIIIIIIII", buf8, moff
                )
                ucodes.append({
                    "offset": moff,
                    "phys": addr,
                    "cpuid": f"0x{cpuid:05X}",
                    "rev": f"0x{rev:X}",
                    "date": f"{date_bcd:08X}",
                    "total_size": tsz or 2048,
                    "pf": f"0x{pf:02X}",
                })
    return {
        "valid": True,
        "fit_phys": fit_phys,
        "fit_off": fit_off,
        "entries": entries,
        "ucodes": ucodes,
        "has_mpdt": b"MPDT" in buf8[0x5A0000:],
    }


def extract_stddef_vars(buf8: bytes, rs: int) -> dict[str, bytes]:
    pos = rs + 0x60
    while pos + 10 < rs + 0x40000 and buf8[pos : pos + 4] == b"NVAR":
        sz = struct.unpack_from("<H", buf8, pos + 4)[0]
        if sz < 10:
            break
        z = buf8.find(b"\x00", pos + 11, pos + sz)
        if z > pos + 11 and buf8[pos + 11 : z] == b"StdDefaults":
            sp = z + 1
            out: dict[str, bytes] = {}
            while sp + 10 < pos + sz and buf8[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", buf8, sp + 4)[0]
                if ssz < 10 or sp + ssz > pos + sz:
                    break
                ze = buf8.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11:
                    nm = buf8[sp + 11 : ze].decode("ascii", "ignore")
                    d = buf8[ze + 1 : sp + ssz]
                    if nm not in out or len(d) > len(out[nm]):
                        out[nm] = d
                sp += ssz
            return out
        pos += sz
    return {}


def inspect_nvram_layout(buf8: bytes) -> dict:
    ffs0 = buf8[0x48 + 0x17] if buf8[0x28:0x2C] == b"_FVH" else 0
    ffs1 = buf8[0x40048 + 0x17] if buf8[0x40028:0x4002C] == b"_FVH" else 0
    regions = {}
    for idx, rs in ((0, 0x000000), (1, 0x040000)):
        std = extract_stddef_vars(buf8, rs)
        tails = {}
        for var in ("Setup", "IntelSetup"):
            hits = ac.nvar_tail(buf8, rs, rs + 0x40000, var.encode() + b"\x00")
            tails[var] = [{"head": h, "tail": t, "size": s} for h, t, s in hits]
        regions[f"FV{idx}"] = {
            "state": f"0x{ffs0 if idx == 0 else ffs1:02X}",
            "active": (ffs0 == 0xF8) if idx == 0 else (ffs1 == 0xF8),
            "std_defaults": {k: len(v) for k, v in std.items()},
            "tails": tails,
        }
    return regions


def inspect_special_ffs(buf8: bytes) -> dict:
    info: dict[str, dict] = {}
    target_guids = {
        GUID_STD_DEFAULTS_FFS: "9221315B",
        GUID_SPF_FFS: "$SPF",
        GUID_SMBIOS_STATIC: "DAF4BF89",
    }
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf8):
        fv_sub = buf8[fv_s : fv_s + fv_l]
        for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            g = ac.fmt_guid(fguid)
            if g not in target_guids:
                continue
            secs = ac.parse_sections(fb)
            if g == GUID_SPF_FFS:
                raw_sec = next((sd for st, sd in secs if st == 0x18), b"")
                has_spf = b"$SPF" in raw_sec[:64]
                if not has_spf:
                    for st, sd in secs:
                        if st == 0x02 and len(sd) >= 20 and sd[:16] == ac.GUID_LZMA:
                            doff = struct.unpack_from("<H", sd, 16)[0]
                            if 20 <= doff < len(sd) + 4:
                                try:
                                    dec = ac.lzma_decompress_efi(sd[doff - 4 :])
                                    if b"$SPF" in dec[:64]:
                                        raw_sec = dec
                                        has_spf = True
                                        break
                                except Exception:
                                    pass
                info["$SPF"] = {"fv_off": fv_s + fpos, "size": 24 + len(fb), "raw_len": len(raw_sec), "valid": has_spf}
            elif g == GUID_STD_DEFAULTS_FFS:
                raw_sec = next((sd for st, sd in secs if st == 0x19), b"")
                info["9221315B"] = {
                    "fv_off": fv_s + fpos,
                    "size": 24 + len(fb),
                    "raw_len": len(raw_sec),
                    "valid": raw_sec.startswith(b"NVAR") and b"StdDefaults" in raw_sec[:40],
                }
            elif g == GUID_SMBIOS_STATIC:
                strs = []
                for st, sd in secs:
                    if isinstance(st, int) and st != 0x02:
                        strs.extend(
                            s.decode("ascii", "ignore")
                            for s in re.findall(rb"[A-Za-z0-9][A-Za-z0-9 \-_\./:]{1,60}", sd)
                        )
                info["DAF4BF89"] = {"fv_off": fv_s + fpos, "strings": strs[:30]}
    return info


def _extract_stddef_entries(buf8: bytes, rs: int) -> tuple[list[tuple[bytes, bytes]], list[str]]:
    """Return (raw_name_bytes, data) list for active FV StdDefaults and any structural errors."""
    pos = rs + 0x60
    while pos + 10 < rs + 0x40000 and buf8[pos : pos + 4] == b"NVAR":
        sz = struct.unpack_from("<H", buf8, pos + 4)[0]
        if sz < 10 or pos + sz > rs + 0x40000:
            break
        z = buf8.find(b"\x00", pos + 11, pos + sz)
        if z > pos + 11 and buf8[pos + 11 : z] == b"StdDefaults":
            sp = z + 1
            entries: list[tuple[bytes, bytes]] = []
            errs: list[str] = []
            while sp + 10 < pos + sz and buf8[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", buf8, sp + 4)[0]
                if ssz < 10 or sp + ssz > pos + sz:
                    break
                ze = buf8.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11:
                    raw_nm = buf8[sp + 11 : ze]
                    if not all(0x20 <= b <= 0x7E for b in raw_nm):
                        errs.append(f"corrupt NVAR variable name: {raw_nm!r} @ 0x{sp:05X}")
                    entries.append((raw_nm, buf8[ze + 1 : sp + ssz]))
                sp += ssz
            return entries, errs
        pos += sz
    return [], []


def _extract_922_stddef_vars(buf8: bytes) -> dict[str, bytes]:
    """Extract longest Setup/IntelSetup/other vars from 9221315B FFS section 0x19."""
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf8):
        fv_sub = buf8[fv_s : fv_s + fv_l]
        for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ac.fmt_guid(fguid) != GUID_STD_DEFAULTS_FFS:
                continue
            raw19 = next((sd for st, sd in ac.parse_sections(fb) if st == 0x19), b"")
            if len(raw19) < 12 or raw19[:4] != b"NVAR":
                return {}
            sz = struct.unpack_from("<H", raw19, 4)[0]
            if sz < 12 or sz > len(raw19):
                return {}
            z = raw19.find(b"\x00", 11, sz)
            if z <= 11 or raw19[11:z] != b"StdDefaults":
                return {}
            sp = z + 1
            out: dict[str, bytes] = {}
            while sp + 10 < sz and raw19[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", raw19, sp + 4)[0]
                if ssz < 10 or sp + ssz > sz:
                    break
                ze = raw19.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11:
                    nm = raw19[sp + 11 : ze].decode("ascii", "ignore")
                    d = raw19[ze + 1 : sp + ssz]
                    if nm not in out or len(d) > len(out[nm]):
                        out[nm] = d
                sp += ssz
            return out
    return {}


def _entries_to_longest(entries: list[tuple[bytes, bytes]]) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    for raw_nm, d in entries:
        if all(0x20 <= b <= 0x7E for b in raw_nm):
            nm = raw_nm.decode("ascii")
            if nm not in out or len(d) > len(out[nm]):
                out[nm] = d
    return out


def validate_stddef_integrity(buf8: bytes, bak8: bytes | None = None) -> tuple[list[str], list[str]]:
    """Check active FV StdDefaults variable names and sync against 9221315B."""
    errors: list[str] = []
    warnings: list[str] = []
    ffs0 = buf8[0x48 + 0x17] if buf8[0x28:0x2C] == b"_FVH" else 0
    ffs1 = buf8[0x40048 + 0x17] if buf8[0x40028:0x4002C] == b"_FVH" else 0
    active_fvs = []
    if ffs0 == 0xF8:
        active_fvs.append((0, 0x000000))
    if ffs1 == 0xF8:
        active_fvs.append((1, 0x040000))

    m_922 = _extract_922_stddef_vars(buf8)
    b_922 = _extract_922_stddef_vars(bak8) if bak8 is not None else {}

    for fv_idx, rs in active_fvs:
        m_entries, m_errs = _extract_stddef_entries(buf8, rs)
        for e in m_errs:
            errors.append(f"FV{fv_idx} StdDefaults {e}")
        if not m_entries:
            continue
        m_fv = _entries_to_longest(m_entries)
        if bak8 is not None:
            b_entries, _ = _extract_stddef_entries(bak8, rs)
            b_fv = _entries_to_longest(b_entries)
            for k in sorted(b_fv.keys()):
                if k not in m_fv:
                    errors.append(f"FV{fv_idx} StdDefaults missing stock variable '{k}'")
        else:
            b_fv = {}

        for var_name in sorted(set(m_fv.keys()) & set(m_922.keys())):
            fv_val = m_fv[var_name]
            s922_val = m_922[var_name]
            if len(fv_val) != len(s922_val):
                continue
            if bak8 is not None:
                bfv_val = b_fv.get(var_name)
                b922_val = b_922.get(var_name)
                if bfv_val is not None and b922_val is not None and len(bfv_val) == len(b922_val) == len(fv_val):
                    bad = [i for i in range(len(fv_val)) if fv_val[i] != s922_val[i] and bfv_val[i] == b922_val[i]]
                else:
                    bad = [i for i in range(len(fv_val)) if fv_val[i] != s922_val[i]]
                if bad:
                    errors.append(f"FV{fv_idx} StdDefaults.{var_name} differs {len(bad)}B from 9221315B")
            else:
                bad = [i for i in range(len(fv_val)) if fv_val[i] != s922_val[i]]
                if bad:
                    warnings.append(f"FV{fv_idx} StdDefaults.{var_name} differs {len(bad)}B from 9221315B")
    return errors, warnings


def verify_image(path: pathlib.Path, bak_path: pathlib.Path | None = None) -> dict:
    full, buf8 = load_rom_slice(path)
    errors: list[str] = []
    warnings: list[str] = []

    baks = {}
    bak8_for_sd: bytes | None = None
    if bak_path is not None and bak_path.exists():
        bak_full, bak8 = load_rom_slice(bak_path)
        bak8_for_sd = bak8
        baks, _ = ac.extract_modules(bak8)
        if len(full) == 0x1000000 and len(bak_full) == 0x1000000:
            if full[:0x800000] != bak_full[:0x800000]:
                errors.append("IFD/ME (0x000000..0x7FFFFF) mismatch vs bak")
        nv = ac.audit_nvram(bak8, buf8, is_def=("_DEF" in path.name))
        errors.extend(nv["issues"])

    sd_errs, sd_warns = validate_stddef_integrity(buf8, bak8_for_sd)
    errors.extend(sd_errs)
    warnings.extend(sd_warns)

    fit_ok, fit_msg = ac.check_fit_and_ucode(buf8)
    if not fit_ok:
        errors.append(fit_msg)

    mods, mod_errs = ac.extract_modules(buf8)
    errors.extend(mod_errs)

    special = inspect_special_ffs(buf8)
    if "$SPF" in special and not special["$SPF"]["valid"]:
        errors.append("FE612B72 ($SPF) header missing $SPF signature")
    if "9221315B" in special and not special["9221315B"]["valid"]:
        errors.append("9221315B StdDefaults raw section invalid")

    a134 = mods.get(ac.GUID_A134, {})
    a134_info = ac.analyze_a134(a134["pe"]) if a134.get("pe") else None
    if a134_info and a134_info["msr620_swap"]:
        errors.append("A134C001 has MSR 0x620 MIN/MAX swap bug")
    if a134.get("pe") and a134_info and a134_info["gen"] != "Classic":
        chk_ok, _, _ = ac.pe_checksum_valid(a134["pe"])
        if not chk_ok:
            errors.append("A134C001 PE CheckSum invalid")

    ppm = mods.get(ac.GUID_PPM, {})
    if ppm.get("pe"):
        bak_ppm = baks.get(ac.GUID_PPM, {}).get("pe")
        is_patched = (bak_ppm is not None and ppm["pe"] != bak_ppm)
        if is_patched or (bak_ppm is None and a134_info and a134_info["gen"] != "Classic"):
            p_ok, _, _ = ac.pe_checksum_valid(ppm["pe"])
            if not p_ok:
                errors.append("PpmInitialize PE CheckSum invalid")

    return {
        "path": str(path),
        "size": len(full),
        "fid": extract_fid(buf8),
        "fit": fit_msg,
        "a134": a134_info,
        "special": {k: v for k, v in special.items() if k != "DAF4BF89"},
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }


def cmd_inspect(args: argparse.Namespace) -> int:
    full, buf8 = load_rom_slice(args.image)
    fid = extract_fid(buf8)
    fit = parse_fit_entries(buf8)
    fvs = ac.parse_fvs(buf8)
    mods, errs = ac.extract_modules(buf8)
    nv = inspect_nvram_layout(buf8)
    special = inspect_special_ffs(buf8)

    print(f"Image : {args.image} ({len(full):,} bytes)")
    print(f"$FID  : {fid}")
    print(f"FIT   : valid={fit['valid']} ptr=0x{fit['fit_phys']:08X} ucodes={len(fit['ucodes'])} MPDT={fit['has_mpdt']}")
    for u in fit["ucodes"]:
        print(f"  ucode cpuid={u['cpuid']} rev={u['rev']} date={u['date']} size={u['total_size']} @ 0x{u['offset']:06X}")
    print(f"FVs   : {len(fvs)}")
    for s, l, hl, g in fvs:
        ok = ac.fv_header_checksum_ok(buf8, s, hl)
        print(f"  FV @ 0x{s:06X} len=0x{l:06X} hdr=0x{hl:02X} csum_ok={ok} guid={g}")
    print("NVRAM :")
    for k, v in nv.items():
        print(f"  {k}: state={v['state']} active={v['active']} StdDefaults={v['std_defaults']}")
    print("Key Modules:")
    for g, lbl in [
        (ac.GUID_A134, "A134C001"),
        (ac.GUID_MPALL, "MpAll"),
        (ac.GUID_BRAND, "SnowModBrandDxe"),
        (ac.GUID_PPM, "PpmInitialize"),
        (ac.GUID_PCIBUS, "PciBus"),
        (GUID_AMITSE, "AMITSE"),
        (GUID_SETUP, "Setup"),
        (GUID_PLATFORM, "Platform"),
    ]:
        if g in mods:
            m = mods[g]
            pe_len = len(m["pe"]) if m["pe"] else 0
            print(f"  {lbl:16} {g} ui={m['ui']!r} pe={pe_len}B")
    for sk, sv in special.items():
        if sk != "DAF4BF89":
            print(f"  {sk:16} off=0x{sv['fv_off']:06X} size={sv['size']}B valid={sv['valid']}")
    if errs:
        print("Errors:", errs)
        return 1
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    res = verify_image(args.image, args.bak)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(f"[{status}] {res['path']} ($FID={res['fid']}) | {res['fit']}")
        for e in res["errors"]:
            print(f"  [ERR] {e}")
    return 0 if res["passed"] else 1


def cmd_fit(args: argparse.Namespace) -> int:
    _, buf8 = load_rom_slice(args.image)
    fit = parse_fit_entries(buf8)
    print(json.dumps(fit, indent=2, ensure_ascii=False))
    return 0 if fit["valid"] else 1


def cmd_nvram(args: argparse.Namespace) -> int:
    _, buf8 = load_rom_slice(args.image)
    layout = inspect_nvram_layout(buf8)
    out = {"layout": layout}
    if args.bak:
        _, bak8 = load_rom_slice(args.bak)
        out["audit"] = ac.audit_nvram(bak8, buf8)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def cmd_smbios(args: argparse.Namespace) -> int:
    _, buf8 = load_rom_slice(args.image)
    special = inspect_special_ffs(buf8)
    mods, _ = ac.extract_modules(buf8)
    brand_pe = mods.get(ac.GUID_BRAND, {}).get("pe") or b""
    brand_strs = [s.decode("ascii", "ignore") for s in re.findall(rb"SnowMod[^\x00]{2,120}", brand_pe)]
    print(json.dumps({
        "fid": extract_fid(buf8),
        "static_daf4bf89": special.get("DAF4BF89", {}).get("strings", []),
        "brand_dxe_strings": brand_strs,
    }, indent=2, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect and verify SnowMod X99 BIOS images")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect", help="Inspect ROM/8M structure")
    p_ins.add_argument("image", type=pathlib.Path)
    p_ins.set_defaults(func=cmd_inspect)

    p_ver = sub.add_parser("verify", help="Verify ROM/8M static integrity")
    p_ver.add_argument("image", type=pathlib.Path)
    p_ver.add_argument("--bak", type=pathlib.Path, default=None)
    p_ver.add_argument("--json", action="store_true")
    p_ver.set_defaults(func=cmd_verify)

    p_fit = sub.add_parser("fit", help="Dump FIT & microcode table")
    p_fit.add_argument("image", type=pathlib.Path)
    p_fit.set_defaults(func=cmd_fit)

    p_nv = sub.add_parser("nvram", help="Inspect NVRAM FV0/FV1 & tail nodes")
    p_nv.add_argument("image", type=pathlib.Path)
    p_nv.add_argument("--bak", type=pathlib.Path, default=None)
    p_nv.set_defaults(func=cmd_nvram)

    p_sm = sub.add_parser("smbios", help="Inspect static SMBIOS and SnowModBrandDxe")
    p_sm.add_argument("image", type=pathlib.Path)
    p_sm.set_defaults(func=cmd_smbios)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
