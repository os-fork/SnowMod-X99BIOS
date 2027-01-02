#!/usr/bin/env python3
"""
Unlock & enable Quiet Boot (AMITSESetup[0x50] = 1) on the 16 X99 boards where
stock firmware shipped with Quiet Boot disabled or locked to a single Disabled
OneOf option in Setup IFR.

Two exact-length (zero-$SPF-shift) Setup PE IFR patches are supported:
  - Type A (28B CheckBox with Default=0, MfgDefault=0):
      flip both DefaultId 0x0 and 0x1 values from 0 -> 1.
  - Type B (26B locked single-option OneOf Min=0 Max=0 Disabled):
      replace with 14B CheckBox (scope=0, Flags=0x03 Default|MfgDefault) +
      two 6B SuppressIf False; End no-ops.

In addition, all valid NVAR AMITSESetup entries in FV0 and FV1 have byte
offset 0x50 set to 0x01 (recomputing NVAR checksum if flags & 0x40).

Usage:
    python tools/fix_quiet_boot.py
"""

from __future__ import annotations

import hashlib
import pathlib
import re
import struct
import subprocess
import sys
import tempfile
import uuid

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
IFREXTRACTOR = pathlib.Path(r"G:\_x99_tools\bin\ifrextractor.exe")

sys.path.insert(0, str(TOOLS_DIR))
import audit_convergence as ac
import converge_roms as cr

GUID_SETUP_STR = "899407D7-99FE-43D8-9A21-79EC328CAC21"
GUID_SETUP_LE = uuid.UUID(GUID_SETUP_STR).bytes_le

TYPE_A_BOARDS = [
    "HSGM-X99-S680",
    "Jingsha-X99-8D3",
    "Jingsha-X99-D8I-PLUS",
    "Jingyue-X99I-SERVER",
    "Koenao-X99-EV3-V1.23",
]

TYPE_B_BOARDS = [
    "Koenao-X99-D3M4",
    "Koenao-X99-EV3-V2.0",
    "Koenao-X99-KLX99115",
    "Koenao-X99D4M4",
    "Koenao-ZX-D3M-V1.2",
    "Koenao-ZX-X99D3-V1.2",
    "Koenao-ZX-X99D3-V1.5",
    "Koenao-ZX-X99D3-V2.0",
    "Koenao-ZX-X99D3-V2.0-X99D3201",
    "Koenao-ZX-X99D3T-V1.01",
    "Yingjie-ZX-X99D3M-V2.1",
]

RE_TYPE_A = re.compile(
    rb"\x06\x8e.{6}\x06\x00\x50\x00\x00\x00\x5b\x06\x00\x00\x00\x00\x5b\x06\x01\x00\x00\x00\x29\x02",
    re.S,
)
RE_TYPE_B = re.compile(
    rb"\x05\x91.{6}\x06\x00\x50\x00\x10\x10\x00\x00\x00\x09\x07.{2}\x30\x00\x00\x29\x02",
    re.S,
)


def patch_setup_pe_quiet_boot(pe: bytes, kind: str) -> bytes:
    buf = bytearray(pe)
    if kind == "A":
        matches = list(RE_TYPE_A.finditer(buf))
        if len(matches) != 1:
            raise RuntimeError(f"Expected 1 Type-A Quiet Boot match, found {len(matches)}")
        m = matches[0]
        orig = bytes(buf[m.start() : m.end()])
        assert len(orig) == 28
        repl = orig[:14] + b"\x5b\x06\x00\x00\x00\x01\x5b\x06\x01\x00\x00\x01\x29\x02"
        assert len(repl) == 28
        buf[m.start() : m.end()] = repl
    elif kind == "B":
        matches = list(RE_TYPE_B.finditer(buf))
        if len(matches) != 1:
            raise RuntimeError(f"Expected 1 Type-B Quiet Boot match, found {len(matches)}")
        m = matches[0]
        orig = bytes(buf[m.start() : m.end()])
        assert len(orig) == 26
        repl = (
            b"\x06\x0e"
            + orig[2:8]
            + b"\x06\x00\x50\x00\x00\x03"
            + (b"\x0a\x82\x47\x02\x29\x02" * 2)
        )
        assert len(repl) == 26
        buf[m.start() : m.end()] = repl
    else:
        raise ValueError(f"Unknown patch kind: {kind}")

    return cr.recompute_pe_checksum(bytes(buf))


def verify_setup_pe_with_ifrextractor(pe_bytes: bytes, kind: str) -> None:
    with tempfile.TemporaryDirectory(prefix="qb_ifr_") as td:
        td_path = pathlib.Path(td)
        pe_path = td_path / "Setup_patched.pe"
        pe_path.write_bytes(pe_bytes)
        res = subprocess.run(
            [str(IFREXTRACTOR), str(pe_path), "verbose"],
            capture_output=True,
            text=True,
            cwd=td_path,
        )
        if res.returncode != 0:
            raise AssertionError(
                f"ifrextractor failed (rc={res.returncode}): {res.stdout}\n{res.stderr}"
            )
        txt_files = list(td_path.glob("*.txt"))
        if not txt_files:
            raise AssertionError("ifrextractor produced no .txt output")
        lines = txt_files[0].read_text(encoding="utf-8", errors="ignore").splitlines()
        for i, line in enumerate(lines):
            if "VarOffset: 0x50," in line and "VarStoreId: 0x6," in line:
                window = "\n".join(lines[max(0, i - 1) : min(len(lines), i + 6)])
                if kind == "A":
                    if "CheckBox" not in window or "Default DefaultId: 0x0 Value: 1" not in window:
                        raise AssertionError(f"Type-A IFR verify failed:\n{window}")
                else:
                    if "CheckBox" not in window or "Default: Enabled" not in window:
                        raise AssertionError(f"Type-B IFR verify failed:\n{window}")
                return
        raise AssertionError("Quiet Boot (VarStoreId: 0x6, VarOffset: 0x50) not found in patched IFR")


def patch_nvram_amitsesetup(buf: bytearray) -> int:
    """Set AMITSESetup[0x50] = 0x01 for all valid NVAR entries in FV0/FV1."""
    needle = b"AMITSESetup\x00"
    patched = 0
    fvs = ac.parse_fvs(bytes(buf))
    for fi, (fv_s, fv_l, _fv_hl, _fg) in enumerate(fvs[:2]):
        fv_end = fv_s + fv_l
        if fv_l > 0x80000 and b"NVAR" not in buf[fv_s:fv_end]:
            continue
        pos = fv_s
        while True:
            idx = buf.find(needle, pos, fv_end)
            if idx == -1:
                break
            pos = idx + 1
            if idx - 11 < fv_s:
                continue
            nvar_start = idx - 11
            if buf[nvar_start : nvar_start + 4] != b"NVAR":
                continue
            sz = struct.unpack_from("<H", buf, nvar_start + 4)[0]
            flags = buf[nvar_start + 9]
            data_off = idx + len(needle)
            target_off = data_off + 0x50
            if sz < 11 + len(needle) + 0x51:
                continue
            if nvar_start + sz > fv_end or target_off >= nvar_start + sz:
                continue
            if buf[target_off] != 0x01:
                buf[target_off] = 0x01
                if flags & 0x40:
                    csum_off = nvar_start + sz - 1
                    other_sum = sum(buf[nvar_start:csum_off])
                    buf[csum_off] = (-other_sum) & 0xFF
            patched += 1
    if patched == 0:
        raise RuntimeError("No valid NVAR AMITSESetup entries found in FV0/FV1")
    return patched


def patch_9221315b_amitsesetup(buf: bytearray) -> int:
    """Sync AMITSESetup[0x50] = 0x01 inside 9221315B FFS section 0x19."""
    g_922_le = uuid.UUID("9221315B-30BB-46B5-813E-1B1BF4712BD3").bytes_le
    needle = b"AMITSESetup\x00"
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if fg != g_922_le or ft == 0xF0:
                continue
            attr = fv_sub[fpos + 19]
            secss = ac.parse_sections(fb)
            lzs = next(
                (s for s in secss if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA),
                None,
            )
            if lzs:
                orig_lzhdr = bytearray(lzs[1][:20])
                doff = struct.unpack_from("<H", lzs[1], 16)[0]
                orig_pl = lzs[1][doff - 4 :]
                dec = ac.lzma_decompress_efi(orig_pl)
                dsecs = [(t, d) for t, d in ac.parse_sections(dec) if isinstance(t, int)]
            else:
                dsecs = [(t, d) for t, d in secss if isinstance(t, int)]
            raw19 = next((d for t, d in dsecs if t == 0x19), None)
            if raw19 is None or raw19[:4] != b"NVAR":
                return 0
            new19 = bytearray(raw19)
            sd_sz = struct.unpack_from("<H", new19, 4)[0]
            changed = 0
            pos = 0
            while pos < sd_sz:
                idx = new19.find(needle, pos, sd_sz)
                if idx == -1:
                    break
                pos = idx + 1
                if idx < 11:
                    continue
                nvar_start = idx - 11
                if new19[nvar_start : nvar_start + 4] != b"NVAR":
                    continue
                sz = struct.unpack_from("<H", new19, nvar_start + 4)[0]
                flags = new19[nvar_start + 9]
                target_off = idx + len(needle) + 0x50
                if sz < 11 + len(needle) + 0x51 or nvar_start + sz > sd_sz or target_off >= nvar_start + sz:
                    continue
                if new19[target_off] != 0x01:
                    new19[target_off] = 0x01
                    if flags & 0x40:
                        csum_off = nvar_start + sz - 1
                        new19[csum_off] = (-sum(new19[nvar_start:csum_off])) & 0xFF
                    changed += 1
            if changed:
                new_dsecs = [(t, bytes(new19) if t == 0x19 else d) for t, d in dsecs]
                if lzs:
                    inner = cr.build_sections(new_dsecs)
                    comp = cr.lzma_compress_efi_with_hdr(inner, orig_pl)
                    attr_val = struct.unpack_from("<H", orig_lzhdr, 18)[0] | 0x01
                    struct.pack_into("<H", orig_lzhdr, 18, attr_val)
                    new_body = cr.build_sections([(0x02, bytes(orig_lzhdr) + comp)])
                else:
                    new_body = cr.build_sections(new_dsecs)
                new_ffs = cr.build_ffs(g_922_le, ft, attr, new_body, state=0xF8)
                cr.replace_or_relocate_ffs(buf, g_922_le, new_ffs)
            return changed
    return 0


def find_setup_ffs(buf8: bytes) -> tuple[int, int, int, bytes]:
    """Return (ftype, attr, state, body) for top-level Setup FFS."""
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf8):
        fv_sub = buf8[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if fg == GUID_SETUP_LE and ft != 0xF0:
                attr = fv_sub[fpos + 19]
                state = fv_sub[fpos + 23]
                return ft, attr, state, fb
    raise RuntimeError(f"Setup FFS ({GUID_SETUP_STR}) not found in top-level FVs")


def patch_image_8m(orig_8m: bytes, bak8: bytes, kind: str, is_def: bool) -> tuple[bytes, int]:
    buf = bytearray(orig_8m)

    # 1. Patch Setup PE Quiet Boot IFR (exact same length)
    ftype, attr, state, orig_body = find_setup_ffs(bytes(buf))
    mods, errs = ac.extract_modules(bytes(buf))
    if errs:
        raise AssertionError(f"Pre-patch module extraction errors: {errs}")
    setup_pe = mods[GUID_SETUP_STR]["pe"]
    patched_pe = patch_setup_pe_quiet_boot(setup_pe, kind)
    verify_setup_pe_with_ifrextractor(patched_pe, kind)

    new_body = cr.rebuild_ppm_body_with_pe(orig_body, patched_pe)
    new_ffs = cr.build_ffs(GUID_SETUP_LE, ftype, attr, new_body, state=0xF8)
    cr.replace_or_relocate_ffs(buf, GUID_SETUP_LE, new_ffs)
    cr.normalize_fvs_pads_and_alignment(buf)

    # 2. Patch NVRAM AMITSESetup[0x50] = 1 in FV0/FV1 and 9221315B
    nvar_count = patch_nvram_amitsesetup(buf)
    patch_9221315b_amitsesetup(buf)

    post_8m = bytes(buf)
    assert len(post_8m) == 0x800000

    # 3. Full post-patch verification
    fit_ok, fit_msg = ac.check_fit_and_ucode(post_8m)
    if not fit_ok:
        raise AssertionError(f"FIT check failed: {fit_msg}")

    baks, _ = ac.extract_modules(bak8)
    post_mods, post_errs = ac.extract_modules(post_8m)
    post_errs.extend(ac.check_spf_integrity(bak8, post_8m, baks, post_mods))
    if post_errs:
        raise AssertionError(f"Module/SPF verification failed: {post_errs}")

    nv_chk = ac.audit_nvram(bak8, post_8m, is_def=is_def)
    if nv_chk["issues"]:
        raise AssertionError(f"NVRAM audit failed: {nv_chk['issues']}")

    if post_mods[GUID_SETUP_STR]["pe"] != patched_pe:
        raise AssertionError("Patched Setup PE mismatch after round-trip")

    return post_8m, nvar_count


def main() -> int:
    targets = [(b, "A") for b in TYPE_A_BOARDS] + [(b, "B") for b in TYPE_B_BOARDS]
    total_images = 0

    for bname, kind in targets:
        bdir = ROOT / bname
        if not bdir.is_dir():
            raise FileNotFoundError(f"Board directory missing: {bdir}")
        stock_dir = bdir / "原厂底包" if (bdir / "原厂底包").is_dir() else bdir / "bak"
        baks = sorted(stock_dir.glob("*.bin")) + sorted(stock_dir.glob("*.rom"))
        if not baks:
            raise FileNotFoundError(f"No stock backup in {stock_dir}")
        bak_raw = baks[0].read_bytes()
        bak8 = bak_raw[0x800000:] if len(bak_raw) == 0x1000000 else bak_raw

        bins = [
            p
            for p in sorted(bdir.glob("*_8M.bin"))
            if not p.name.upper().startswith("BACKUP_")
        ]
        if not bins:
            raise FileNotFoundError(f"No *_8M.bin images found in {bdir}")

        print(f"=== [{kind}] {bname} ({len(bins)} 8M images) ===")
        for p8 in bins:
            is_def = "_DEF" in p8.name.upper()
            orig_8m = p8.read_bytes()
            post_8m, nvar_cnt = patch_image_8m(orig_8m, bak8, kind, is_def=is_def)

            rom_cand = bdir / p8.name.replace("_8M.bin", ".ROM")
            if rom_cand.exists():
                orig_rom = rom_cand.read_bytes()
                assert len(orig_rom) == 0x1000000, f"{rom_cand.name} size != 16MB"
                assert orig_rom[0x800000:] == orig_8m, f"{rom_cand.name} 8M slice mismatch"
                post_rom = orig_rom[:0x800000] + post_8m
                rom_cand.write_bytes(post_rom)
                print(
                    f"  [OK] {rom_cand.name} (NVAR={nvar_cnt}) "
                    f"MD5={hashlib.md5(post_rom).hexdigest().upper()}"
                )

            p8.write_bytes(post_8m)
            total_images += 1
            print(
                f"  [OK] {p8.name} (NVAR={nvar_cnt}) "
                f"MD5={hashlib.md5(post_8m).hexdigest().upper()}"
            )

    print(f"\nDONE: patched & verified {total_images} 8M images across {len(targets)} boards.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
