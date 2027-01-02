#!/usr/bin/env python3
"""
Unlock the PP0 Current Limit (Form 0x03A3, MSR 0x601) menu in Platform (ABBCE13D)
across SnowMod-X99BIOS firmware images (both sweet-spot and *_DEF, .ROM + *_8M.bin,
including 14 MB programmer-only layouts on ASRock and Gigabyte).

How it works:
  In Platform (ABBCE13D-E25A-4D9F-A1F9-2F7710786892) IFR, Form 0x03A0
  ("CPU - 高级电源管理调优" / "CPU - Advanced PM Tuning") wraps 6 EFI_IFR_REF
  entries—including Form 0x03A3 ("配置 PP0_CURT_CFG_CTRL_MSR")—inside a
  SuppressIf (0x0A 0x82) + EFI_IFR_TRUE (0x46 0x02) block.
  Flipping that single byte in-place from 0x46 -> 0x47 (EFI_IFR_FALSE) unlocks
  the menu with zero byte shift, leaving IFR length, PE .rsrc size,
  DataDirectory[2].Size, HII strings, SimpleFont, and $SPF pointers untouched.

Safety:
  - Preserves outer 0x13 DXE_DEPEX, exact 64-bit LZMA length, PROCESSING_REQUIRED
    bit, nested FV layout, FvExtHeader, FFS_ATTRIB_ALIGNMENT, PAD (0xF0) GUID/State.
  - Refuses to touch any FV whose header contains MPDT.
  - Leaves IFD/ME prefix bytes untouched byte-for-byte on every .ROM.
  - Does not touch GrayOutIf (0x19) on Form 0x03A0 or Form 0x000C.

Usage:
    python tools/unlock_pp0_current_limit.py --dry-run
    python tools/unlock_pp0_current_limit.py --apply
    python tools/unlock_pp0_current_limit.py --dry-run --board Kingbox-X99-Ultra-D4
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

GUID_PLATFORM = chd.GUID_PLATFORM.upper()
G_PLAT_LE = uuid.UUID(GUID_PLATFORM).bytes_le


def find_platform_location(buf: bytes) -> dict | None:
    """Locate Platform (ABBCE13D) FFS inside a top-level or nested compressed FV."""
    fvs = xb.find_top_fvs(buf)
    for fv_i, fv in enumerate(fvs):
        for f in fv["files"]:
            if f["guid"].upper() == GUID_PLATFORM:
                info = xb.unpack_ffs_pe_info(f["raw"])
                if info is not None:
                    return {"fv_idx": fv_i, "nested": False, "file": f, "info": info}
            ninfo = xb.find_nested_fv_in_ffs(f["raw"])
            if ninfo is not None:
                nfvs = xb.find_top_fvs(ninfo["fv_bytes"])
                for nfv_i, nfv in enumerate(nfvs):
                    for nf in nfv["files"]:
                        if nf["guid"].upper() == GUID_PLATFORM:
                            info = xb.unpack_ffs_pe_info(nf["raw"])
                            if info is not None:
                                return {
                                    "fv_idx": fv_i,
                                    "nested": True,
                                    "outer_file": f,
                                    "ninfo": ninfo,
                                    "nfv_idx": nfv_i,
                                    "nfv": nfv,
                                    "file": nf,
                                    "info": info,
                                }
    return None


def get_outer_dxe_depex(ffs_raw: bytes) -> bytes | None:
    """Return outer 0x13 (DXE_DEPEX) section payload bytes from an FFS file."""
    for st, sd in ac.parse_sections(ffs_raw[24:]):
        if isinstance(st, int) and st == 0x13:
            return sd
    return None


def inspect_form_3a3_suppress(form_pkg: bytes) -> tuple[int, bytes]:
    """
    Walk Platform IFR form_pkg and locate the innermost EFI_IFR_SUPPRESS_IF (0x0A)
    enclosing Ref(0x03A3) inside Form 0x03A0.
    Returns (expr_off, expr_2bytes).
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
            raise RuntimeError(f"Corrupt IFR opcode at 0x{pos:X} (op=0x{op:02X}, ln={ln})")
        if op == 0x01 and ln >= 6:
            cur_form = struct.unpack_from("<H", form_pkg, pos + 2)[0]
        elif op == 0x0F and ln >= 15 and cur_form == 0x03A0:
            tfid = struct.unpack_from("<H", form_pkg, pos + 13)[0]
            if tfid == 0x03A3:
                sup_off = None
                for sop, soff in reversed(scope):
                    if sop == 0x0A:
                        sup_off = soff
                        break
                if sup_off is None:
                    raise RuntimeError(
                        f"Ref(0x03A3) at 0x{pos:X} inside Form 0x03A0 has no enclosing SuppressIf (0x0A)"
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
        raise RuntimeError(f"Expected exactly 1 Ref(0x03A3) in Form 0x03A0, found {len(matches)}: {matches}")

    _ref_off, sup_off = matches[0]
    if form_pkg[sup_off : sup_off + 2] != b"\x0a\x82":
        raise RuntimeError(
            f"Unexpected SuppressIf header at 0x{sup_off:X}: {form_pkg[sup_off:sup_off+4].hex()}"
        )
    expr_off = sup_off + 2
    expr = form_pkg[expr_off : expr_off + 2]
    return expr_off, expr


def unlock_bios_slice(
    buf: bytes,
    bak_raw: bytes | None,
    dry_run: bool,
    label: str,
) -> dict:
    loc = find_platform_location(buf)
    if loc is None:
        raise RuntimeError(f"{label}: Platform FFS ({GUID_PLATFORM}) not found")

    orig_pe = loc["info"]["pe"]
    orig_depex = get_outer_dxe_depex(loc["file"]["raw"])
    e_lfanew = xb.u32(orig_pe, 0x3C)
    orig_ck = xb.u32(orig_pe, e_lfanew + 24 + 64)

    form_pkg = ac._extract_plat_form_pkg(orig_pe)
    if form_pkg is None:
        raise RuntimeError(f"{label}: Platform IFR form_pkg not found")
    if orig_pe.count(form_pkg) != 1:
        raise RuntimeError(f"{label}: Platform IFR form_pkg occurrence count != 1")
    fp_off = orig_pe.find(form_pkg)

    expr_off, expr = inspect_form_3a3_suppress(form_pkg)
    if expr == b"\x47\x02":
        return {"status": "already", "changed": False, "new_buf": buf}
    if expr != b"\x46\x02":
        raise RuntimeError(
            f"{label}: Unexpected SuppressIf condition at form_pkg+0x{expr_off:X}: {expr.hex()} "
            f"(context={form_pkg[expr_off-2:expr_off+6].hex()})"
        )

    if dry_run:
        return {"status": "would_unlock", "changed": True, "new_buf": buf, "expr_off": expr_off}

    # Flip 1 byte in-place: EFI_IFR_TRUE (0x46) -> EFI_IFR_FALSE (0x47)
    pe_buf = bytearray(orig_pe)
    pe_buf[fp_off + expr_off] = 0x47
    if orig_ck:
        struct.pack_into("<I", pe_buf, e_lfanew + 24 + 64, xb.pe_checksum(pe_buf))
    new_pe = bytes(pe_buf)
    assert len(new_pe) == len(orig_pe), f"{label}: PE size changed unexpectedly"

    new_ffs = xb.repack_ffs_pe(loc["file"]["raw"], loc["info"], new_pe)
    fvs = xb.find_top_fvs(buf)
    out = bytearray(buf)

    if loc["nested"]:
        new_nfv = chd.repack_fv_bytes_aligned(loc["nfv"], {loc["file"]["guid"]: new_ffs})
        new_outer_ffs = xb.repack_nested_fv_ffs(loc["outer_file"]["raw"], loc["ninfo"], new_nfv)
        fv = fvs[loc["fv_idx"]]
        new_fv = chd.repack_fv_bytes_aligned(fv, {loc["outer_file"]["guid"]: new_outer_ffs})
        out[fv["off"] : fv["off"] + fv["len"]] = new_fv
    else:
        fv = fvs[loc["fv_idx"]]
        plat_abs = loc["file"]["off"]
        assert buf[plat_abs : plat_abs + 16] == G_PLAT_LE, f"{label}: unexpected Platform offset 0x{plat_abs:X}"
        old_end8 = (plat_abs + loc["file"]["size"] + 7) & ~7
        fv_end = fv["off"] + fv["len"]
        req_align = chd._ALIGN_TABLE[(new_ffs[0x13] >> 3) & 7]
        slack_end = old_end8
        while slack_end < fv_end and buf[slack_end] == 0xFF:
            slack_end += 1
        if (plat_abs + 24) % req_align == 0 and plat_abs + len(new_ffs) <= slack_end:
            # In-place update using trailing 0xFF slack: zero movement of any other FFS or raw FIT
            fill_end = max(old_end8, plat_abs + len(new_ffs))
            out[plat_abs : plat_abs + len(new_ffs)] = new_ffs
            if fill_end > plat_abs + len(new_ffs):
                out[plat_abs + len(new_ffs) : fill_end] = b"\xff" * (fill_end - (plat_abs + len(new_ffs)))
        else:
            if any(f["type"] == 0x00 for f in fv["files"]):
                # Place an equal-size PAD (0xF0) over old Platform and append new_ffs into trailing 0xFF slack
                real_files = [f for f in fv["files"] if f["type"] != 0x00]
                last_real = real_files[-1]
                append_off = (last_real["off"] + last_real["size"] + 7) & ~7
                tail_end = append_off
                while tail_end < fv_end and buf[tail_end] == 0xFF:
                    tail_end += 1
                if (append_off + 24) % req_align != 0:
                    rem = (-(append_off + 24)) % req_align
                    pad_len = rem if rem >= 24 else rem + ((24 - rem + req_align - 1) // req_align) * req_align
                    out[append_off : append_off + pad_len] = chd.make_pad_ffs(pad_len)
                    append_off += pad_len
                if append_off + len(new_ffs) > tail_end:
                    raise RuntimeError(
                        f"{label}: insufficient trailing slack in FV at 0x{fv['off']:X} "
                        f"(need 0x{len(new_ffs):X}, avail 0x{tail_end - append_off:X})"
                    )
                pad_old_len = old_end8 - plat_abs
                out[plat_abs : plat_abs + pad_old_len] = chd.make_pad_ffs(pad_old_len)
                out[append_off : append_off + len(new_ffs)] = new_ffs
            else:
                new_fv = chd.repack_fv_bytes_aligned(fv, {loc["file"]["guid"]: new_ffs})
                out[fv["off"] : fv["off"] + fv["len"]] = new_fv

    new_buf = bytes(out)

    # Strict in-memory post-patch assertions BEFORE writing to disk
    assert len(new_buf) == len(buf), f"{label}: BIOS slice length changed"
    post_loc = find_platform_location(new_buf)
    if post_loc is None:
        raise AssertionError(f"{label}: Post-patch Platform FFS missing")
    post_pe = post_loc["info"]["pe"]
    post_fp = ac._extract_plat_form_pkg(post_pe)
    if post_fp is None:
        raise AssertionError(f"{label}: Post-patch Platform form_pkg missing")
    _, post_expr = inspect_form_3a3_suppress(post_fp)
    if post_expr != b"\x47\x02":
        raise AssertionError(f"{label}: Post-patch SuppressIf expr is {post_expr.hex()}, expected 4702")

    post_depex = get_outer_dxe_depex(post_loc["file"]["raw"])
    if post_depex != orig_depex:
        raise AssertionError(f"{label}: Outer 0x13 DXE_DEPEX mutated on Platform!")

    if orig_ck:
        ck_ok, got_ck, exp_ck = ac.pe_checksum_valid(post_pe)
        if not ck_ok:
            raise AssertionError(
                f"{label}: Post-patch Platform PE CheckSum invalid (0x{got_ck:08X} != 0x{exp_ck:08X})"
            )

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

    return {"status": "unlocked", "changed": True, "new_buf": new_buf, "expr_off": expr_off}


def find_bak_file(bdir: pathlib.Path) -> pathlib.Path | None:
    bak_dir = bdir / "原厂底包" if (bdir / "原厂底包").is_dir() else bdir / "bak"
    if not bak_dir.is_dir():
        return None
    for ext in ("*.bin", "*.rom", "*.ROM", "*.BIN"):
        cands = sorted(bak_dir.glob(ext))
        if cands:
            return cands[0]
    return None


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
            bin_raw = bin_path.read_bytes()
            if bin_raw != bios_slice:
                rep["errors"].append(f"{vname}[{hex(boff)}:+{hex(bsize)}] != {bname}")
                continue
            handled_8m.add(bname)

        label = f"{bdir.name}/{vname}"
        try:
            res = unlock_bios_slice(bios_slice, bak_raw, dry_run=dry_run, label=label)
        except Exception as exc:
            rep["errors"].append(f"{vname}: {exc}")
            continue

        if res["changed"]:
            rep["unlocked"].append(vname + (f"+{bname}" if (bin_path and bin_path.exists()) else ""))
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
            rep["already"].append(vname + (f"+{bname}" if (bin_path and bin_path.exists()) else ""))

    for v in variants:
        vname = v["name"]
        if vname.endswith("_8M.bin") and vname not in handled_8m:
            p = bdir / vname
            if not p.exists():
                continue
            raw = p.read_bytes()
            label = f"{bdir.name}/{vname}"
            try:
                res = unlock_bios_slice(raw, bak_raw, dry_run=dry_run, label=label)
            except Exception as exc:
                rep["errors"].append(f"{vname}: {exc}")
                continue
            if res["changed"]:
                rep["unlocked"].append(vname)
                if not dry_run:
                    assert_fit_intact(raw, res["new_buf"], label)
                    p.write_bytes(res["new_buf"])
                    rep["files_written"] += 1
            else:
                rep["already"].append(vname)

    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description="Unlock PP0 Current Limit (Form 0x03A3, MSR 0x601) across repo boards")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    ap.add_argument("--board", default=None, help="Optional single board directory name")
    args = ap.parse_args()

    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and (d / "board.json").exists()],
        key=lambda p: p.name,
    )
    if args.board:
        bdirs = [d for d in bdirs if d.name == args.board]
        if not bdirs:
            print(f"Board not found: {args.board}", file=sys.stderr)
            return 1

    boards_touched = 0
    boards_already = 0
    images_updated = 0
    images_already = 0
    files_written = 0
    total_errors = 0

    for bdir in bdirs:
        rep = process_board(bdir, dry_run=args.dry_run)
        if rep["errors"]:
            total_errors += len(rep["errors"])
            print(f"[ERR  ] {rep['board']}: {rep['errors']}")
            continue
        images_updated += len(rep["unlocked"])
        images_already += len(rep["already"])
        files_written += rep["files_written"]
        if rep["unlocked"]:
            boards_touched += 1
            tag = "DRY  " if args.dry_run else "DONE "
            print(f"[{tag}] {rep['board']}: {', '.join(rep['unlocked'])}")
        else:
            boards_already += 1
            print(f"[CLEAN] {rep['board']}: already unlocked ({', '.join(rep['already'])})")

    print(
        f"\nSummary ({'dry-run' if args.dry_run else 'apply'}): "
        f"boards_touched={boards_touched}/{len(bdirs)}, "
        f"boards_already={boards_already}, "
        f"images_updated={images_updated}, "
        f"images_already={images_already}, "
        f"files_written={files_written}, "
        f"errors={total_errors}"
    )
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
