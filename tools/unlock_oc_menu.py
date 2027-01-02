#!/usr/bin/env python3
"""
Unlock hidden overclocking menu entries on 5 X99 motherboards (20 image files):

  1. Huananzhi-X99-4MF       (X94MF005): Platform Form 0x0001 Ref(0x03F0)
     SuppressIf TRUE (0a 82 46 02) -> FALSE (0a 82 47 02).
  2. Angxun-X99-QD3-V2.0     (X9QD3003): Platform Form 0x0001 Ref(0x03F0)
     SuppressIf IntelSetup[0x163D]==0 (12 06 fd 13 00 00) -> ==0x00FF (ff 00).
  3. Koenao-ZX-DU99D4-V1.41  (DU994400): Platform Form 0x0001 Ref(0x03F0)
     SuppressIf IntelSetup[0x1617]==0 (12 06 c7 13 00 00) -> ==0x00FF (ff 00).
  4. TG-X99G581              (X99H8816): Platform Form 0x0001 Ref(0x03F0)
     SuppressIf IntelSetup[0x15F6]==0 (12 06 a1 13 00 00) -> ==0x00FF (ff 00).
  5. EVGA-X99-FTW-K          (1ASUX208): 3-layer unlock:
     (a) Platform Form 0x0001 Ref(0x03F0):
         SuppressIf UINT64(1) (45 0a 01 00*7) -> UINT64(0) (45 0a 00*8).
     (b) AMITSE (B1DA0ADF) gPagesToRemove:
         Zero the 32B Platform Form 0x0001 entry immediately before NULL terminator.
     (c) Setup (899407D7) Form 0x2712 Ref(0x2855) (Performance Tuning):
         SuppressIf QID=0x0010 Setup[0x1DF]==1 (12 06 10 00 01 00) -> ==0x00FF (ff 00).
         Leaves Setup[0x1DF] default intact so other 7 hidden entries stay hidden.

Safety:
  - Dynamic IFR parsing (no hard-coded offsets).
  - Zero-move FV update: overwrite in-place only if aligned 8B slot size matches exactly;
    otherwise replace old slot with an equal-size valid PAD (0xF0) FFS and append the
    rebuilt FFS into the FV trailing 0xFF slack (never leaving bare >=8B 0xFF gaps).
  - Preserves outer 0x13 DXE_DEPEX, inner sibling sections (e.g., EVGA AMITSE 0x18),
    exact 64-bit LZMA length, PROCESSING_REQUIRED bit, PE CheckSum, IFD/ME prefix, and FIT.
  - Verifies post-patch modules, FV header checksum, FIT/ucode, extract_modules, and $SPF.

Usage:
    python tools/unlock_oc_menu.py --dry-run
    python tools/unlock_oc_menu.py --apply
    python tools/unlock_oc_menu.py --dry-run --board EVGA-X99-FTW-K
"""

from __future__ import annotations

import argparse
import json
import pathlib
import struct
import sys
import uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import audit_convergence as ac  # noqa: E402
import clean_help_defaults as chd  # noqa: E402
import x99bios as xb  # noqa: E402

TARGET_BOARDS = [
    "Huananzhi-X99-4MF",
    "Angxun-X99-QD3-V2.0",
    "Koenao-ZX-DU99D4-V1.41",
    "TG-X99G581",
    "EVGA-X99-FTW-K",
]

GUID_PLATFORM = "ABBCE13D-E25A-4D9F-A1F9-2F7710786892"
GUID_SETUP = "899407D7-99FE-43D8-9A21-79EC328CAC21"
GUID_AMITSE = "B1DA0ADF-4F77-4070-A88E-BFFE1C60529A"

SETUP_FORMSET_GUID_LE = bytes.fromhex("4a10597b0dc0584187fff04d6396a915")
PLAT_FORMSET_GUID_LE = bytes.fromhex("43d687eca4ebb54ba1e53f3e36b20da9")
GPAGEIDINFO_START_GUID_LE = bytes.fromhex("beec049265a6d34986de081299e223ef")

EVGA_GPT_PREV = SETUP_FORMSET_GUID_LE + struct.pack("<I", 0x2716) + b"\x00" * 12
EVGA_GPT_PLAT = PLAT_FORMSET_GUID_LE + struct.pack("<I", 0x0001) + b"\x00" * 12
EVGA_GPT_NULL = b"\x00" * 32
EVGA_GPT_AFTER = GPAGEIDINFO_START_GUID_LE

EVGA_GPT_PATCHED_SIG = EVGA_GPT_PREV + EVGA_GPT_NULL + EVGA_GPT_NULL + EVGA_GPT_AFTER
EVGA_GPT_UNPATCHED_SIG = EVGA_GPT_PREV + EVGA_GPT_PLAT + EVGA_GPT_NULL + EVGA_GPT_AFTER


def get_outer_dxe_depex(ffs_raw: bytes) -> bytes | None:
    """Return outer 0x13 (DXE_DEPEX) section payload bytes from an FFS file."""
    for st, sd in ac.parse_sections(ffs_raw[24:]):
        if isinstance(st, int) and st == 0x13:
            return sd
    return None


def find_ffs_by_guid_prefix(buf: bytes, guid_prefix: str) -> dict | None:
    """Locate a top-level FFS file matching guid_prefix (case-insensitive) inside buf."""
    gp = guid_prefix.upper()
    fvs = xb.find_top_fvs(buf)
    for fv_i, fv in enumerate(fvs):
        for f in fv["files"]:
            if f["guid"].upper().startswith(gp):
                info = xb.unpack_ffs_pe_info(f["raw"])
                if info is None:
                    raise RuntimeError(f"FFS {f['guid']} found in FV[{fv_i}] but PE could not be unpacked")
                return {"fv_idx": fv_i, "fv": fv, "file": f, "info": info}
    return None


def find_all_form_pkgs(pe_bytes: bytes) -> list[tuple[int, bytes]]:
    """Find all EFI_HII_PACKAGE_FORMS (type 0x02) starting with EFI_IFR_FORM_SET (0x0E)."""
    pkgs: list[tuple[int, bytes]] = []
    i = 0
    n = len(pe_bytes)
    while i < n - 10:
        if pe_bytes[i + 3] == 0x02 and pe_bytes[i + 4] == 0x0E:
            plen = struct.unpack_from("<I", pe_bytes, i)[0] & 0xFFFFFF
            op_len = pe_bytes[i + 5] & 0x7F
            if 0x20 <= plen <= n - i and op_len >= 0x16:
                pkgs.append((i, pe_bytes[i : i + plen]))
                i += plen
                continue
        i += 1
    return pkgs


def find_ref_suppress_if(
    form_pkg: bytes, parent_form_id: int, target_form_id: int, label: str
) -> tuple[int, int]:
    """
    Walk form_pkg and locate the innermost EFI_IFR_SUPPRESS_IF (0x0A) enclosing
    the unique EFI_IFR_REF (0x0F) from parent_form_id -> target_form_id.
    Returns (sup_off, expr_off) relative to form_pkg.
    """
    pos = 4
    n = len(form_pkg)
    cur_form: int | None = None
    scope: list[tuple[int, int]] = []
    matches: list[tuple[int, int]] = []

    while pos + 2 <= n:
        op = form_pkg[pos]
        ln = form_pkg[pos + 1] & 0x7F
        sc = bool(form_pkg[pos + 1] & 0x80)
        if ln < 2 or pos + ln > n:
            raise RuntimeError(f"{label}: Corrupt IFR opcode at 0x{pos:X} (op=0x{op:02X}, ln={ln})")
        if op == 0x01 and ln >= 6:
            cur_form = struct.unpack_from("<H", form_pkg, pos + 2)[0]
        elif op == 0x0F and ln >= 15 and cur_form == parent_form_id:
            tfid = struct.unpack_from("<H", form_pkg, pos + 13)[0]
            if tfid == target_form_id:
                sup_off = None
                for sop, soff in reversed(scope):
                    if sop == 0x0A:
                        sup_off = soff
                        break
                if sup_off is None:
                    raise RuntimeError(
                        f"{label}: Ref(0x{target_form_id:04X}) in Form 0x{parent_form_id:04X} "
                        f"@0x{pos:X} has no enclosing SuppressIf"
                    )
                matches.append((pos, sup_off))
        elif op == 0x29 and scope:
            popped_op, _ = scope.pop()
            if popped_op == 0x01:
                cur_form = None
        if sc:
            scope.append((op, pos))
        pos += ln

    if len(matches) != 1:
        raise RuntimeError(
            f"{label}: Expected exactly 1 Ref(0x{target_form_id:04X}) in Form 0x{parent_form_id:04X}, "
            f"found {len(matches)}: {matches}"
        )

    _ref_off, sup_off = matches[0]
    if form_pkg[sup_off : sup_off + 2] != b"\x0a\x82":
        raise RuntimeError(
            f"{label}: Unexpected SuppressIf header at 0x{sup_off:X}: "
            f"{form_pkg[sup_off : sup_off + 4].hex()}"
        )
    return sup_off, sup_off + 2


def recompute_pe_checksum_if_needed(orig_pe: bytes, pe_buf: bytearray) -> bytes:
    """Unconditionally recompute PE OptionalHeader CheckSum for modified modules."""
    e_lfanew = xb.u32(orig_pe, 0x3C)
    struct.pack_into("<I", pe_buf, e_lfanew + 24 + 64, xb.pe_checksum(pe_buf))
    new_pe = bytes(pe_buf)
    assert len(new_pe) == len(orig_pe), "PE size changed unexpectedly"
    return new_pe


def patch_platform_oc_pe(orig_pe: bytes, label: str) -> tuple[str, bytes, str]:
    """
    Patch Platform (ABBCE13D) Form 0x0001 Ref(0x03F0) SuppressIf expression.
    Returns (status, new_pe, detail).
    """
    form_pkg = ac._extract_plat_form_pkg(orig_pe)
    if form_pkg is None:
        raise RuntimeError(f"{label}: Platform IFR form_pkg not found")
    if orig_pe.count(form_pkg) != 1:
        raise RuntimeError(f"{label}: Platform IFR form_pkg occurrence count != 1")
    fp_off = orig_pe.find(form_pkg)
    sup_off, expr_off = find_ref_suppress_if(form_pkg, 0x0001, 0x03F0, f"{label}/Platform")

    pe_buf = bytearray(orig_pe)
    abs_expr = fp_off + expr_off
    b2 = bytes(pe_buf[abs_expr : abs_expr + 2])
    b6 = bytes(pe_buf[abs_expr : abs_expr + 6])
    b10 = bytes(pe_buf[abs_expr : abs_expr + 10])

    # Case 1: EFI_IFR_TRUE / EFI_IFR_FALSE (4MF)
    if b2 == b"\x46\x02":
        pe_buf[abs_expr] = 0x47
        return "patched", recompute_pe_checksum_if_needed(orig_pe, pe_buf), f"Platform@0x{sup_off:X}: 4602->4702"
    if b2 == b"\x47\x02":
        return "already", orig_pe, f"Platform@0x{sup_off:X}: already 4702"

    # Case 2: EQ_ID_VAL == 0x0000 / 0x00FF (QD3-V2.0, DU99D4, G581)
    if b6[:2] == b"\x12\x06":
        val = struct.unpack_from("<H", b6, 4)[0]
        if val == 0x0000:
            pe_buf[abs_expr + 4] = 0xFF
            return (
                "patched",
                recompute_pe_checksum_if_needed(orig_pe, pe_buf),
                f"Platform@0x{sup_off:X}: {b6.hex()}->{bytes(pe_buf[abs_expr:abs_expr+6]).hex()}",
            )
        if val == 0x00FF:
            return "already", orig_pe, f"Platform@0x{sup_off:X}: already {b6.hex()}"
        raise RuntimeError(f"{label}/Platform: Unexpected EQ_ID_VAL value 0x{val:04X} at 0x{sup_off:X}: {b6.hex()}")

    # Case 3: EFI_IFR_UINT64(1) / UINT64(0) (EVGA)
    if b10 == b"\x45\x0a\x01" + b"\x00" * 7:
        pe_buf[abs_expr + 2] = 0x00
        return (
            "patched",
            recompute_pe_checksum_if_needed(orig_pe, pe_buf),
            f"Platform@0x{sup_off:X}: UINT64(1)->UINT64(0)",
        )
    if b10 == b"\x45\x0a" + b"\x00" * 8:
        return "already", orig_pe, f"Platform@0x{sup_off:X}: already UINT64(0)"

    raise RuntimeError(
        f"{label}/Platform: Unexpected SuppressIf expression at form_pkg+0x{expr_off:X}: {b10.hex()}"
    )


def patch_evga_setup_pe(orig_pe: bytes, label: str) -> tuple[str, bytes, str]:
    """
    Patch EVGA Setup (899407D7) Form 0x2712 Ref(0x2855) (Performance Tuning)
    SuppressIf 12 06 10 00 01 00 -> 12 06 10 00 ff 00.
    """
    pkgs = find_all_form_pkgs(orig_pe)
    if len(pkgs) != 1:
        raise RuntimeError(f"{label}/Setup: Expected 1 form_pkg, found {len(pkgs)}")
    fp_off, form_pkg = pkgs[0]
    sup_off, expr_off = find_ref_suppress_if(form_pkg, 0x2712, 0x2855, f"{label}/Setup")

    pe_buf = bytearray(orig_pe)
    abs_expr = fp_off + expr_off
    b6 = bytes(pe_buf[abs_expr : abs_expr + 6])
    if b6 == b"\x12\x06\x10\x00\x01\x00":
        pe_buf[abs_expr + 4] = 0xFF
        return (
            "patched",
            recompute_pe_checksum_if_needed(orig_pe, pe_buf),
            f"Setup@0x{sup_off:X}: 120610000100->12061000ff00",
        )
    if b6 == b"\x12\x06\x10\x00\xff\x00":
        return "already", orig_pe, f"Setup@0x{sup_off:X}: already 12061000ff00"
    raise RuntimeError(
        f"{label}/Setup: Unexpected SuppressIf expr for Ref(0x2855) at 0x{sup_off:X}: {b6.hex()}"
    )


def patch_evga_amitse_pe(orig_pe: bytes, label: str) -> tuple[str, bytes, str]:
    """
    Zero the 32B Platform Form 0x0001 entry in EVGA AMITSE gPagesToRemove table.
    """
    unpatched_cnt = orig_pe.count(EVGA_GPT_UNPATCHED_SIG)
    patched_cnt = orig_pe.count(EVGA_GPT_PATCHED_SIG)
    if unpatched_cnt == 1 and patched_cnt == 0:
        sig_off = orig_pe.find(EVGA_GPT_UNPATCHED_SIG)
        entry_off = sig_off + len(EVGA_GPT_PREV)
        pe_buf = bytearray(orig_pe)
        pe_buf[entry_off : entry_off + 32] = b"\x00" * 32
        return (
            "patched",
            recompute_pe_checksum_if_needed(orig_pe, pe_buf),
            f"AMITSE@0x{entry_off:X}: zeroed gPagesToRemove Platform Form 0x0001 (32B)",
        )
    if patched_cnt == 1 and unpatched_cnt == 0:
        sig_off = orig_pe.find(EVGA_GPT_PATCHED_SIG)
        entry_off = sig_off + len(EVGA_GPT_PREV)
        return "already", orig_pe, f"AMITSE@0x{entry_off:X}: already zeroed"
    raise RuntimeError(
        f"{label}/AMITSE: Unexpected gPagesToRemove signature counts "
        f"(unpatched={unpatched_cnt}, patched={patched_cnt})"
    )


def apply_zero_move_fv_updates(
    buf: bytes, fv_idx: int, updates: list[tuple[dict, bytes]], label: str
) -> bytes:
    """
    Apply rebuilt FFS updates into FV[fv_idx] with zero movement of untouched FFS files
    and without leaving bare >=8B 0xFF gaps between adjacent FFS files.

    For each (orig_file_entry, new_ffs):
      - If aligned 8B slot size is unchanged AND alignment holds: overwrite in-place.
      - Otherwise: replace old slot with an equal-size valid PAD (0xF0) FFS and append
        new_ffs into the FV trailing 0xFF slack (inserting an alignment PAD if needed).
    """
    fvs = xb.find_top_fvs(buf)
    fv = fvs[fv_idx]
    fv_off = fv["off"]
    fv_end = fv_off + fv["len"]

    # Determine current end of active FFS chain in this FV
    last_file = fv["files"][-1]
    tail_off = (last_file["off"] + last_file["size"] + 7) & ~7
    # Ensure everything from tail_off to fv_end is 0xFF
    if any(b != 0xFF for b in buf[tail_off:fv_end]):
        raise RuntimeError(f"{label}: FV[{fv_idx}] trailing space @0x{tail_off:X}..0x{fv_end:X} is not all 0xFF")

    out = bytearray(buf)
    for orig_f, new_ffs in updates:
        old_off = orig_f["off"]
        old_size = orig_f["size"]
        old_end8 = (old_off + old_size + 7) & ~7
        new_end8 = (old_off + len(new_ffs) + 7) & ~7
        req_align = chd._ALIGN_TABLE[(new_ffs[0x13] >> 3) & 7]
        guid_le = uuid.UUID(orig_f["guid"]).bytes_le
        if bytes(out[old_off : old_off + 16]) != guid_le:
            raise AssertionError(f"{label}: GUID mismatch at 0x{old_off:X} for {orig_f['guid']}")

        if new_end8 == old_end8 and (old_off + 24) % req_align == 0:
            out[old_off : old_off + len(new_ffs)] = new_ffs
            if old_end8 > old_off + len(new_ffs):
                out[old_off + len(new_ffs) : old_end8] = b"\xff" * (old_end8 - (old_off + len(new_ffs)))
        else:
            pad_old_len = old_end8 - old_off
            if pad_old_len < 24:
                raise RuntimeError(f"{label}: Cannot replace slot of len {pad_old_len} with PAD FFS")
            out[old_off : old_off + pad_old_len] = chd.make_pad_ffs(pad_old_len)

            # Align tail_off for new_ffs
            if (tail_off + 24) % req_align != 0:
                rem = (-(tail_off + 24)) % req_align
                pad_len = rem if rem >= 24 else rem + ((24 - rem + req_align - 1) // req_align) * req_align
                if tail_off + pad_len > fv_end:
                    raise RuntimeError(f"{label}: Insufficient slack for alignment PAD in FV[{fv_idx}]")
                out[tail_off : tail_off + pad_len] = chd.make_pad_ffs(pad_len)
                tail_off += pad_len

            new_tail_end = (tail_off + len(new_ffs) + 7) & ~7
            if new_tail_end > fv_end:
                raise RuntimeError(
                    f"{label}: Insufficient trailing slack in FV[{fv_idx}] "
                    f"(need 0x{len(new_ffs):X}, avail 0x{fv_end - tail_off:X})"
                )
            if any(b != 0xFF for b in out[tail_off:new_tail_end]):
                raise AssertionError(f"{label}: Target slack @0x{tail_off:X} is not erased")
            out[tail_off : tail_off + len(new_ffs)] = new_ffs
            tail_off = new_tail_end

    return bytes(out)


def assert_fit_intact(orig_img: bytes, new_img: bytes, label: str) -> None:
    """Assert ROM[-0x40] FIT pointer and _FIT_ table bytes are preserved identically."""
    fit_ptr = struct.unpack_from("<Q", orig_img, len(orig_img) - 0x40)[0]
    fit_off = fit_ptr - (0x100000000 - len(orig_img))
    if not (0 <= fit_off <= len(orig_img) - 16):
        raise AssertionError(f"{label}: FIT pointer 0x{fit_ptr:X} out of bounds (off=0x{fit_off:X})")
    if new_img[fit_off : fit_off + 8] != b"_FIT_   ":
        raise AssertionError(f"{label}: _FIT_ signature missing/moved at 0x{fit_off:X}")
    chk_end = min(len(orig_img), fit_off + 0x100)
    if new_img[fit_off:chk_end] != orig_img[fit_off:chk_end]:
        raise AssertionError(f"{label}: FIT table bytes changed at 0x{fit_off:X}")


def assert_inner_section_types_match(orig_info: dict, post_info: dict, label: str) -> None:
    """Ensure repack preserved all outer and inner section types."""
    orig_top = [s["type"] for s in orig_info["top_secs"]]
    post_top = [s["type"] for s in post_info["top_secs"]]
    if orig_top != post_top:
        raise AssertionError(f"{label}: Top section types changed {orig_top} -> {post_top}")
    if orig_info["compressed"]:
        orig_in = [s["type"] for s in orig_info["inner_secs"]]
        post_in = [s["type"] for s in post_info["inner_secs"]]
        if orig_in != post_in:
            raise AssertionError(f"{label}: Inner section types changed {orig_in} -> {post_in}")


def process_bios_slice(
    board_name: str, buf: bytes, bak_raw: bytes | None, dry_run: bool, label: str
) -> dict:
    is_evga = board_name == "EVGA-X99-FTW-K"
    details: list[str] = []
    fv_updates: dict[int, list[tuple[dict, bytes]]] = {}
    post_checks: list[tuple[str, dict, bytes | None]] = []

    # 1. Platform (all 5 boards)
    plat_loc = find_ffs_by_guid_prefix(buf, GUID_PLATFORM)
    if plat_loc is None:
        raise RuntimeError(f"{label}: Platform FFS ({GUID_PLATFORM}) not found")
    plat_orig_pe = plat_loc["info"]["pe"]
    plat_orig_depex = get_outer_dxe_depex(plat_loc["file"]["raw"])
    plat_status, plat_new_pe, plat_detail = patch_platform_oc_pe(plat_orig_pe, label)
    details.append(plat_detail)
    if plat_status == "patched":
        new_plat_ffs = xb.repack_ffs_pe(plat_loc["file"]["raw"], plat_loc["info"], plat_new_pe)
        fv_updates.setdefault(plat_loc["fv_idx"], []).append((plat_loc["file"], new_plat_ffs))
        post_checks.append((GUID_PLATFORM, plat_loc["info"], plat_orig_depex))

    # 2. EVGA extra layers: AMITSE + Setup
    if is_evga:
        tse_loc = find_ffs_by_guid_prefix(buf, GUID_AMITSE)
        if tse_loc is None:
            raise RuntimeError(f"{label}: AMITSE FFS ({GUID_AMITSE}) not found")
        tse_orig_pe = tse_loc["info"]["pe"]
        tse_orig_depex = get_outer_dxe_depex(tse_loc["file"]["raw"])
        tse_status, tse_new_pe, tse_detail = patch_evga_amitse_pe(tse_orig_pe, label)
        details.append(tse_detail)
        if tse_status == "patched":
            new_tse_ffs = xb.repack_ffs_pe(tse_loc["file"]["raw"], tse_loc["info"], tse_new_pe)
            fv_updates.setdefault(tse_loc["fv_idx"], []).append((tse_loc["file"], new_tse_ffs))
            post_checks.append((GUID_AMITSE, tse_loc["info"], tse_orig_depex))

        set_loc = find_ffs_by_guid_prefix(buf, GUID_SETUP)
        if set_loc is None:
            raise RuntimeError(f"{label}: Setup FFS ({GUID_SETUP}) not found")
        set_orig_pe = set_loc["info"]["pe"]
        set_orig_depex = get_outer_dxe_depex(set_loc["file"]["raw"])
        set_status, set_new_pe, set_detail = patch_evga_setup_pe(set_orig_pe, label)
        details.append(set_detail)
        if set_status == "patched":
            new_set_ffs = xb.repack_ffs_pe(set_loc["file"]["raw"], set_loc["info"], set_new_pe)
            fv_updates.setdefault(set_loc["fv_idx"], []).append((set_loc["file"], new_set_ffs))
            post_checks.append((GUID_SETUP, set_loc["info"], set_orig_depex))

    if not fv_updates:
        return {"status": "already", "changed": False, "new_buf": buf, "details": details}

    if dry_run:
        return {"status": "would_unlock", "changed": True, "new_buf": buf, "details": details}

    new_buf = buf
    for fv_idx, updates in sorted(fv_updates.items()):
        new_buf = apply_zero_move_fv_updates(new_buf, fv_idx, updates, label)

    # Strict post-patch verification before writing to disk
    assert len(new_buf) == len(buf), f"{label}: BIOS slice length changed"
    for f_off, f_len, f_hdr_len, _ in ac.parse_fvs(new_buf):
        if not ac.fv_header_checksum_ok(new_buf, f_off, f_hdr_len):
            raise AssertionError(f"{label}: FV header checksum invalid at 0x{f_off:X}")

    for guid, orig_info, orig_depex in post_checks:
        post_loc = find_ffs_by_guid_prefix(new_buf, guid)
        if post_loc is None:
            raise AssertionError(f"{label}: Post-patch FFS {guid} missing")
        assert_inner_section_types_match(orig_info, post_loc["info"], f"{label}/{guid}")
        post_depex = get_outer_dxe_depex(post_loc["file"]["raw"])
        if post_depex != orig_depex:
            raise AssertionError(f"{label}: Outer 0x13 DXE_DEPEX mutated on {guid}")
        post_pe = post_loc["info"]["pe"]
        ok, got_ck, exp_ck = ac.pe_checksum_valid(post_pe)
        if not ok:
            raise AssertionError(f"{label}/{guid}: PE CheckSum invalid (0x{got_ck:08X} != 0x{exp_ck:08X})")
        if guid == GUID_PLATFORM:
            st, _, _ = patch_platform_oc_pe(post_pe, f"{label}/verify")
            if st != "already":
                raise AssertionError(f"{label}: Post-patch Platform check returned {st}")
        elif guid == GUID_AMITSE:
            st, _, _ = patch_evga_amitse_pe(post_pe, f"{label}/verify")
            if st != "already":
                raise AssertionError(f"{label}: Post-patch AMITSE check returned {st}")
        elif guid == GUID_SETUP:
            st, _, _ = patch_evga_setup_pe(post_pe, f"{label}/verify")
            if st != "already":
                raise AssertionError(f"{label}: Post-patch Setup check returned {st}")

    if len(new_buf) == 0x800000:
        fit_ok, fit_msg = ac.check_fit_and_ucode(new_buf)
        if not fit_ok:
            raise AssertionError(f"{label}: FIT/ucode check failed: {fit_msg}")
        post_mods, mod_errs = ac.extract_modules(new_buf)
        if mod_errs:
            raise AssertionError(f"{label}: extract_modules errors: {mod_errs}")
        if bak_raw is not None:
            bak8 = bak_raw[0x800000:] if len(bak_raw) == 0x1000000 else bak_raw
            if len(bak8) == 0x800000:
                baks, _ = ac.extract_modules(bak8)
                spf_errs = ac.check_spf_integrity(bak8, new_buf, baks, post_mods)
                if spf_errs:
                    raise AssertionError(f"{label}: check_spf_integrity failed: {spf_errs}")

    return {"status": "unlocked", "changed": True, "new_buf": new_buf, "details": details}


def find_bak_file(bdir: pathlib.Path) -> pathlib.Path | None:
    bak_dir = bdir / "原厂底包" if (bdir / "原厂底包").is_dir() else bdir / "bak"
    if not bak_dir.is_dir():
        return None
    for ext in ("*.bin", "*.rom", "*.ROM", "*.BIN"):
        cands = sorted(bak_dir.glob(ext))
        if cands:
            return cands[0]
    return None


def process_board(bdir: pathlib.Path, dry_run: bool) -> dict:
    bj = json.loads((bdir / "board.json").read_text(encoding="utf-8"))
    variants = bj.get("variants", [])
    bak_path = find_bak_file(bdir)
    bak_raw = bak_path.read_bytes() if bak_path else None

    handled_8m: set[str] = set()
    rep = {"board": bdir.name, "unlocked": [], "already": [], "errors": [], "files_written": 0}

    for v in variants:
        vname = v["name"]
        if not vname.endswith(".ROM"):
            continue
        rom_path = bdir / vname
        if not rom_path.exists():
            continue
        rom_raw = rom_path.read_bytes()
        boff = v.get("biosOffset")
        bsize = v.get("biosSize")
        if boff is None or bsize is None:
            boff = len(rom_raw) - 0x800000
            bsize = 0x800000
        bios_slice = rom_raw[boff : boff + bsize]
        bname = v.get("biosName")
        bin_path = (bdir / bname) if bname else None
        if bin_path and bin_path.exists():
            if bin_path.read_bytes() != bios_slice:
                rep["errors"].append(f"{vname}[{hex(boff)}:+{hex(bsize)}] != {bname}")
                continue
            handled_8m.add(bname)

        label = f"{bdir.name}/{vname}"
        try:
            res = process_bios_slice(bdir.name, bios_slice, bak_raw, dry_run=dry_run, label=label)
        except Exception as exc:
            rep["errors"].append(f"{vname}: {exc}")
            continue

        tag = vname + (f"+{bname}" if (bin_path and bin_path.exists()) else "")
        if res["changed"]:
            rep["unlocked"].append((tag, res["details"]))
            if not dry_run:
                new_slice = res["new_buf"]
                new_rom = rom_raw[:boff] + new_slice + rom_raw[boff + bsize :]
                assert new_rom[:boff] == rom_raw[:boff], f"{label}: IFD/ME prefix changed!"
                assert new_rom[boff + bsize :] == rom_raw[boff + bsize :], f"{label}: ROM suffix changed!"
                assert_fit_intact(rom_raw, new_rom, label)
                rom_path.write_bytes(new_rom)
                rep["files_written"] += 1
                if bin_path and bin_path.exists():
                    bin_path.write_bytes(new_slice)
                    rep["files_written"] += 1
        else:
            rep["already"].append((tag, res["details"]))

    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description="Unlock hidden OC menus on 5 X99 boards")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    ap.add_argument("--board", default=None, help="Optional single board directory name")
    args = ap.parse_args()

    boards = [args.board] if args.board else TARGET_BOARDS
    total_written = 0
    total_errors = 0

    for bname in boards:
        bdir = ROOT / bname
        if not (bdir / "board.json").exists():
            print(f"[ERR] Board not found: {bname}", file=sys.stderr)
            return 1
        rep = process_board(bdir, dry_run=args.dry_run)
        total_written += rep["files_written"]
        total_errors += len(rep["errors"])
        if rep["unlocked"]:
            status = "WOULD_UNLOCK" if args.dry_run else "UNLOCKED"
            for tag, det in rep["unlocked"]:
                print(f"[{status}] {bname} / {tag}: {'; '.join(det)}")
        if rep["already"]:
            for tag, det in rep["already"]:
                print(f"[ALREADY] {bname} / {tag}: {'; '.join(det)}")
        for err in rep["errors"]:
            print(f"[ERROR] {bname} / {err}", file=sys.stderr)

    print(
        f"\nDone (dry_run={args.dry_run}): files_written={total_written}, errors={total_errors}"
    )
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
