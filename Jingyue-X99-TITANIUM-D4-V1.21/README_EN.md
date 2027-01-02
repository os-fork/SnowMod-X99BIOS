# JGINYUE X99 TITANIUM D4 ATX V1.21 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TID4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `TID4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99 TITANIUM D4 ATX V1.21 / V1.01 (Single-Socket LGA2011-3 DDR4, 8-series desktop ME, `$FID = X99H8816`, `2023-12-06` stock base, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested (GitHub user [Zhyupe2468](https://github.com/snow930/SnowMod-X99BIOS/discussions/61) check-in: V1.01 cross-flashed cleanly with identical `$FID` & ME checksum; `E5 2690 v3` + DDR4 12G (8+4) + GT 720/P106-100, Sweet-Spot Default booted, dynamic all-core 3.5 GHz, IA `-60 mV` / CLR `-50 mV` / SA `-30 mV` stable; `Above 4G` enabled, keep CR 2T for mixed RAM; QQ group member **亚** check-in (2026-12-24): `E5-2696 v4` + 32 GB DDR4 (4×8 GB / 2400 MHz) + `AMD Radeon RX 580 2048SP` (GPT), `SnowMod-TID4-v5.1` flashed successfully and boots cleanly)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the official JGINYUE **X99 TITANIUM D4 ATX V1.21** stock BIOS [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) (`2024-05-08` package, `$FID = X99H8816`, SMBIOS `Intel / JGINYUE X99 TITANIUM D4`, `12/06/2023`), preserving stock IFD/ME, SMBIOS/DMI, and onboard hardware drivers; features Chinese–English reference & annotation UI, `A134C001` v5.1 dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI**: Localized `AMITSE`, `Setup`, and `Platform` with `[Original English Name]` and **`[本固件]`** notes plus embedded `SimSun 16px` font (`103` narrow + `786` wide, `889` glyphs total, **0 missing glyphs**).
- **Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & S3 Resume**: `A134C001` v5.6 (`0x17A4` `IntelSetup`) + `A134S3Pei` (`5–110 mV` undervolting, `PpmInitialize` 3-site decoupled PL1/PL2 with `Auto` fused TDP default and `300W/350W` manual clamp).
- **Stock Native Resizable BAR**: Stock `PciBus` (`69,440 B`) with PCIe ExtCap `0x15` (`Setup[0x34]` Above 4G + `Setup[0x35]` Re-Size BAR); Sweet-Spot defaults `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removed `0x306F2` while preserving E5 v4 `0x0406F1` rev `0xB00002E`, `MPDT`, and `FIT`; unlocked `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check Board Model — NEVER Cross-Flash Shared-FID Boards**: `$FID = X99H8816` is shared across several JGINYUE 8/9-series desktop-PCH boards. Strictly for **JGINYUE X99 TITANIUM D4 ATX V1.21 / V1.01 (DDR4, `12/06/2023` native ReBAR stock base, 16 MB SPI Flash; V1.01 community-confirmed compatible with identical `$FID` & ME checksum)**. **NEVER flash onto DDR3 `X99M-H D3` or `X99-TI D3/D4 PLUS` (`J99TI302`)**. Now **✅ Community-tested** — still verify board model and back up first.
> 2. **Choose `[1]` or `[2]`**: Modern UEFI GOP + GPT → **`[1]` Sweet-Spot (`TID4ZH_8M.bin`)**; legacy/non-GOP GPUs or MBR → **`[2]` Stock-Defaults (`TID4ZH_DEF_8M.bin`)**.
> 3. **Flash 8 MB BIOS Region First**: Run **`一键刷写BIOS.bat`** as Administrator (leaves stock IFD/ME untouched). For SPI programmer clips, always write the full 16 MB `.ROM`.
> 4. **Prevent Garbled Chinese BIOS Text**: On `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Switch `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`.

---

## 🚀 3-Step Flash & Quick Start

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
2. Clear CMOS (or `F3` → `F4` in BIOS) and tune **`Intel 平台设置 → 超频设置`** (`偏移符号` MUST be `[-]`).
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

---

## 🔧 Technical Details, File List & Checksums

<details>
<summary>⚙️ Click to expand: Architecture & Checksums</summary>

- `A134C001` v5.6 (`IntelSetup 0x17A4`, `Tid4A134Dig`) + `A134S3Pei` (`FV[2]`) + `PpmInitialize` (`3FFCAE95`, `15,008 B` `sigB`) 3-site patch + `SnowModBrandDxe` (`SnowMod-TID4-v5.6`) + `AMITSE` banners (`<DEL> / <ESC>`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TID4ZH_8M.bin`** | 8,388,608 | `5cb04e2fc25a32b0cecc80dd5372b040` | `1258edccc27dcc6d66a0d1f3fdeabefa2f66b69d01b2816573b40ba7b33d30d6` |
| **`TID4ZH_DEF_8M.bin`** | 8,388,608 | `4c3201035960c2655a99b41d9e3654d2` | `32a97aa32e9644041b76536dd0b8c4170f12cdfc13d62288153db5a03b3d0ad5` |
| **`TID4ZH.ROM`** | 16,777,216 | `7a1d03886716c48c514cadedcabd3f8f` | `9f33529e5f2e4b0755caeacaf6e9ee1a7416b12b45d0359280093b4b66f31420` |
| **`TID4ZH_DEF.ROM`** | 16,777,216 | `9274fedd0b74ccae37e898511cd1ab9c` | `0c8699f7c9f3362c99f8742c0b2262d6e3770ce7f88a5f82141886c0f1f175b0` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | 16,777,216 | `769c5792ff5e319c2c0bbe93803d9842` | `3baa38e3d705a8bbcf7ec036f269aea40fc894ea42d95e2ba1ff9b36fd15d9f5` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
