#!/usr/bin/env python3
"""
SnowMod-X99BIOS localization, HII string package & SimSun 16px SimpleFont tool.

Features:
  - inspect-font : Inspect AMITSE SimpleFont (0x07) glyph counts & bitmap integrity
  - verify       : Verify 0 missing glyphs across AMITSE/Setup/Platform en-US strings,
                   0 empty wide glyph bitmaps, and AMITSE PE CheckSum validity
  - build-font   : Build an EFI_HII_SIMPLE_FONT_PACKAGE using Windows GDI SimSun 16px
                   (zero third-party font dependencies on Windows)

Usage:
    python tools/x99_bios_localize.py inspect-font <rom_or_8m>
    python tools/x99_bios_localize.py verify       <rom_or_8m> [--json]
    python tools/x99_bios_localize.py build-font   --from-rom <rom_or_8m> --out <font.bin>
"""

from __future__ import annotations

import argparse
import ctypes
import ctypes.wintypes as wt
import json
import pathlib
import struct

import audit_convergence as ac

GUID_AMITSE = "B1DA0ADF-4F77-4070-A88E-BFFE1C60529A"
GUID_SETUP = "899407D7-99FE-43D8-9A21-79EC328CAC21"
GUID_PLATFORM = "ABBCE13D-E25A-4D9F-A1F9-2F7710786892"


def _load_8m(path: pathlib.Path) -> bytes:
    raw = path.read_bytes()
    return raw[0x800000:] if len(raw) == 0x1000000 else raw


def find_simple_font_package(pe: bytes) -> dict | None:
    """Locate EFI_HII_SIMPLE_FONT_PACKAGE (type 0x07) inside AMITSE PE."""
    for i in range(0, len(pe) - 8):
        if pe[i + 3] == 0x07:
            pkg_len = struct.unpack_from("<I", pe, i)[0] & 0xFFFFFF
            nn, nw = struct.unpack_from("<HH", pe, i + 4)
            if 80 <= nn <= 200 and 100 <= nw <= 4000 and pkg_len == 8 + nn * 22 + nw * 44:
                if i + pkg_len <= len(pe):
                    p = i + 8
                    narrow = []
                    empty_narrow = 0
                    for k in range(nn):
                        uc = struct.unpack_from("<H", pe, p + k * 22)[0]
                        bmp = pe[p + k * 22 + 3 : p + k * 22 + 22]
                        if uc != 0x20 and not any(bmp):
                            empty_narrow += 1
                        narrow.append(chr(uc))
                    p += nn * 22
                    wide = []
                    empty_wide = 0
                    for k in range(nw):
                        uc = struct.unpack_from("<H", pe, p + k * 44)[0]
                        bmp = pe[p + k * 44 + 3 : p + k * 44 + 41]
                        if not any(bmp):
                            empty_wide += 1
                        wide.append(chr(uc))
                    return {
                        "offset": i,
                        "pkg_len": pkg_len,
                        "narrow_count": nn,
                        "wide_count": nw,
                        "total_count": nn + nw,
                        "empty_narrow": empty_narrow,
                        "empty_wide": empty_wide,
                        "narrow_chars": narrow,
                        "wide_chars": wide,
                    }
    return None


def parse_hii_strings(pe: bytes) -> dict[str, list[str]]:
    res: dict[str, list[str]] = {}
    i = 0
    while i < len(pe) - 48:
        if pe[i + 3] == 0x04:
            plen = struct.unpack_from("<I", pe, i)[0] & 0xFFFFFF
            hdr_sz, str_off = struct.unpack_from("<II", pe, i + 4)
            if 48 <= hdr_sz <= 96 and hdr_sz == str_off and 64 < plen <= len(pe) - i:
                lang_raw = pe[i + 46 : i + hdr_sz]
                if b"\x00" in lang_raw:
                    lang = lang_raw.split(b"\x00", 1)[0].decode("ascii", "ignore")
                    if lang in ("en-US", "zh-CN", "zh-cn", "x-UEFI-AMI") or (
                        len(lang) >= 2 and all(c.isalnum() or c == "-" for c in lang)
                    ):
                        p = i + str_off
                        end = i + plen
                        strs: list[str] = []
                        while p < end:
                            bt = pe[p]
                            p += 1
                            if bt == 0x00:
                                break
                            elif bt == 0x01:
                                z = pe.find(b"\x00", p, end)
                                if z == -1:
                                    break
                                p = z + 1
                            elif bt == 0x02:
                                p += 1
                                z = pe.find(b"\x00", p, end)
                                if z == -1:
                                    break
                                p = z + 1
                            elif bt in (0x10, 0x11, 0x12):
                                break
                            elif bt == 0x14:
                                z = p
                                while z + 1 < end and (pe[z] != 0 or pe[z + 1] != 0):
                                    z += 2
                                strs.append(pe[p:z].decode("utf-16le", "ignore"))
                                p = z + 2
                            elif bt == 0x15:
                                p += 1
                                z = p
                                while z + 1 < end and (pe[z] != 0 or pe[z + 1] != 0):
                                    z += 2
                                strs.append(pe[p:z].decode("utf-16le", "ignore"))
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
                                    strs.append(pe[p:z].decode("utf-16le", "ignore"))
                                    p = z + 2
                            elif bt in (0x20, 0x21):
                                p += 2
                            elif bt == 0x22:
                                p += 1
                            elif bt == 0x30:
                                p += 1 + (pe[p] if p < end else 0)
                            elif bt == 0x31:
                                p += 2 + (struct.unpack_from("<H", pe, p)[0] if p + 1 < end else 0)
                            elif bt == 0x32:
                                p += 4 + (struct.unpack_from("<I", pe, p)[0] if p + 3 < end else 0)
                            else:
                                break
                        if strs:
                            res.setdefault(lang, []).extend(strs)
                        i += plen
                        continue
        i += 1
    return res


def verify_localization(buf8: bytes) -> dict:
    mods, errs = ac.extract_modules(buf8)
    issues = list(errs)

    amitse_pe = mods.get(GUID_AMITSE, {}).get("pe")
    if not amitse_pe:
        return {"passed": False, "issues": issues + ["AMITSE module missing"]}

    csum_ok, stored_csum, _ = ac.pe_checksum_valid(amitse_pe)
    if stored_csum != 0 and not csum_ok:
        issues.append("AMITSE PE CheckSum invalid")

    font = find_simple_font_package(amitse_pe)
    if font is None:
        return {"passed": False, "issues": issues + ["SimpleFont package not found in AMITSE"]}

    if font["empty_wide"] > 0:
        issues.append(f"SimpleFont has {font['empty_wide']} empty wide glyph bitmaps")

    font_set = set(font["narrow_chars"]) | set(font["wide_chars"])
    non_ascii_chars: set[str] = set()
    str_counts: dict[str, int] = {}
    for g, lbl in [(GUID_AMITSE, "AMITSE"), (GUID_SETUP, "Setup"), (GUID_PLATFORM, "Platform")]:
        pe = mods.get(g, {}).get("pe")
        if not pe:
            continue
        pkgs = parse_hii_strings(pe)
        en = pkgs.get("en-US", [])
        str_counts[lbl] = len(en)
        if lbl == "AMITSE":
            if len(en) < 100:
                issues.append(f"AMITSE en-US string package truncated: only {len(en)} strings (expected >= 100)")
            en_vals = {s.strip() for s in en}
            for core_lbl, cands in [
                ("Enabled", {"启用", "Enabled"}),
                ("Disabled", {"禁用", "Disabled"}),
                ("Yes", {"是", "Yes"}),
                ("No", {"否", "No"}),
            ]:
                if not (en_vals & cands):
                    issues.append(f"AMITSE en-US missing required core string {core_lbl} ({sorted(cands)})")
        for s in en:
            for ch in s:
                if ord(ch) >= 0x80:
                    non_ascii_chars.add(ch)

    missing = sorted(c for c in non_ascii_chars if c not in font_set)
    if missing:
        issues.append(f"Missing {len(missing)} glyphs from SimpleFont: {''.join(missing[:20])}")

    return {
        "passed": len(issues) == 0,
        "narrow": font["narrow_count"],
        "wide": font["wide_count"],
        "total_glyphs": font["total_count"],
        "empty_wide": font["empty_wide"],
        "string_counts": str_counts,
        "non_ascii_used": len(non_ascii_chars),
        "missing_glyphs": len(missing),
        "has_snowmod_banner": b"SnowMod-X99BIOS" in amitse_pe or "SnowMod-X99BIOS".encode("utf-16le") in amitse_pe,
        "issues": issues,
    }


def render_simsun_simple_font(chars: list[str], font_name: str = "SimSun", px_height: int = 16) -> bytes:
    """Render EFI_HII_SIMPLE_FONT_PACKAGE (22B narrow + 44B wide) via Windows GDI."""
    gdi32 = ctypes.windll.gdi32
    user32 = ctypes.windll.user32

    hdc = user32.GetDC(None)
    memdc = gdi32.CreateCompatibleDC(hdc)

    class BITMAPINFOHEADER(ctypes.Structure):
        _fields_ = [
            ("biSize", wt.DWORD), ("biWidth", wt.LONG), ("biHeight", wt.LONG),
            ("biPlanes", wt.WORD), ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
            ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", wt.LONG), ("biYPelsPerMeter", wt.LONG),
            ("biClrUsed", wt.DWORD), ("biClrImportant", wt.DWORD),
        ]

    class BITMAPINFO(ctypes.Structure):
        _fields_ = [("bmiHeader", BITMAPINFOHEADER), ("bmiColors", wt.DWORD * 2)]

    bmi = BITMAPINFO()
    bmi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.bmiHeader.biWidth = 16
    bmi.bmiHeader.biHeight = -19  # top-down 19 rows
    bmi.bmiHeader.biPlanes = 1
    bmi.bmiHeader.biBitCount = 1
    bmi.bmiHeader.biCompression = 0
    bmi.bmiColors[0] = 0x00000000
    bmi.bmiColors[1] = 0x00FFFFFF

    bits_ptr = ctypes.c_void_p()
    hbmp = gdi32.CreateDIBSection(memdc, ctypes.byref(bmi), 0, ctypes.byref(bits_ptr), None, 0)
    hfont = gdi32.CreateFontW(-px_height, 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 3, 0, font_name)
    old_bmp = gdi32.SelectObject(memdc, hbmp)
    old_fnt = gdi32.SelectObject(memdc, hfont)
    gdi32.SetBkColor(memdc, 0x00000000)
    gdi32.SetTextColor(memdc, 0x00FFFFFF)
    gdi32.SetBkMode(memdc, 2)

    narrow = sorted({c for c in chars if ord(c) < 0x80 and ord(c) >= 0x20})
    wide = sorted({c for c in chars if ord(c) >= 0x80})

    class RECT(ctypes.Structure):
        _fields_ = [("left", wt.LONG), ("top", wt.LONG), ("right", wt.LONG), ("bottom", wt.LONG)]

    rect = RECT(0, 0, 16, 19)
    hbrush = gdi32.GetStockObject(4)  # BLACK_BRUSH

    narrow_buf = bytearray()
    for ch in narrow:
        user32.FillRect(memdc, ctypes.byref(rect), hbrush)
        buf_u = ctypes.create_unicode_buffer(ch)
        gdi32.TextOutW(memdc, 0, 1, buf_u, 1)
        gdi32.GdiFlush()
        raw = (ctypes.c_ubyte * (19 * 4)).from_address(bits_ptr.value)
        col1 = bytes(raw[r * 4] for r in range(19))
        narrow_buf += struct.pack("<HB", ord(ch), 0) + col1

    wide_buf = bytearray()
    for ch in wide:
        user32.FillRect(memdc, ctypes.byref(rect), hbrush)
        buf_u = ctypes.create_unicode_buffer(ch)
        gdi32.TextOutW(memdc, 0, 1, buf_u, 1)
        gdi32.GdiFlush()
        raw = (ctypes.c_ubyte * (19 * 4)).from_address(bits_ptr.value)
        col1 = bytes(raw[r * 4] for r in range(19))
        col2 = bytes(raw[r * 4 + 1] for r in range(19))
        wide_buf += struct.pack("<HB", ord(ch), 0) + col1 + col2 + b"\x00\x00\x00"

    gdi32.SelectObject(memdc, old_fnt)
    gdi32.SelectObject(memdc, old_bmp)
    gdi32.DeleteObject(hfont)
    gdi32.DeleteObject(hbmp)
    gdi32.DeleteDC(memdc)
    user32.ReleaseDC(None, hdc)

    pkg_len = 8 + len(narrow_buf) + len(wide_buf)
    hdr = struct.pack("<I", pkg_len)[:3] + bytes([0x07]) + struct.pack("<HH", len(narrow), len(wide))
    return hdr + bytes(narrow_buf) + bytes(wide_buf)


def cmd_inspect_font(args: argparse.Namespace) -> int:
    buf8 = _load_8m(args.image)
    mods, _ = ac.extract_modules(buf8)
    pe = mods[GUID_AMITSE]["pe"]
    font = find_simple_font_package(pe)
    if not font:
        print("SimpleFont package not found")
        return 1
    print(
        f"SimpleFont @ 0x{font['offset']:X}: len={font['pkg_len']}B "
        f"total={font['total_count']} (narrow={font['narrow_count']}, wide={font['wide_count']}) "
        f"empty_wide={font['empty_wide']}"
    )
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    res = verify_localization(_load_8m(args.image))
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        st = "PASS" if res["passed"] else "FAIL"
        print(
            f"[{st}] {args.image}: glyphs={res.get('total_glyphs')} "
            f"(narrow={res.get('narrow')}, wide={res.get('wide')}), "
            f"empty_wide={res.get('empty_wide')}, missing={res.get('missing_glyphs')}, "
            f"banner={res.get('has_snowmod_banner')}"
        )
        for iss in res["issues"]:
            print(f"  [ERR] {iss}")
    return 0 if res["passed"] else 1


def cmd_build_font(args: argparse.Namespace) -> int:
    buf8 = _load_8m(args.from_rom)
    mods, _ = ac.extract_modules(buf8)
    chars: set[str] = {chr(c) for c in range(0x20, 0x7F)}
    for g in (GUID_AMITSE, GUID_SETUP, GUID_PLATFORM):
        pe = mods.get(g, {}).get("pe")
        if pe:
            pkgs = parse_hii_strings(pe)
            for s in pkgs.get("en-US", []):
                chars.update(s)
    font_bin = render_simsun_simple_font(sorted(chars))
    args.out.write_bytes(font_bin)
    nn, nw = struct.unpack_from("<HH", font_bin, 4)
    print(f"Built SimSun 16px SimpleFont -> {args.out} ({len(font_bin)}B, narrow={nn}, wide={nw})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SnowMod localization & SimSun 16px font tool")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_if = sub.add_parser("inspect-font", help="Inspect AMITSE SimpleFont package")
    p_if.add_argument("image", type=pathlib.Path)
    p_if.set_defaults(func=cmd_inspect_font)

    p_vf = sub.add_parser("verify", help="Verify localization & 0 missing glyphs")
    p_vf.add_argument("image", type=pathlib.Path)
    p_vf.add_argument("--json", action="store_true")
    p_vf.set_defaults(func=cmd_verify)

    p_bf = sub.add_parser("build-font", help="Build SimSun 16px SimpleFont binary via Windows GDI")
    p_bf.add_argument("--from-rom", type=pathlib.Path, required=True)
    p_bf.add_argument("--out", type=pathlib.Path, required=True)
    p_bf.set_defaults(func=cmd_build_font)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
