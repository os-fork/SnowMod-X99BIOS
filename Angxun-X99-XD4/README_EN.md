# ANGXUN X99-XD4 V2.0 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `XD4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `XD4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: ANGXUN X99-XD4 V2.0 (Single-Socket LGA2011-3 DDR4, C612 SPS `3.72.0.0`, `$FID = X9XD4001`, `2025-01-04`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Untested on real hardware
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the official ANGXUN **X99-XD4 V2.0** stock BIOS [`原厂底包/X9XD4001.bin`](原厂底包/X9XD4001.bin) (`$FID = X9XD4001`, `2025-01-04`), preserving stock IFD/ME, SMBIOS/DMI (`INTEL / X99-XD4 / V2.0`), and onboard drivers; features Chinese–English reference & annotation UI, `A134C001` v5.4 dynamic all-core turbo unlock (with unlocked XE CPU `ocBins == 7` bypass, MSR `0x601` sync, and removed `-110 mV` artificial undervolt cap), 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI**: Localized `AMITSE`, `Setup`, and `Platform` with `[Original English Name]` and **`[本固件]`** notes plus embedded `SimSun 16px` font (`103` narrow + `809` wide, `912` glyphs total, **0 missing glyphs**).
- **Dynamic E5 v3 Turbo Unlock + Unlocked XE Bypass + 3-Rail Undervolt & S3 Resume**: `A134C001` v5.6 + `A134S3Pei` v5.6 (auto-bypasses `MSR 0x1AD..0x1AF` and `OC_LOCK` for unlocked `E5-16xx v3 / i7-5xxx` CPUs where `ocBins == 7`, syncs `MSR 0x601` current limit, removes the artificial `-110 mV` undervolt cap while keeping the 11-bit OC Mailbox signed overflow guard `<= 1000 mV` — start at `40~60 mV` and clear CMOS if unstable; `PpmInitialize` 3-site decoupled PL1/PL2 with `Auto` fused TDP default and `300W/350W` manual clamp).
- **Stock Native Resizable BAR**: Stock `PciBus` (`69,376 B`, byte-identical to community-verified `Angxun-X99-XD3`) with ExtCap `0x15`; Sweet-Spot defaults `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removed `0x306F2` while preserving E5 v4 `0x0406F1`, `MPDT`, and `FIT`; unlocked `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check Board Model — NEVER Cross-Flash XD3 or DD41**: Strictly for **ANGXUN X99-XD4 V2.0 (Single-Socket DDR4, `$FID = X9XD4001`, `2025-01-04`, 16 MB SPI Flash)**. **NEVER flash onto DDR3 `X99-XD3` (`X9XD3003`) or dual-socket `X99-DD41`**. Untested on real hardware — back up first.
> 2. **Choose `[1]` or `[2]`**: Modern UEFI GOP + GPT → **`[1]` Sweet-Spot (`XD4ZH_8M.bin`)**; legacy/non-GOP GPUs or MBR → **`[2]` Stock-Defaults (`XD4ZH_DEF_8M.bin`)**.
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

- `A134C001` v5.6 (`IntelSetup 0x17EC`, `Xd4A134Dig`, `OFF_PP0_CUR_EN=0x162D`, `OFF_PP0_CUR_LIM=0x13D3`, `ocBins == 7` XE bypass, `-110 mV` cap removed with `<= 1000 mV` 11-bit guard) + `A134S3Pei` v5.6 (`FV[2]`, XIP base `0xFFEB39F8`) + `PpmInitialize` (`3FFCAE95`, `15,040 B` `sigA`) 3-site patch + `SnowModBrandDxe` (`SnowMod-XD4-v5.6`) + `AMITSE` banners (`<DEL> / <F11>`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD4ZH_8M.bin`** | 8,388,608 | `3743170b8594cddec588bf421201ba53` | `874b65a31fbd3d656ad1b1087daf3584ad4d66d2f19f306a22698e63e4778f42` |
| **`XD4ZH_DEF_8M.bin`** | 8,388,608 | `3da34ecf8a6c8e8b5bbb0cb7ad3dfd6f` | `023b9bd5cfe2156071cb8e3f791509c04d088580fe555907d9ba167361a72409` |
| **`XD4ZH.ROM`** | 16,777,216 | `f5a18783635ee86eb890aba31be31583` | `8b03056320b5b72ced415317cb15da63f625e4ec4cc2cf707547299ba537fb8b` |
| **`XD4ZH_DEF.ROM`** | 16,777,216 | `44f8d37bc56fdc9c8f4c8dcbbea914d6` | `8faad246f539b7c5a4b18ea11d52b9adb384b7bd8f9ea19225d424a57ce86eb3` |
| [`原厂底包/X9XD4001.bin`](原厂底包/X9XD4001.bin) | 16,777,216 | `b8c604d9970de3fe37c001e6965e1007` | `7fdc9b388386dd6f53573ecc545a7f195127e0da92828d207811306b0d563a95` |
| `fparts.txt` | 10,025 | `b316ac839117feb6f46c9573f73f1f24` | `27182b76b42a296d9f927c4c7361f55de43d9401911cc8b6c648a50b7033c99d` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
