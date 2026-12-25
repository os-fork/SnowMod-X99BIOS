# Koenao / MACHINIST X99Z V102 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99ZZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99ZZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: Koenao / MACHINIST X99Z V102 (Single-Socket LGA2011-3, non-C612 8-series desktop PCH Intel ME `9.1.37.1002`, 16MB SPI Flash, `$FID = C612RD23`, SMBIOS `MACHINIST / X99Z V102 / C612RD24 / 2020-11-02`, `NCT5532D`) ｜ **Verification Status**: ✅ Community-tested (Bilibili user [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809), 12-21 21:34: flashed, no issues so far; the previously reported missing `_DEF` ReBAR option passed after the update; Bilibili user [黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001), 12-23 19:02: flashed and usable, asked whether the core-disable feature is gone after flashing (couldn't find it after searching))  
> **Quick Entry**: [中文说明](README.md)

Deeply customized from the stock BIOS [`bak/C612RD24R.BIN`](bak/C612RD24R.BIN) uploaded in GitHub Discussion #58 (`$FID = C612RD23`, `2020-11-02`, 16MB). Despite the `C612RD24R.BIN` filename, IFD/ME inspection confirms a **non-C612 Intel ME `9.1.37.1002` desktop PCH** and `NCT5532D` Super-I/O. Preserves the stock first 8MB IFD/ME byte-for-byte, adds `SnowModBrandDxe` + `SnowModGopLogoDxe` (`5A90D302`), `A134C001 v5.5` + `A134S3Pei` S3 resume, and ports the byte-identical-origin `HSGM-X99-S680` native Resizable BAR `PciBus` (`Above 4G Decoding @ Setup[0x3A]`).

---

## ✨ Key Features

* **Bilingual Chinese–English Reference UI + `SimSun 16px`**: `885` glyphs (`103` narrow + `782` wide), **0 missing glyphs**, 0 blacklist hits, 100% format-specifier preservation.
* **Dynamic E5 v3 All-Core Turbo + 3-Rail Undervolt + S3 Resume (`SnowMod v5.5`)**: `A134C001 v5.5` (`IntelSetup = 0x17CB`, `Sm17CBA134D`) + 3-site `PpmInitialize` anti-overwrite patch (`sigB`) + 32-bit XIP `A134S3Pei` (`ImageBase=0xFFE983F8`). Defaults to `0 mV` with `[-]` negative offset prefix; E5 v4 automatically skips turbo unlock.
* **Ported Native Resizable BAR (No `ReBarState.exe`)**: Stock `PciBus` (`68,704 B`, MD5 `d5d6c8a7`) matches `HSGM-X99-S680` stock byte-for-byte; ported `HSGM-X99-S680` native ReBAR `PciBus` (`69,440 B`) bound to `Above 4G Decoding @ Setup[0x3A]`. Sweet-Spot enables `Above 4G`, disables `CSM`, and sets `Boot option filter = UEFI only` + `Storage/Video OpROM = UEFI`.
* **Hidden Menu Unlock + Field-Level Default Sync + `_DEF` Companion**: Unlocks 18 `Platform` suppress/grayout checks (`Form 0x0081` already open on stock). Decompresses/repacks LZMA-wrapped `9221315B` nested `StdDefaults` and syncs verified fields across `FV[0]` + `9221315B` + `Setup/Platform IFR` + `$SPF`. Ships `X99ZZH_DEF.ROM` / `X99ZZH_DEF_8M.bin` for non-GOP legacy GPUs.

> The primary image retains two stock `Setup` layouts, `0x72` bytes in FV[0] and `0x80` in the nested record. CSM, boot filter, storage and video OpROM use offsets `65/69/6B/6C` and `73/77/79/7A` respectively (hex). Above 4G is 1 at FV[0] offset `0x3A`. Its nested field remains unverified.

* **Win10/11 Microcode Bypass**: Bundles `微码开关工具.bat`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify board & `$FID`**: Strictly for **Koenao / MACHINIST X99Z V102** (`$FID = C612RD23`, SMBIOS `MACHINIST X99Z V102 / C612RD24`, `ME 9.1.37.1002`, 16MB SPI). **Do NOT flash onto `HSGM-X99-S680`, `X99-K9`, or other X99 boards.** Back up first; for SPI programmer recovery, always write a full 16MB `.ROM`.
> 2. **Choose `[1]` Sweet-Spot (`X99ZZH_8M.bin`)** for UEFI GOP + GPT, or **`[2]` Stock-Defaults (`X99ZZH_DEF_8M.bin`)** for legacy/non-GOP GPUs or MBR.
> 3. **Flash 8MB BIOS region first** from a short ASCII path (`C:\X99Z\`) using `一键刷写BIOS.bat` as Administrator.
> 4. **Prevent garbled Chinese text**: Never enable `Above 4G Decoding` while `CSM → Video = Legacy`.

---

## 🔧 Checksums & Static Verification

| File | Size (bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| `bak/C612RD24R.BIN` (stock 16MB) | `16,777,216` | `199EAC24E9CD278D366B7984DA67B4CF` | `F30150AE8CBE828FD9E3775BE659D9EADF96D98414E43C7D298776439A5ABA63` |
| `X99ZZH.ROM` (sweet-spot 16MB) | `16,777,216` | `34D818F090AF964FF9CFD00A3B0800F6` | `B954FC2EAEF6BAA1227D928781E34CBAF25761419E847E29BF1D0CC0F8DFAB24` |
| `X99ZZH_8M.bin` (sweet-spot 8MB) | `8,388,608` | `53011AE07ED422AE81E200C67E0ADFCA` | `608AA88CA26545CAA44A8D8E43C2A4736BC3442F557FD584AE28D30225A4862C` |
| `X99ZZH_DEF.ROM` (stock-default 16MB) | `16,777,216` | `33C079D4A85AD93F105116F4A281E8FA` | `2D4D81A8D088B21CCB4FE88C13B394E44F8A3C25CDB954DD0257A774E53F0E11` |
| `X99ZZH_DEF_8M.bin` (stock-default 8MB) | `8,388,608` | `01B4F1522D95435BF41251A123D76262` | `97D999A037E6C6C442C092698C752C2F89E9C9327104012A22A8642F1B2A94C1` |

- Microcode: removed `0x306F2 (0x44)`, kept `0x406F1 (0xB000038)` / `0x406F0 (0x14)` / `0x306F1 (0x14)`, `MPDT` anchored at `0x698390`, `FIT Type 0x01` updated.
- Verification: `x99_rom_inspect.py verify` (7/7 `[PASS]`), `x99_bios_localize.py verify` (6/6 `[PASS]`, `885` glyphs / `0` missing / `0` blacklist), `UEFIExtract_win64.exe` BIOS region `0` warnings.
