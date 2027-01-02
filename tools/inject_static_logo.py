#!/usr/bin/env python3
"""
Replace stock 7BB28B99 static splash Logo.bmp with the SnowMod 492x400 8-bit
grayscale BMP (rendered from common/src/snowmod_logo_492x400.h) in boards that
do not use SnowModGopLogoDxe (5A90D302).

Supports both:
  1. Top-level FV 7BB28B99 FFS (via replace_or_relocate_ffs)
  2. Nested FV inside RAW FFS (e.g. AMI ROM Hole 05CA020B-0FC1-11DC-9011-00173153EBA8)

Usage:
    python tools/inject_static_logo.py --all-stock
    python tools/inject_static_logo.py --board Huananzhi-X99-T8-V2.0
"""

from __future__ import annotations

import argparse
import hashlib
import pathlib
import re
import struct
import sys
import uuid

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
COMMON_SRC = ROOT / "common" / "src"

sys.path.insert(0, str(TOOLS_DIR))
import audit_convergence as ac
import converge_roms as cr

GUID_LOGO_BMP = uuid.UUID("7BB28B99-61BB-11D5-9A5D-0090273FC14D").bytes_le
GUID_GOPLOGO_LE = uuid.UUID(ac.GUID_GOPLOGO).bytes_le


def render_snowmod_bmp_492x400() -> bytes:
    w, h = 492, 400
    hdr_txt = (COMMON_SRC / "snowmod_logo_492x400.h").read_text(encoding="utf-8")
    vals = bytes(int(x, 0) for x in re.findall(r"0x[0-9A-Fa-f]{2}", hdr_txt))
    if len(vals) != w * h:
        raise ValueError(f"Expected {w*h} pixels in snowmod_logo_492x400.h, got {len(vals)}")

    pixel_bytes = w * h
    total_sz = 54 + 1024 + pixel_bytes
    bmp = bytearray(total_sz)
    bmp[0:2] = b"BM"
    struct.pack_into("<I", bmp, 2, total_sz)
    struct.pack_into("<I", bmp, 10, 1078)
    struct.pack_into("<IIIHHIIIIII", bmp, 14, 40, w, h, 1, 8, 0, pixel_bytes, 2835, 2835, 256, 0)
    for i in range(256):
        bmp[54 + i * 4 : 54 + i * 4 + 4] = bytes([i, i, i, 0])
    # Bottom-up BMP rows
    for y in range(h):
        src_off = (h - 1 - y) * w
        bmp[1078 + y * w : 1078 + (y + 1) * w] = vals[src_off : src_off + w]
    return bytes(bmp)


def parse_logo_sections(fb: bytes) -> tuple[str | None, bytes]:
    ui_name: str | None = None
    img_bytes = b""

    def walk(sec: bytes) -> None:
        nonlocal ui_name, img_bytes
        p = 0
        while p + 4 <= len(sec):
            sz = struct.unpack_from("<I", sec, p)[0] & 0xFFFFFF
            st = sec[p + 3]
            if sz == 0xFFFFFF:
                if p + 8 > len(sec):
                    break
                sz = struct.unpack_from("<I", sec, p + 4)[0]
                hdr_sz = 8
            else:
                hdr_sz = 4
            if sz < hdr_sz or p + sz > len(sec):
                break
            pl = sec[p + hdr_sz : p + sz]
            if st == 0x02 and len(pl) > 20 and pl[:16] == ac.GUID_LZMA:
                hdr_off = struct.unpack_from("<H", pl, 16)[0]
                walk(ac.lzma_decompress_efi(pl[hdr_off - hdr_sz :]))
            elif st == 0x15:
                ui_name = pl.decode("utf-16le", errors="replace").rstrip("\x00")
            elif st == 0x19:
                img_bytes = pl
            p = (p + sz + 3) & ~3

    walk(fb)
    return ui_name, img_bytes


def extract_logo_info(d8: bytes) -> dict | None:
    """Locate 7BB28B99 in top-level FV or nested FV inside a RAW FFS."""
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(d8):
        fv_sub = d8[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if fg == GUID_LOGO_BMP:
                ui_name, img_bytes = parse_logo_sections(fb)
                return {
                    "kind": "TOP",
                    "fv_s": fv_s,
                    "fv_l": fv_l,
                    "fv_hl": fv_hl,
                    "fpos": fpos,
                    "ui": ui_name,
                    "img": img_bytes,
                }
            if ft == 0x01 and b"_FVH" in fb:
                for sfv_s, sfv_l, sfv_hl, _ in ac.parse_fvs(fb):
                    sfv_sub = fb[sfv_s : sfv_s + sfv_l]
                    for sfpos, sfg, _sft, sfb in ac.iter_ffs(sfv_sub, sfv_hl):
                        if sfg == GUID_LOGO_BMP:
                            ui_name, img_bytes = parse_logo_sections(sfb)
                            return {
                                "kind": "NEST",
                                "fv_s": fv_s,
                                "fv_l": fv_l,
                                "fv_hl": fv_hl,
                                "raw_fpos": fpos,
                                "raw_guid": str(uuid.UUID(bytes_le=fg)).upper(),
                                "sfv_s": sfv_s,
                                "sfv_l": sfv_l,
                                "sfv_hl": sfv_hl,
                                "sfpos": sfpos,
                                "ui": ui_name,
                                "img": img_bytes,
                            }
    return None


def build_static_logo_ffs(bmp_bytes: bytes, ui_name: str | None) -> bytes:
    inner_secs: list[tuple[int, bytes]] = [(0x19, bmp_bytes)]
    if ui_name is not None:
        inner_secs.append((0x15, (ui_name + "\x00").encode("utf-16le")))
    inner_stream = cr.build_sections(inner_secs)
    comp_pl = cr.lzma_compress_efi_with_hdr(inner_stream)
    lzma_sec_data = ac.GUID_LZMA + struct.pack("<HH", 0x18, 0x0001) + comp_pl
    body = cr.build_sections([(0x02, lzma_sec_data)])
    return cr.build_ffs(GUID_LOGO_BMP, 0x02, 0x00, body, state=0xF8)


def replace_static_logo_in_8m(orig_8m: bytes, bak8: bytes, bmp_bytes: bytes, is_def: bool) -> bytes:
    if GUID_GOPLOGO_LE in orig_8m:
        raise RuntimeError("Target ROM already has SnowModGopLogoDxe (5A90D302)")

    info = extract_logo_info(orig_8m)
    if info is None:
        raise RuntimeError("7BB28B99 Logo.bmp not found in ROM")

    new_ffs = build_static_logo_ffs(bmp_bytes, info["ui"])
    buf = bytearray(orig_8m)

    if info["kind"] == "TOP":
        cr.replace_or_relocate_ffs(buf, GUID_LOGO_BMP, new_ffs)
    else:
        fv_s = info["fv_s"]
        raw_fpos = info["raw_fpos"]
        raw_sz = struct.unpack_from("<I", buf, fv_s + raw_fpos + 20)[0] & 0xFFFFFF
        raw_hdr_end = fv_s + raw_fpos + 24
        sfv_s = info["sfv_s"]
        sfv_l = info["sfv_l"]
        sfv_hl = info["sfv_hl"]
        sfpos = info["sfpos"]

        sfv_abs = raw_hdr_end + sfv_s
        sfv_bytes = bytes(buf[sfv_abs : sfv_abs + sfv_l])
        for p, g, t, _b in ac.iter_ffs(sfv_bytes, sfv_hl):
            if p > sfpos and t != 0xF0:
                raise RuntimeError(f"Nested FV has non-PAD file after 7BB28B99 at 0x{p:X}")
        old_ssz = struct.unpack_from("<I", sfv_bytes, sfpos + 20)[0] & 0xFFFFFF
        tail_start = sfpos + old_ssz
        if any(b != 0xFF for b in sfv_bytes[tail_start:sfv_l]):
            raise RuntimeError("Nested FV tail after 7BB28B99 is not all 0xFF")
        if sfv_l - sfpos < len(new_ffs) + 64:
            raise RuntimeError(
                f"Insufficient space in nested FV ({info['raw_guid']}): {sfv_l - sfpos} < {len(new_ffs)}"
            )

        abs_logo = sfv_abs + sfpos
        buf[abs_logo : abs_logo + len(new_ffs)] = new_ffs
        buf[abs_logo + len(new_ffs) : sfv_abs + sfv_l] = b"\xFF" * (sfv_l - (sfpos + len(new_ffs)))

        fattr = buf[fv_s + raw_fpos + 19]
        if fattr & 0x40:
            data_sum = sum(buf[raw_hdr_end : fv_s + raw_fpos + raw_sz])
            buf[fv_s + raw_fpos + 17] = (-data_sum) & 0xFF

    cr.normalize_fvs_pads_and_alignment(buf)
    post_8m = bytes(buf)
    assert len(post_8m) == 0x800000

    # Full pre-write validation
    fit_ok, fit_msg = ac.check_fit_and_ucode(post_8m)
    if not fit_ok:
        raise AssertionError(f"FIT check failed: {fit_msg}")
    mods, errs = ac.extract_modules(post_8m)
    baks, _ = ac.extract_modules(bak8)
    errs.extend(ac.check_spf_integrity(bak8, post_8m, baks, mods))
    if errs:
        raise AssertionError(f"Module/SPF errors: {errs}")
    nv_chk = ac.audit_nvram(bak8, post_8m, is_def=is_def)
    if nv_chk["issues"]:
        raise AssertionError(f"NVRAM issues: {nv_chk['issues']}")

    # Round-trip BMP check
    verify_info = extract_logo_info(post_8m)
    if verify_info is None or verify_info["img"] != bmp_bytes:
        raise AssertionError("Round-trip 7BB28B99 BMP verification failed")

    return post_8m


def process_board(bdir: pathlib.Path, bmp_bytes: bytes, only_stock: bool) -> int:
    stock_dir = bdir / "原厂底包" if (bdir / "原厂底包").is_dir() else bdir / "bak"
    baks = sorted(stock_dir.glob("*.bin")) + sorted(stock_dir.glob("*.rom"))
    if not baks:
        raise FileNotFoundError(f"No stock backup in {stock_dir}")
    bak_raw = baks[0].read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) == 0x1000000 else bak_raw
    bak_logo = extract_logo_info(bak8)
    bak_img_hash = hashlib.md5(bak_logo["img"]).hexdigest() if bak_logo and bak_logo["img"] else None

    changed = 0
    for p8 in sorted(bdir.glob("*_8M.bin")):
        if p8.name.upper().startswith("BACKUP_"):
            continue
        orig_8m = p8.read_bytes()
        if GUID_GOPLOGO_LE in orig_8m:
            continue
        if only_stock:
            cur_logo = extract_logo_info(orig_8m)
            cur_hash = hashlib.md5(cur_logo["img"]).hexdigest() if cur_logo and cur_logo["img"] else None
            if bak_img_hash is None or cur_hash != bak_img_hash:
                continue

        is_def = "_DEF" in p8.name.upper()
        post_8m = replace_static_logo_in_8m(orig_8m, bak8, bmp_bytes, is_def=is_def)

        p_rom = bdir / p8.name.replace("_8M.bin", ".ROM")
        if p_rom.exists():
            orig_rom = p_rom.read_bytes()
            assert len(orig_rom) == 0x1000000, f"{p_rom.name} size != 16MB"
            assert orig_rom[0x800000:] == orig_8m, f"{p_rom.name} 8M slice mismatch before patch"
            post_rom = orig_rom[:0x800000] + post_8m
            p_rom.write_bytes(post_rom)
            print(f"[OK] {bdir.name}/{p_rom.name}: MD5={hashlib.md5(post_rom).hexdigest()} SHA256={hashlib.sha256(post_rom).hexdigest()}")
        p8.write_bytes(post_8m)
        print(f"[OK] {bdir.name}/{p8.name}: MD5={hashlib.md5(post_8m).hexdigest()} SHA256={hashlib.sha256(post_8m).hexdigest()}")
        changed += 1
    return changed


def main() -> int:
    ap = argparse.ArgumentParser(description="Replace stock 7BB28B99 Logo.bmp with SnowMod 492x400 static BMP")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--board", help="Single board directory name under repo root")
    group.add_argument("--all-stock", action="store_true", help="Process all non-GopLogo boards with stock logo")
    args = ap.parse_args()

    bmp_bytes = render_snowmod_bmp_492x400()
    print(f"Rendered SnowMod 492x400 8bpp BMP: {len(bmp_bytes)}B")

    total_imgs = 0
    total_boards = 0
    if args.board:
        bdir = ROOT / args.board
        if not bdir.is_dir():
            raise FileNotFoundError(f"Board dir not found: {bdir}")
        n = process_board(bdir, bmp_bytes, only_stock=False)
        total_imgs += n
        total_boards += 1 if n else 0
    else:
        bdirs = sorted(
            [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
            key=lambda p: p.name,
        )
        for bdir in bdirs:
            n = process_board(bdir, bmp_bytes, only_stock=True)
            if n:
                total_imgs += n
                total_boards += 1

    print(f"\nDone: updated {total_imgs} 8M/ROM pairs across {total_boards} boards.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
