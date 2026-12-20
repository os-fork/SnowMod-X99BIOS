# Koenao / MACHINIST X99Z V102 (Custom BIOS)

> **Supported Motherboard**: Koenao / MACHINIST X99Z V102 (Single-Socket LGA2011-3, non-C612 8-series desktop PCH Intel ME `9.1.37.1002`, 16MB SPI Flash, `$FID = C612RD23`, SMBIOS `MACHINIST / X99Z V102 / C612RD24 / 2020-11-02`, `NCT5532D`) ｜ **Verification Status**: ⚠️ Untested on real hardware yet (community check-ins welcome!)  
> **Quick Entry**: [中文说明](README.md)

Deeply customized from the stock BIOS [`bak/C612RD24R.BIN`](bak/C612RD24R.BIN) uploaded in GitHub Discussion #58 (`$FID = C612RD23`, `2020-11-02`, 16MB). Despite the `C612RD24R.BIN` filename, IFD/ME inspection confirms a **non-C612 Intel ME `9.1.37.1002` desktop PCH** and `NCT5532D` Super-I/O. Preserves the stock first 8MB IFD/ME byte-for-byte, adds `SnowModBrandDxe` + `SnowModGopLogoDxe` (`5A90D302`), `A134C001 v5.1` + `A134S3Pei` S3 resume, and ports the byte-identical-origin `HSGM-X99-S680` native Resizable BAR `PciBus` (`Above 4G Decoding @ Setup[0x3A]`).

---

## ✨ Key Features

* **Bilingual Chinese–English Reference UI + `SimSun 16px`**: `885` glyphs (`103` narrow + `782` wide), **0 missing glyphs**, 0 blacklist hits, 100% format-specifier preservation.
* **Dynamic E5 v3 All-Core Turbo + 3-Rail Undervolt + S3 Resume (`SnowMod v5.1`)**: `A134C001 v5.1` (`IntelSetup = 0x17CB`, `Sm17CBA134D`) + 3-site `PpmInitialize` anti-overwrite patch (`sigB`) + 32-bit XIP `A134S3Pei` (`ImageBase=0xFFE983F8`). Defaults to `0 mV` with `[-]` negative offset prefix; E5 v4 automatically skips turbo unlock.
* **Ported Native Resizable BAR (No `ReBarState.exe`)**: Stock `PciBus` (`68,704 B`, MD5 `d5d6c8a7`) matches `HSGM-X99-S680` stock byte-for-byte; ported `HSGM-X99-S680` native ReBAR `PciBus` (`69,440 B`) bound to `Above 4G Decoding @ Setup[0x3A]`. Sweet-Spot enables `Above 4G`, disables `CSM`, and sets `Boot option filter = UEFI only` + `Storage/Video OpROM = UEFI`.
* **Hidden Menu Unlock + 4-Way Default Sync + `_DEF` Companion**: Unlocks 18 `Platform` suppress/grayout checks (`Form 0x0081` already open on stock). Decompresses/repacks LZMA-wrapped `9221315B` nested `StdDefaults` and syncs `FV[0]` + `9221315B` + `Setup/Platform IFR` + `$SPF`. Ships `X99ZZH_DEF.ROM` / `X99ZZH_DEF_8M.bin` for non-GOP legacy GPUs.
* **Win10/11 Microcode Bypass**: Bundles `WIN10_11_MCUPDATE_TOGGLE.bat`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify board & `$FID`**: Strictly for **Koenao / MACHINIST X99Z V102** (`$FID = C612RD23`, SMBIOS `MACHINIST X99Z V102 / C612RD24`, `ME 9.1.37.1002`, 16MB SPI). **Do NOT flash onto `HSGM-X99-S680`, `X99-K9`, or other X99 boards.** Back up first; for SPI programmer recovery, always write a full 16MB `.ROM`.
> 2. **Choose `[1]` Sweet-Spot (`X99ZZH_8M.bin`)** for UEFI GOP + GPT, or **`[2]` Stock-Defaults (`X99ZZH_DEF_8M.bin`)** for legacy/non-GOP GPUs or MBR.
> 3. **Flash 8MB BIOS region first** from a short ASCII path (`C:\X99Z\`) using `FLASH_WINDOWS_X99Z_BIOS_ONLY.bat` as Administrator.
> 4. **Prevent garbled Chinese text**: Never enable `Above 4G Decoding` while `CSM → Video = Legacy`.

---

## 🔧 Checksums & Static Verification

| File | Size (bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| `bak/C612RD24R.BIN` (stock 16MB) | `16,777,216` | `199EAC24E9CD278D366B7984DA67B4CF` | `F30150AE8CBE828FD9E3775BE659D9EADF96D98414E43C7D298776439A5ABA63` |
| `X99ZZH.ROM` (sweet-spot 16MB) | `16,777,216` | `D8F91A073B36DE38CC0FEEBDF4B22AC8` | `8B0656BF6EAB93BAD47716D1AB1F35E3A50B2F123F03F6BAEC9AD33E71986CDC` |
| `X99ZZH_8M.bin` (sweet-spot 8MB) | `8,388,608` | `ADD2CEE33F05F21F59544A8B8B5FFE7F` | `654BBFDCBC20C5B700E0EA368CA1F66935D9B26874239BE185AF8C3283CEC3F6` |
| `X99ZZH_DEF.ROM` (stock-default 16MB) | `16,777,216` | `51E78D62B0BC33A11E0E6EBB2DD5582D` | `496438BB902140C4D9FF3F9657DD220AA5AF7AE467417D4216F4097C768D1E3F` |
| `X99ZZH_DEF_8M.bin` (stock-default 8MB) | `8,388,608` | `266599E1AF89DDAD757C7541442E656D` | `C43C9EF3EC3CA01D0494F3193C2961F85A871E745DBB392C1CB86AE0C0F12FAD` |

- Microcode: removed `0x306F2 (0x44)`, kept `0x406F1 (0xB000038)` / `0x406F0 (0x14)` / `0x306F1 (0x14)`, `MPDT` anchored at `0x698390`, `FIT Type 0x01` updated.
- Verification: `x99_rom_inspect.py verify` (7/7 `[PASS]`), `x99_bios_localize.py verify` (6/6 `[PASS]`, `885` glyphs / `0` missing / `0` blacklist), `UEFIExtract_win64.exe` BIOS region `0` warnings.
