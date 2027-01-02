#!/usr/bin/env python3
"""
SnowMod-X99BIOS v5.5 standard upgrade & 4-store sweet-spot module.

Defines the v5.5 baseline:
  1. Engine upgrade (both sweet-spot and *_DEF images unless --defaults-only):
     - A134C001 v5.5 (ocBins == 7 ApplyTurbo(s, 0), SmOcSnap 56B BS|RT snapshot,
       MSR 0x601 PP0 current limit, <= 1000 mV OC Mailbox guard, PL1 Tau window)
     - A134S3Pei v5.5 (32-bit IA32 XIP in FV[2], restores MSR 0x601 & ocBins==7)
     - X99MpAll v5.5 (dual-socket Socket-1 MSR + PCU CSR Tau mirror)
     - SnowModBrandDxe v5.5 (-v5.5, date 12/23/2026)
  2. v5.5 4-store sweet-spot defaults (ONLY on non-_DEF images; *_DEF stays stock):
     - Package C State limit = C0/C1 (0)
     - PL1 Ovrd (OFF_PL1_EN) = Enabled (1)
     - PL1 Value (OFF_PL1_VAL) = 0 (Auto -> 1.2x factory TDP when OFF_PL1_EN=1; PL2 Auto -> 1.4x TDP; *_DEF with OFF_PL1_EN=0 stays 1.0x/1.2x)
     - PL1 Time Window (OFF_PL1_TIME_WIN) = 56s (width read from IFR, UINT16=0x0038)
     - Core Voltage Offset = 30 mV, Prefix = [-] (1)
     - CLR Voltage Offset  = 20 mV, Prefix = [-] (1)
     - SA Voltage Offset   = 0 mV,  Prefix = [-] (1)

Synchronizes ALL 4 default stores:
  - FV_NVRAM StdDefaults (FV[0] & FV[1]) + active IntelSetup tail node alignment
  - 9221315B (StdDefaults FFS in FV_MAIN, exact LZMA length & ProcessingRequired)
  - FE612B72 ($SPF CONTROL_INFO +0x40, +0x40+dw, and trailing ndef DefaultId 0/1)
  - Platform (ABBCE13D) IFR (ONE_OF_OPTION 0x09 & NUMERIC EFI_IFR_DEFAULT 0x5B)

Usage:
    python tools/upgrade_v55.py --dry-run --board Huananzhi-X99-TF-V3.0
    python tools/upgrade_v55.py --apply --board Huananzhi-X99-TF-V3.0
    python tools/upgrade_v55.py --dry-run --defaults-only --board Huananzhi-X99-TF-V3.0
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import struct
import tempfile
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import board_pipeline as bp
import converge_roms as cr
import upgrade_v51 as u51
import x99_bios_localize as xbl
import x99_rom_inspect as xri

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOARDS_JSON = ROOT / "common" / "boards.json"

V55_VERSION = "v5.5"
V55_BIOS_DATE = "12/23/2026"

# v5.5 sweet-spot target values
V55_DEFAULTS = {
    "PKG_C_STATE": 0,   # C0/C1
    "PL1_EN": 1,        # Enabled
    "PL1_VAL": 0,       # Auto (1.2x/1.4x factory TDP when PL1_EN=1)
    "PL1_TAU": 56,      # 56s
    "CORE_MV": 30,      # 30 mV
    "CORE_NEG": 1,      # [-]
    "CLR_MV": 20,       # 20 mV
    "CLR_NEG": 1,       # [-]
    "SA_MV": 0,         # 0 mV
    "SA_NEG": 1,        # [-]
}


def load_board_meta(board_name: str) -> dict | None:
    if not BOARDS_JSON.exists():
        return None
    data = json.loads(BOARDS_JSON.read_text(encoding="utf-8"))
    for entry in data.get("boards", []):
        if entry.get("board") == board_name:
            return entry
    return None


def resolve_intel_offsets(intel_size: int, board_meta: dict | None) -> dict[str, int]:
    """Resolve IntelSetup offsets from boards.json, falling back to converge_roms profile."""
    if board_meta and board_meta.get("a134", {}).get("intel_setup_offsets"):
        raw = board_meta["a134"]["intel_setup_offsets"]
        return {k: int(v, 16) if isinstance(v, str) else int(v) for k, v in raw.items()}
    return dict(cr.INTEL_SETUP_PROFILES[intel_size])


def make_v55_brand(cur_brand: dict, board_name: str, version: str = V55_VERSION, bios_date: str = V55_BIOS_DATE) -> dict:
    tag = cur_brand.get("brand_tag") or f"SnowMod-{board_name}"
    if not tag.endswith(f"-{version}"):
        base = re.sub(r"-(?:v5\.\d+|v5|V2\.1|V2|V10|V11|10|12|005|135)$", "", tag)
        tag = f"{base}-{version}"
    bb = cur_brand.get("brand_bb_version") or ""
    if " / " in bb:
        left, right = bb.split(" / ", 1)
        if not right.endswith(f"-{version}"):
            rbase = re.sub(r"-(?:v5\.\d+|v5|V2\.1|V2|V10|V11|10|12|005|135)$", "", right)
            right = f"{rbase}-{version}"
        bb = f"{left} / {right}"
    else:
        bb = tag
    vendor = cur_brand.get("brand_vendor") or "SnowMod-X99BIOS (AMI)"
    sys_prod = cur_brand.get("brand_sys_product") or f"{board_name} (SnowMod-X99BIOS)"
    oem = f"SnowMod-X99BIOS | Build: {tag} | https://github.com/snow930/SnowMod-X99BIOS"
    return {
        "brand_vendor": vendor,
        "brand_tag": tag,
        "brand_bios_date": bios_date,
        "brand_sys_product": sys_prod,
        "brand_bb_version": bb,
        "brand_oem_string": oem,
    }


def _parse_en_us_strings(pe: bytes) -> dict[int, str]:
    smap: dict[int, str] = {}
    i = 0
    while i < len(pe) - 48:
        if pe[i + 3] == 0x04:
            plen = struct.unpack_from("<I", pe, i)[0] & 0xFFFFFF
            hdr_sz, str_off = struct.unpack_from("<II", pe, i + 4)
            if 48 <= hdr_sz <= 96 and hdr_sz == str_off and 64 < plen <= len(pe) - i:
                lang_raw = pe[i + 46 : i + hdr_sz]
                if b"\x00" in lang_raw and lang_raw.split(b"\x00", 1)[0] == b"en-US":
                    p = i + str_off
                    end = i + plen
                    sid = 1
                    while p < end:
                        bt = pe[p]
                        p += 1
                        if bt == 0x00:
                            break
                        elif bt == 0x01:
                            z = pe.find(b"\x00", p, end)
                            p = z + 1 if z != -1 else end
                        elif bt == 0x02:
                            p += 1
                            z = pe.find(b"\x00", p, end)
                            p = z + 1 if z != -1 else end
                        elif bt in (0x10, 0x11, 0x12):
                            break
                        elif bt == 0x14:
                            z = p
                            while z + 1 < end and (pe[z] != 0 or pe[z + 1] != 0):
                                z += 2
                            smap[sid] = pe[p:z].decode("utf-16le", "ignore")
                            sid += 1
                            p = z + 2
                        elif bt == 0x15:
                            p += 1
                            z = p
                            while z + 1 < end and (pe[z] != 0 or pe[z + 1] != 0):
                                z += 2
                            smap[sid] = pe[p:z].decode("utf-16le", "ignore")
                            sid += 1
                            p = z + 2
                        elif bt == 0x16:
                            if p + 2 > end:
                                break
                            cnt = struct.unpack_from("<H", pe, p)[0]
                            p += 2
                            for _ in range(cnt):
                                z = p
                                while z + 1 < end and (pe[z] != 0 or pe[z + 1] != 0):
                                    z += 2
                                smap[sid] = pe[p:z].decode("utf-16le", "ignore")
                                sid += 1
                                p = z + 2
                        elif bt in (0x20, 0x21):
                            sid += struct.unpack_from("<H", pe, p)[0]
                            p += 2
                        elif bt == 0x22:
                            sid += pe[p]
                            p += 1
                        elif bt == 0x30:
                            p += 1 + (pe[p] if p < end else 0)
                        elif bt == 0x31:
                            p += 2 + (struct.unpack_from("<H", pe, p)[0] if p + 1 < end else 0)
                        elif bt == 0x32:
                            p += 4 + (struct.unpack_from("<I", pe, p)[0] if p + 3 < end else 0)
                        else:
                            break
                    i += plen
                    continue
        i += 1
    return smap


def _ifr_size_from_flags(flags: int) -> int:
    # EFI_IFR_NUMERIC_SIZE: 0=1B, 1=2B, 2=4B, 3=8B
    sz_code = flags & 0x03
    return {0: 1, 1: 2, 2: 4, 3: 8}.get(sz_code, 1)


def _pack_val(val: int, width: int) -> bytes:
    if width == 1:
        return struct.pack("<B", val)
    if width == 2:
        return struct.pack("<H", val)
    if width == 4:
        return struct.pack("<I", val)
    if width == 8:
        return struct.pack("<Q", val)
    raise ValueError(f"Unsupported width: {width}")


def _unpack_val(buf: bytes | bytearray, off: int, width: int) -> int:
    if width == 1:
        return buf[off]
    if width == 2:
        return struct.unpack_from("<H", buf, off)[0]
    if width == 4:
        return struct.unpack_from("<I", buf, off)[0]
    if width == 8:
        return struct.unpack_from("<Q", buf, off)[0]
    raise ValueError(f"Unsupported width: {width}")


def find_v55_platform_controls(plat_pe: bytes, offsets: dict[str, int]) -> list[dict]:
    """
    Locate all v5.5 sweet-spot controls in Platform (ABBCE13D) IFR on IntelSetup.
    Returns list of dicts with: name, op, pkg_off, pkg_rel, qid, voff, width, target,
    opts (for ONE_OF 0x05), defaults5b (for NUMERIC 0x07 or ONE_OF with 0x5B).
    """
    smap = _parse_en_us_strings(plat_pe)
    offset_specs = {
        offsets["OFF_PL1_EN"]: ("PL1_EN", V55_DEFAULTS["PL1_EN"]),
        offsets["OFF_PL1_VAL"]: ("PL1_VAL", V55_DEFAULTS["PL1_VAL"]),
        offsets["OFF_PL1_TIME_WIN"]: ("PL1_TAU", V55_DEFAULTS["PL1_TAU"]),
        offsets["OFF_CORE_VOLT_MV"]: ("CORE_MV", V55_DEFAULTS["CORE_MV"]),
        offsets["OFF_CORE_VOLT_NEG"]: ("CORE_NEG", V55_DEFAULTS["CORE_NEG"]),
        offsets["OFF_CLR_VOLT_MV"]: ("CLR_MV", V55_DEFAULTS["CLR_MV"]),
        offsets["OFF_CLR_VOLT_NEG"]: ("CLR_NEG", V55_DEFAULTS["CLR_NEG"]),
        offsets["OFF_SA_VOLT_MV"]: ("SA_MV", V55_DEFAULTS["SA_MV"]),
        offsets["OFF_SA_VOLT_NEG"]: ("SA_NEG", V55_DEFAULTS["SA_NEG"]),
    }

    ctrls: list[dict] = []
    seen_names: set[str] = set()

    for pkg_off, ops in u51.iter_ifr_ops(plat_pe):
        vstores: dict[int, str] = {}
        for idx, (off, op, sc, ln, raw) in enumerate(ops):
            if op == 0x24 and ln >= 23:
                vsid, _ = struct.unpack_from("<HH", raw, 18)
                vstores[vsid] = raw[22:].split(b"\x00", 1)[0].decode("ascii", "ignore")
                continue
            if op not in (0x05, 0x07) or ln < 14:
                continue
            pid, _hid, qid, vsid, voff = struct.unpack_from("<HHHHH", raw, 2)
            if vstores.get(vsid) != "IntelSetup":
                continue

            flags_byte = raw[13]
            width = _ifr_size_from_flags(flags_byte)

            name: str | None = None
            target: int | None = None
            if voff in offset_specs:
                name, target = offset_specs[voff]
            elif op == 0x05:
                # Dynamically locate Package C State limit (C0/C1=0, C2=1, C6=2/3)
                opts_probe = []
                depth = 1 if sc else 0
                j = idx + 1
                while j < len(ops) and depth > 0:
                    _coff, cop, csc, cln, craw = ops[j]
                    if csc:
                        depth += 1
                    if cop == 0x09 and cln >= 7:
                        opid = struct.unpack_from("<H", craw, 2)[0]
                        opts_probe.append((craw[6], smap.get(opid, "")))
                    elif cop == 0x29:
                        depth -= 1
                    j += 1
                vals = {v for v, _ in opts_probe}
                opt_txt = " ".join(t for _, t in opts_probe)
                ptxt = smap.get(pid, "")
                if (
                    {0, 1, 2}.issubset(vals)
                    and ("C0/C1" in opt_txt or "C2" in opt_txt)
                    and ("C6" in opt_txt or "Package C" in ptxt or "封装 C" in ptxt)
                    and ("limit" in ptxt.lower() or "限制" in ptxt)
                ):
                    name = "PKG_C_STATE"
                    target = V55_DEFAULTS["PKG_C_STATE"]

            if name is None or target is None:
                continue

            opts = []
            defaults5b = []
            depth = 1 if sc else 0
            j = idx + 1
            while j < len(ops) and depth > 0:
                coff, cop, csc, cln, craw = ops[j]
                if csc:
                    depth += 1
                if cop == 0x09 and cln >= 7:
                    # (pe_off, flags, val)
                    opts.append((coff, craw[4], craw[6]))
                elif cop == 0x5B and cln >= 6:
                    def_id = struct.unpack_from("<H", craw, 2)[0]
                    val_type = craw[4]
                    val_len = cln - 5
                    # EFI_IFR_TYPE_NUM_SIZE_8=0, 16=1, 32=2, 64=3
                    if val_type in (0, 1, 2, 3) and val_len in (1, 2, 4, 8):
                        defaults5b.append((coff, def_id, val_type, val_len))
                elif cop == 0x29:
                    depth -= 1
                j += 1

            ctrls.append(
                {
                    "name": name,
                    "op": op,
                    "pkg_off": pkg_off,
                    "pkg_rel": off - pkg_off,
                    "qid": qid,
                    "voff": voff,
                    "width": width,
                    "target": target,
                    "opts": opts,
                    "defaults5b": defaults5b,
                }
            )
            seen_names.add(name)

    missing = set(V55_DEFAULTS.keys()) - seen_names
    if missing:
        raise RuntimeError(f"Missing v5.5 Platform IFR controls: {sorted(missing)}")
    return ctrls


def _patch_nvar_intelsetup(buf: bytearray, ctrls: list[dict]) -> int:
    changed = 0
    for rs in (0x000000, 0x040000):
        _, _, vmap = cr.find_stddef_longest(bytes(buf), rs)
        if "IntelSetup" not in vmap:
            continue
        data_abs, data_b = vmap["IntelSetup"]
        for c in ctrls:
            if c["voff"] + c["width"] <= len(data_b):
                want = _pack_val(c["target"], c["width"])
                if bytes(buf[data_abs + c["voff"] : data_abs + c["voff"] + c["width"]]) != want:
                    buf[data_abs + c["voff"] : data_abs + c["voff"] + c["width"]] = want
                    changed += 1
    return changed


def _patch_9221315b_intelsetup(buf: bytearray, ctrls: list[dict]) -> int:
    hit922 = u51.find_ffs_raw(bytes(buf), u51.G_922_LE)
    if not hit922:
        raise RuntimeError("9221315B FFS not found")
    _, ft9, attr9, body9 = hit922
    secs9 = ac.parse_sections(body9)
    lz9 = next((s for s in secs9 if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA), None)
    raw19 = next((d for t, d in secs9 if isinstance(t, int) and t == 0x19), None)
    if not raw19 or not raw19.startswith(b"NVAR"):
        raise RuntimeError("9221315B missing NVAR section 0x19")

    raw19_ba = bytearray(raw19)
    z = raw19_ba.find(b"\x00", 11)
    sp = z + 1
    best_off = None
    best_len = -1
    while sp + 10 < len(raw19_ba) and raw19_ba[sp : sp + 4] == b"NVAR":
        ssz = struct.unpack_from("<H", raw19_ba, sp + 4)[0]
        if ssz < 10 or sp + ssz > len(raw19_ba):
            break
        ze = raw19_ba.find(b"\x00", sp + 11, sp + ssz)
        if ze > sp + 11 and raw19_ba[sp + 11 : ze] == b"IntelSetup":
            dlen = (sp + ssz) - (ze + 1)
            if dlen > best_len:
                best_len = dlen
                best_off = ze + 1
        sp += ssz
    if best_off is None:
        raise RuntimeError("IntelSetup not found inside 9221315B")

    changed = 0
    for c in ctrls:
        if c["voff"] + c["width"] <= best_len:
            want = _pack_val(c["target"], c["width"])
            if bytes(raw19_ba[best_off + c["voff"] : best_off + c["voff"] + c["width"]]) != want:
                raw19_ba[best_off + c["voff"] : best_off + c["voff"] + c["width"]] = want
                changed += 1

    if changed:
        if lz9:
            orig_lzhdr = bytearray(lz9[1][:20])
            doff = struct.unpack_from("<H", lz9[1], 16)[0]
            orig_pl = lz9[1][doff - 4 :]
            inner = []
            after_lz = False
            for item in secs9:
                if item[0] == 0x02 and item[1][:16] == ac.GUID_LZMA:
                    after_lz = True
                    continue
                if after_lz and isinstance(item[0], int):
                    st, sd = item
                    inner.append((st, bytes(raw19_ba) if st == 0x19 else sd))
            inner_stream = cr.build_sections(inner)
            comp = cr.lzma_compress_efi_with_hdr(inner_stream, orig_pl)
            attr_val = struct.unpack_from("<H", orig_lzhdr, 18)[0] | 0x01
            struct.pack_into("<H", orig_lzhdr, 18, attr_val)
            new_body9 = cr.build_sections([(0x02, bytes(orig_lzhdr) + comp)])
        else:
            direct9 = [(st, bytes(raw19_ba) if st == 0x19 else sd) for st, sd in secs9 if isinstance(st, int)]
            new_body9 = cr.build_sections(direct9)
        new_ffs9 = cr.build_ffs(u51.G_922_LE, ft9, attr9, new_body9, state=0xF8)
        cr.replace_or_relocate_ffs(buf, u51.G_922_LE, new_ffs9)
    return changed


def _parse_spf_controls_by_ptr(spf_bytes: bytes) -> dict[int, list[int]]:
    """
    Scan $SPF CONTROL_INFO blocks via structural header pointer table.
    Returns mapping: ControlPtr (pkg_rel) -> list of offsets in spf_bytes.
    """
    ctrl_pool_off = struct.unpack_from("<I", spf_bytes, 0x30)[0] if len(spf_bytes) >= 0x40 else 0
    ctrl_end_off = struct.unpack_from("<I", spf_bytes, 0x34)[0] if len(spf_bytes) >= 0x40 else len(spf_bytes)
    if ctrl_pool_off == 0 or ctrl_end_off > len(spf_bytes) or ctrl_pool_off >= ctrl_end_off:
        ctrl_pool_off = 0
        ctrl_end_off = len(spf_bytes)

    by_ptr: dict[int, list[int]] = {}
    pos = ctrl_pool_off
    # Each CONTROL_INFO has signature FFFF0000 09000000 at +0x04..+0x0B or ControlDataWidth at +0x38 / +0x24.
    # Support both AMITSE layouts (0x40-byte header with +0x40 defaults, or 0x2C-byte header).
    while pos + 0x40 <= ctrl_end_off:
        # Layout A (0x40-byte CONTROL_INFO, X99 Grantley standard):
        #   +0x00 u16 ControlType, +0x10 u32 NumDefaults, +0x1C u32 ControlPtr, +0x38 u16 DataWidth
        idx = spf_bytes.find(b"\xff\xff\x00\x00\x09\x00\x00\x00", pos, ctrl_end_off)
        if idx == -1:
            break
        # Determine whether this is Layout B (idx - 4, AMITSE Setup compact: c+0x14=ControlPtr, c+0x24=dw, c+0x2C=defs)
        c = idx - 4
        if c >= 0 and c + 0x34 <= len(spf_bytes):
            ctype = struct.unpack_from("<H", spf_bytes, c)[0]
            cptr = struct.unpack_from("<I", spf_bytes, c + 0x14)[0]
            dw = struct.unpack_from("<H", spf_bytes, c + 0x24)[0]
            if ctype in (6, 7, 8) and dw in (1, 2, 4, 8):
                by_ptr.setdefault(cptr, []).append(c)
        pos = idx + 1
    return by_ptr


def _find_spf_intel_controls(spf_bytes: bytes, ctrls: list[dict]) -> list[tuple[dict, int, int]]:
    """
    Match Platform IFR controls inside $SPF CONTROL_INFO pool.
    Returns list of (ctrl_dict, spf_ctrl_offset, layout_base_offset) where
    layout_base_offset is the offset of Failsafe default value inside spf_bytes:
      - Layout B (compact, 0x2C hdr): +0x2C (Failsafe), +0x2C+dw (Optimal), +0x2C+2*dw (ndef list)
      - Layout A (full, 0x40 hdr):    +0x40 (Failsafe), +0x40+dw (Optimal), +0x40+2*dw (ndef list)
    """
    hits: list[tuple[dict, int, int]] = []
    # Build lookup by exact pkg_rel and QID
    by_rel = {c["pkg_rel"]: c for c in ctrls}

    # First try exact scan for Layout B (0xFF 0xFF 0x00 0x00 0x09 0x00 0x00 0x00 at c+4)
    # where c+0x14 is ControlPtr (pkg_rel), c+0x24 is dw, c+0x2C is Failsafe default.
    pos = 0
    matched_names: set[str] = set()
    while True:
        idx = spf_bytes.find(b"\xff\xff\x00\x00\x09\x00\x00\x00", pos)
        if idx == -1:
            break
        c = idx - 4
        if c >= 0 and c + 0x34 <= len(spf_bytes):
            cptr = struct.unpack_from("<I", spf_bytes, c + 0x14)[0]
            dw = struct.unpack_from("<H", spf_bytes, c + 0x24)[0]
            if cptr in by_rel and dw in (1, 2, 4, 8):
                ctrl = by_rel[cptr]
                if dw == ctrl["width"]:
                    hits.append((ctrl, c, c + 0x2C))
                    matched_names.add(ctrl["name"])
        pos = idx + 1

    # Fallback scan for Layout A (AMITSE 0x40-byte CONTROL_INFO header:
    # u32 CtrlDataWidth at +0x38, ControlPtr at +0x1C or scanned within header)
    if len(matched_names) < len(ctrls):
        missing_rels = {c["pkg_rel"]: c for c in ctrls if c["name"] not in matched_names}
        for rel, ctrl in missing_rels.items():
            pat = struct.pack("<I", rel)
            p = 0
            while True:
                idx = spf_bytes.find(pat, p)
                if idx == -1:
                    break
                # Layout A candidates: c = idx - 0x1C, or c = idx - 0x14
                for delta, def_off, dw_off in ((0x1C, 0x40, 0x38), (0x14, 0x2C, 0x24)):
                    c = idx - delta
                    if c < 0 or c + def_off + 2 * ctrl["width"] > len(spf_bytes):
                        continue
                    dw = struct.unpack_from("<H", spf_bytes, c + dw_off)[0]
                    ctype = struct.unpack_from("<H", spf_bytes, c)[0]
                    if dw == ctrl["width"] and ctype in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
                        hits.append((ctrl, c, c + def_off))
                        matched_names.add(ctrl["name"])
                        break
                if ctrl["name"] in matched_names:
                    break
                p = idx + 1

    return hits


def _patch_spf_intelsetup(buf: bytearray, ctrls: list[dict]) -> int:
    hit_spf = u51.find_ffs_raw(bytes(buf), cr.G_SPF_LE)
    if not hit_spf:
        return 0
    _, fts, attrs, bodys = hit_spf
    secss = ac.parse_sections(bodys)
    lzs = next((s for s in secss if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA), None)
    if lzs:
        orig_lzhdr = bytearray(lzs[1][:20])
        doff = struct.unpack_from("<H", lzs[1], 16)[0]
        orig_pl = lzs[1][doff - 4 :]
        dec = ac.lzma_decompress_efi(orig_pl)
        dsecs = [(t, d) for t, d in ac.parse_sections(dec) if isinstance(t, int)]
    else:
        dsecs = [(t, d) for t, d in secss if isinstance(t, int)]
    sec18 = next((d for t, d in dsecs if t == 0x18), None)
    if not sec18 or sec18[16:20] != b"$SPF":
        return 0

    spf_ba = bytearray(sec18[16:])
    hits = _find_spf_intel_controls(bytes(spf_ba), ctrls)
    if len(hits) < len(ctrls):
        found = {c["name"] for c, _, _ in hits}
        missing = sorted({c["name"] for c in ctrls} - found)
        raise RuntimeError(f"$SPF missing Platform controls: {missing}")

    updated = 0
    for ctrl, c_off, def_abs in hits:
        dw = ctrl["width"]
        want = _pack_val(ctrl["target"], dw)
        if bytes(spf_ba[def_abs : def_abs + dw]) != want:
            spf_ba[def_abs : def_abs + dw] = want
            updated += 1
        if bytes(spf_ba[def_abs + dw : def_abs + 2 * dw]) != want:
            spf_ba[def_abs + dw : def_abs + 2 * dw] = want
            updated += 1

        # Trailing explicit ndef array (DefaultId 0 / 1)
        ndef_off = c_off + (0x10 if def_abs - c_off == 0x40 else 0x0C)
        ndef = struct.unpack_from("<I", spf_ba, ndef_off)[0]
        if 0 < ndef <= 16:
            stride = 2 + ((dw + 1) & ~1)
            arr_off = def_abs + 2 * dw
            for k in range(ndef):
                e = arr_off + k * stride
                if e + 2 + dw <= len(spf_ba):
                    did = struct.unpack_from("<H", spf_ba, e)[0]
                    if did in (0, 1) and bytes(spf_ba[e + 2 : e + 2 + dw]) != want:
                        spf_ba[e + 2 : e + 2 + dw] = want
                        updated += 1

    if updated:
        new_sec18 = sec18[:16] + bytes(spf_ba)
        new_dsecs = [(t, new_sec18 if t == 0x18 else d) for t, d in dsecs]
        if lzs:
            inner_stream = cr.build_sections(new_dsecs)
            comp = cr.lzma_compress_efi_with_hdr(inner_stream, orig_pl)
            attr_val = struct.unpack_from("<H", orig_lzhdr, 18)[0] | 0x01
            struct.pack_into("<H", orig_lzhdr, 18, attr_val)
            new_bodys = cr.build_sections([(0x02, bytes(orig_lzhdr) + comp)])
        else:
            new_bodys = cr.build_sections(new_dsecs)
        new_ffss = cr.build_ffs(cr.G_SPF_LE, fts, attrs, new_bodys, state=0xF8)
        cr.replace_or_relocate_ffs(buf, cr.G_SPF_LE, new_ffss)
    return updated


def _patch_platform_ifr(buf: bytearray, ctrls: list[dict]) -> int:
    hit_plat = u51.find_ffs_raw(bytes(buf), u51.G_PLAT_LE)
    if not hit_plat:
        raise RuntimeError("Platform FFS (ABBCE13D) not found")
    _, ft_p, attr_p, body_p = hit_plat
    mods, _ = ac.extract_modules(bytes(buf))
    new_pe = bytearray(mods[ac.GUID_PLAT]["pe"])

    changed = 0
    for c in ctrls:
        # ONE_OF_OPTION (0x09) flags update
        for coff, flags, val in c["opts"]:
            new_flags = (flags & ~0x30) | 0x30 if val == c["target"] else (flags & ~0x30)
            if new_pe[coff + 4] != new_flags:
                new_pe[coff + 4] = new_flags
                changed += 1
        # Explicit EFI_IFR_DEFAULT (0x5B) update for DefaultId 0 & 1
        for coff, def_id, _val_type, val_len in c["defaults5b"]:
            if def_id in (0, 1):
                want = _pack_val(c["target"], val_len)
                if bytes(new_pe[coff + 5 : coff + 5 + val_len]) != want:
                    new_pe[coff + 5 : coff + 5 + val_len] = want
                    changed += 1

    if changed:
        fixed_pe = cr.recompute_pe_checksum(bytes(new_pe))
        new_body = u51.rebuild_pe_ffs_body(body_p, fixed_pe)
        new_ffs = cr.build_ffs(u51.G_PLAT_LE, ft_p, attr_p, new_body, state=0xF8)
        cr.replace_or_relocate_ffs(buf, u51.G_PLAT_LE, new_ffs)
    return changed


def patch_v55_sweetspot_4stores(buf: bytearray, offsets: dict[str, int]) -> list[str]:
    mods, _ = ac.extract_modules(bytes(buf))
    plat_pe = mods[ac.GUID_PLAT]["pe"]
    ctrls = find_v55_platform_controls(plat_pe, offsets)

    actions: list[str] = []
    n_nv = _patch_nvar_intelsetup(buf, ctrls)
    if n_nv:
        actions.append(f"NVRAM_v55(x{n_nv})")
    n_922 = _patch_9221315b_intelsetup(buf, ctrls)
    if n_922:
        actions.append(f"9221315B_v55(x{n_922})")
    n_spf = _patch_spf_intelsetup(buf, ctrls)
    if n_spf:
        actions.append(f"$SPF_v55(x{n_spf})")
    n_ifr = _patch_platform_ifr(buf, ctrls)
    if n_ifr:
        actions.append(f"PlatIFR_v55(x{n_ifr})")
    return actions


def verify_v55_4stores(post8: bytes, offsets: dict[str, int]) -> list[str]:
    """Read back ALL 4 default stores and assert every v5.5 sweet-spot field matches."""
    issues: list[str] = []
    mods, _ = ac.extract_modules(post8)
    plat_pe = mods[ac.GUID_PLAT]["pe"]
    ctrls = find_v55_platform_controls(plat_pe, offsets)

    # 1. FV_NVRAM StdDefaults (FV0/FV1)
    for rs in (0x000000, 0x040000):
        _, _, vmap = cr.find_stddef_longest(post8, rs)
        if "IntelSetup" not in vmap:
            continue
        data_abs, data_b = vmap["IntelSetup"]
        for c in ctrls:
            if c["voff"] + c["width"] <= len(data_b):
                got = _unpack_val(post8, data_abs + c["voff"], c["width"])
                if got != c["target"]:
                    issues.append(f"NVRAM@0x{rs:X} {c['name']}=0x{got:X} != 0x{c['target']:X}")

    # 2. 9221315B
    hit922 = u51.find_ffs_raw(post8, u51.G_922_LE)
    if hit922:
        secs9 = ac.parse_sections(hit922[3])
        raw19 = next((d for t, d in secs9 if isinstance(t, int) and t == 0x19), None)
        if raw19 and raw19.startswith(b"NVAR"):
            z = raw19.find(b"\x00", 11)
            sp = z + 1
            best_off = None
            best_len = -1
            while sp + 10 < len(raw19) and raw19[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", raw19, sp + 4)[0]
                if ssz < 10 or sp + ssz > len(raw19):
                    break
                ze = raw19.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11 and raw19[sp + 11 : ze] == b"IntelSetup":
                    dlen = (sp + ssz) - (ze + 1)
                    if dlen > best_len:
                        best_len = dlen
                        best_off = ze + 1
                sp += ssz
            if best_off is not None:
                for c in ctrls:
                    got = _unpack_val(raw19, best_off + c["voff"], c["width"])
                    if got != c["target"]:
                        issues.append(f"9221315B {c['name']}=0x{got:X} != 0x{c['target']:X}")

    # 3. $SPF
    hit_spf = u51.find_ffs_raw(post8, cr.G_SPF_LE)
    if hit_spf:
        secss = ac.parse_sections(hit_spf[3])
        lzs = next((s for s in secss if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA), None)
        if lzs:
            doff = struct.unpack_from("<H", lzs[1], 16)[0]
            dec = ac.lzma_decompress_efi(lzs[1][doff - 4 :])
            dsecs = [(t, d) for t, d in ac.parse_sections(dec) if isinstance(t, int)]
        else:
            dsecs = [(t, d) for t, d in secss if isinstance(t, int)]
        sec18 = next((d for t, d in dsecs if t == 0x18), None)
        if sec18 and sec18[16:20] == b"$SPF":
            spf_b = sec18[16:]
            hits = _find_spf_intel_controls(spf_b, ctrls)
            if len(hits) < len(ctrls):
                issues.append(f"$SPF control match incomplete: {len(hits)}/{len(ctrls)}")
            for ctrl, c_off, def_abs in hits:
                dw = ctrl["width"]
                g0 = _unpack_val(spf_b, def_abs, dw)
                g1 = _unpack_val(spf_b, def_abs + dw, dw)
                if g0 != ctrl["target"] or g1 != ctrl["target"]:
                    issues.append(f"$SPF {ctrl['name']}=({g0},{g1}) != {ctrl['target']}")

    # 4. Platform IFR
    for c in ctrls:
        for _coff, flags, val in c["opts"]:
            want_set = val == c["target"]
            if want_set and (flags & 0x30) != 0x30:
                issues.append(f"PlatIFR {c['name']} opt val={val} missing 0x30 default")
            if not want_set and (flags & 0x30) != 0:
                issues.append(f"PlatIFR {c['name']} opt val={val} still has default flags 0x{flags:02X}")
        for coff, def_id, _val_type, val_len in c["defaults5b"]:
            if def_id in (0, 1):
                got = _unpack_val(plat_pe, coff + 5, val_len)
                if got != c["target"]:
                    issues.append(f"PlatIFR {c['name']} 0x5B defId={def_id} got={got} != {c['target']}")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="SnowMod-X99BIOS v5.5 upgrade & 4-store sweet-spot module")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="In-memory only, zero disk writes")
    mode.add_argument("--apply", action="store_true", help="Write updated images to disk")
    parser.add_argument("--board", default=None, help="Single board directory name filter")
    parser.add_argument(
        "--defaults-only",
        action="store_true",
        help="Only synchronize v5.5 4-store sweet-spot defaults without recompiling drivers",
    )
    args = parser.parse_args()

    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    if args.board:
        bdirs = [d for d in bdirs if d.name == args.board]
        if not bdirs:
            raise SystemExit(f"Board not found: {args.board}")

    a134_cache: dict[tuple[int, str], bytes] = {}
    s3_cache: dict[int, bytes] = {}
    mp_cache: dict[tuple[int, str], bytes] = {}
    brand_cache: dict[tuple, bytes] = {}

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        total_images = 0
        total_modified = 0

        for bdir in bdirs:
            bak8 = cr.get_bak8(bdir)
            ifd_me = cr.get_bak_16m_prefix(bdir)
            baks, _ = ac.extract_modules(bak8)
            intel_size = cr.get_intelsetup_size(bak8)
            bmeta = load_board_meta(bdir.name)
            offsets = resolve_intel_offsets(intel_size, bmeta)
            targets = cr.find_target_8ms(bdir)

            prim = ac.find_primary_8m(bdir)
            pmods, _ = ac.extract_modules(prim.read_bytes())
            cur_diag = ac.analyze_a134(pmods[ac.GUID_A134]["pe"])["diag"]
            cur_brand_pe = pmods.get(ac.GUID_BRAND, {}).get("pe") or b""
            # 公共驱动升级后，旧入口重编译时也必须标注真实版本。
            from datetime import date
            v55_brand = make_v55_brand(bp._extract_brand_fields(cur_brand_pe), bdir.name,
                                       "v5.6", date.today().strftime("%m/%d/%Y"))
            brand_pe = None if args.defaults_only else u51.compile_brand(v55_brand, brand_cache, tmp_dir)

            for path8, kind in targets:
                total_images += 1
                is_def = "_DEF_" in path8.name
                orig_8m = path8.read_bytes()
                buf = bytearray(orig_8m)
                changes: list[str] = []

                mods, pre_errs = ac.extract_modules(bytes(buf))
                if pre_errs:
                    raise RuntimeError(f"Pre-existing container errors on {path8}: {pre_errs}")

                if not args.defaults_only:
                    # 1. A134C001 v5.5 (with SmOcSnap, ocBins==7, MSR 0x601, <=1000mV)
                    cur_a134 = mods[ac.GUID_A134]
                    cur_info = ac.analyze_a134(cur_a134["pe"])
                    if bdir.name in cr.DIAG_OVERRIDES:
                        diag_tag = cr.DIAG_OVERRIDES[bdir.name]
                    elif cur_info["diag"] and cur_info["diag"] != "-":
                        diag_tag = cur_info["diag"]
                    elif cur_diag and cur_diag != "-":
                        diag_tag = cur_diag
                    else:
                        clean_prefix = re.sub(r"[^A-Za-z0-9]", "", bdir.name)[:5]
                        diag_tag = f"{clean_prefix}A134Dig"
                    new_a134_pe = cr.compile_a134(intel_size, diag_tag, a134_cache, tmp_dir)
                    if (not u51.pe_logical_equal(cur_a134["pe"], new_a134_pe)) or (
                        cur_a134.get("depex") != cr.A134_DEPEX
                    ):
                        ui = "A134C001\x00".encode("utf-16le")
                        body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, new_a134_pe), (0x15, ui)])
                        new_ffs = cr.build_ffs(cr.G_A134_LE, 0x07, 0x00, body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, cr.G_A134_LE, new_ffs)
                        changes.append(f"A134C001_v5.6({intel_size:#x},{diag_tag})")

                    # 2. X99MpAll v5.5 (dual-socket only)
                    if ac.GUID_MPALL in mods:
                        cur_mp = mods[ac.GUID_MPALL]
                        mp_ui = cur_mp["ui"]
                        mp_prefix = mp_ui.replace("MpAll", "")
                        new_mp_pe = u51.compile_mpall(intel_size, mp_prefix, mp_cache, tmp_dir)
                        if (not u51.pe_logical_equal(cur_mp["pe"], new_mp_pe)) or (
                            cur_mp.get("depex") != cr.A134_DEPEX
                        ):
                            ui = f"{mp_ui}\x00".encode("utf-16le")
                            body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, new_mp_pe), (0x15, ui)])
                            new_ffs = cr.build_ffs(u51.G_MPALL_LE, 0x07, 0x00, body, state=0xF8)
                            cr.replace_or_relocate_ffs(buf, u51.G_MPALL_LE, new_ffs)
                            changes.append(f"{mp_ui}_v5.6")

                    # 3. A134S3Pei v5.5 (32-bit IA32 XIP in FV[2])
                    base_s3 = u51.compile_a134s3_base(intel_size, s3_cache, tmp_dir)
                    s3_act = u51.inject_a134s3pei(buf, base_s3)
                    if s3_act:
                        changes.append(f"{s3_act}_v5.6")

                    # 4. SnowModBrandDxe v5.5 (12/23/2026)
                    cur_br = mods.get(ac.GUID_BRAND)
                    if cur_br and brand_pe and not u51.pe_logical_equal(cur_br["pe"], brand_pe):
                        ui = "SnowModBrandDxe\x00".encode("utf-16le")
                        body = cr.build_sections([(0x13, u51.BRAND_DEPEX), (0x10, brand_pe), (0x15, ui)])
                        new_ffs = cr.build_ffs(u51.G_BRAND_LE, 0x07, 0x00, body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, u51.G_BRAND_LE, new_ffs)
                        changes.append(f"Brand({v55_brand['brand_tag']})")

                # 5. v5.5 4-store sweet-spot defaults (ONLY non-_DEF images)
                if not is_def:
                    changes.extend(patch_v55_sweetspot_4stores(buf, offsets))

                # 6. Restore outer DEPEX, sync NVRAM tails & normalize FV PAD/alignment
                changes.extend(u51.restore_missing_outer_depex(buf, bak8))
                changes.extend(cr.sync_nvram(buf, bak8, is_def=is_def))
                changes.extend(cr.normalize_fvs_pads_and_alignment(buf))

                # 7. Full in-memory verification
                post_bytes = bytes(buf)
                assert len(post_bytes) == 0x800000
                depex_errs = u51.check_outer_depex_preserved(bak8, post_bytes)
                if depex_errs:
                    raise AssertionError(f"DEPEX check failed on {path8}: {depex_errs}")
                fit_ok, fit_msg = ac.check_fit_and_ucode(post_bytes)
                if not fit_ok:
                    raise AssertionError(f"FIT check failed on {path8}: {fit_msg}")
                p_mods, p_errs = ac.extract_modules(post_bytes)
                p_errs.extend(ac.check_spf_integrity(bak8, post_bytes, baks, p_mods))
                if p_errs:
                    raise AssertionError(f"Container errors on {path8}: {p_errs}")
                nv_chk = ac.audit_nvram(bak8, post_bytes, is_def=is_def)
                if nv_chk["issues"]:
                    raise AssertionError(f"NVRAM errors on {path8}: {nv_chk['issues']}")
                dxe_items = ad.audit_rom_ffs(post_bytes)
                dxe_bad = [it for it in dxe_items if not it["passed"]]
                if dxe_bad:
                    raise AssertionError(f"DXE audit failed on {path8}: {dxe_bad}")
                if not path8.name.endswith(("EN_8M.bin", "EN_DEF_8M.bin")):
                    loc_res = xbl.verify_localization(post_bytes)
                    if not loc_res["passed"]:
                        raise AssertionError(f"Localization failed on {path8}: {loc_res['issues']}")
                if not args.defaults_only:
                    a134_pe = p_mods[ac.GUID_A134]["pe"]
                    a134_info = ac.analyze_a134(a134_pe)
                    if not all(k in a134_pe for k in (b"SmOcSnap", b"SmPerfSnap")):
                        raise AssertionError(f"v5.6 snapshots missing in A134C001 on {path8}")
                    if not a134_info["pwr_snap_v2"]:
                        raise AssertionError(f"SmPwrSnap v2 signature (SPW1/168B/EndOfDxe) missing in A134C001 on {path8}")
                    if not a134_info["end_of_dxe"]:
                        raise AssertionError(f"EndOfDxe capability missing in A134C001 on {path8}")
                    if u51.GUID_A134S3 not in p_mods:
                        raise AssertionError(f"A134S3Pei missing on {path8}")
                    s3_chk, _, _ = ac.pe_checksum_valid(p_mods[u51.GUID_A134S3]["pe"])
                    if not s3_chk:
                        raise AssertionError(f"A134S3Pei PE CheckSum invalid on {path8}")
                if not is_def:
                    v55_errs = verify_v55_4stores(post_bytes, offsets)
                    if v55_errs:
                        raise AssertionError(f"v5.5 4-store verification failed on {path8}: {v55_errs}")

                if post_bytes != orig_8m:
                    total_modified += 1
                    print(f"[{'DRY' if args.dry_run else 'WRITE'}] {bdir.name}/{path8.name}: {', '.join(changes)}")
                    if args.apply:
                        path8.write_bytes(post_bytes)
                        rom_path = path8.with_name(path8.name.replace("_8M.bin", ".ROM"))
                        if rom_path.exists():
                            use_prefix = ifd_me if ifd_me is not None else rom_path.read_bytes()[:0x800000]
                            rom_path.write_bytes(use_prefix + post_bytes)
                else:
                    print(f"[CLEAN] {bdir.name}/{path8.name}: converged")

            if args.apply and (bdir / "src").is_dir():
                src_efis = sorted((bdir / "src").glob("*.efi"))
                if src_efis:
                    prim_mods, _ = ac.extract_modules(prim.read_bytes())
                    for src_efi in src_efis:
                        nm = src_efi.name
                        if nm == "A134C001.efi" and ac.GUID_A134 in prim_mods:
                            new_pe = prim_mods[ac.GUID_A134]["pe"]
                        elif nm.endswith("MpAll.efi") and ac.GUID_MPALL in prim_mods:
                            new_pe = prim_mods[ac.GUID_MPALL]["pe"]
                        elif nm == "SnowModBrandDxe.efi" and ac.GUID_BRAND in prim_mods:
                            new_pe = prim_mods[ac.GUID_BRAND]["pe"]
                        else:
                            continue
                        if src_efi.read_bytes() != new_pe:
                            src_efi.write_bytes(new_pe)
                            print(f"[WRITE] {bdir.name}/src/{nm} synced ({len(new_pe)}B)")

        print(
            f"\nSummary: {total_images} images checked, "
            f"{total_modified} images {'would be modified' if args.dry_run else 'updated'}."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
