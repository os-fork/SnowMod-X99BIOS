# Angxun ANGXUN X99-P3 V1.6 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `AXP3V16ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `AXP3V16ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> [!CAUTION]
> **ANGXUN `X99-P3` has 10+ official revisions spanning incompatible chipsets (C612 server PCH with SPS vs. desktop 8-series PCH with ME 9.1). Cross-flashing causes an immediate black screen — ALWAYS check the exact revision silk-screened on your motherboard PCB before flashing!**
> * **This page is ONLY for `X99-P3 V1.6`** (desktop 8-series PCH / ME 9.1, `$FID = X99P3010`, DDR3).
> * Other supported revisions: [`V5.23` (C612/X99 server PCH with SPS, `X99P3005`)](../Angxun-X99-P3-V5.23/README_EN.md) ｜ [`V9.01` (desktop 8-series PCH / ME 9.1, `X99P3002`)](../Angxun-X99-P3-V9.01/README_EN.md).
> * **Do NOT flash unsupported revisions**: `V1.2/V1.4/V1.5/V1.61/V1.62`, `V9.02`, or `P32/P33/P3X`.

> **Supported Board**: Angxun ANGXUN X99-P3 V1.6 (LGA2011-3 DDR3, desktop 8-series PCH / ME 9.1, 16MB SPI chip, `$FID = X99P3010`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from `X99P3010.bin` inside Angxun's official `X99-P3 (V1.6)` package `X99-P3V1.6_010_2026-3-11.rar` (`$FID = X99P3010`, SMBIOS `INTEL / X99-P3 / V1.6 / MB-202603112026`, 2026-03-11, desktop 8-series PCH / ME 9.1, `NCT5532D`), keeping factory IFD/ME, drivers, and board model strings untouched.

---

## ✨ Key Features

* **Bilingual Reference UI + SimSun 16px Font**: Concise Chinese left pane with `[Original English Name]` and `[本固件]` notes in help pane; **899 glyphs**, 0 missing.
* **E5 v3 All-Core Turbo + IA/CLR/SA Undervolt (`SnowMod-X99BIOS v5.5`)**: Built-in `A134C001 v5.5` + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch (`SmOcSnap` snapshot readable via `鸡血超频检测.bat`). Sweet-spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1` (`_DEF` keeps stock defaults). E5 v4 drop-in compatible.
* **Factory Native ReBAR Out-of-the-Box**: Keeps stock native `PciBus` ReBAR engine with `Above 4G` (`Setup[0x47]`) and `Re-Size BAR` (`Setup[0x48]`) enabled and `CSM` (`Setup[0x74]`) disabled — no `ReBarState.exe` needed.
* **Hidden Menus Unlocked & Stability Tuning**: Unlocks `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)` (`Memory Timings 0x0081` is natively open); disables C3/C6, PCIe ASPM/L1, and MemTest by default.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Do NOT cross-flash across `X99-P3` revisions!** Angxun ships incompatible chipsets under the same `X99-P3` name:
>    * **This directory is ONLY for `X99-P3 V1.6` (`$FID = X99P3010`, desktop 8-series PCH / ME 9.1, 2026-03-11)**.
>    * For `V5.23` (C612/X99 server PCH with SPS), use [`Angxun-X99-P3-V5.23`](../Angxun-X99-P3-V5.23/README_EN.md).
>    * For `V9.01` (desktop 8-series PCH / ME 9.1), use [`Angxun-X99-P3-V9.01`](../Angxun-X99-P3-V9.01/README_EN.md).
>    * Do NOT cross-flash onto `V1.2/V1.4/V1.5/V1.61/V1.62`, `V9.02`, or `P32/P33/P3X` (**instant black screen**).
> 2. **Untested Notice**: **⚠️ Not yet hardware-tested** (passed `x99_rom_inspect.py verify`, `x99_bios_localize.py verify`, `audit-ffs`, and `UEFIExtract` with 0 BIOS-region warnings). Keep a backup and consider having an SPI programmer ready.
> 3. **Pick the right variant**: `[1]` Sweet-Spot (`AXP3V16ZH_8M.bin`) for UEFI/GOP GPUs + GPT; `[2]` Stock-Defaults (`AXP3V16ZH_DEF_8M.bin`) for legacy/non-GOP GPUs or Legacy/MBR installs.
> 4. **Avoid garbled Chinese BIOS text**: Never enable `Above 4G Decoding` while `CSM → Video = Legacy`.
> 5. **Prefer 8MB BIOS-region flash**: Extract to a short ASCII path (e.g., `C:\AXP3V16\`) and run `一键刷写BIOS.bat` as Administrator.

---

## 🚀 Quick Flash & Recovery

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
2. Clear CMOS (or press `F3` → `F4` in BIOS).
3. Check turbo/ReBAR in CPU-Z/HWiNFO/GPU-Z; run `微码开关工具.bat` only if all-core turbo is not active.
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AXP3V16ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS region (`-bios` preferred) | `31fd796ba780b8a0de0c80316b6fb8b1` | `e2ab43aad5b77d3d1ca0267bf3aef0cf4f8aba02f87faa4f166c7a9aa802ef3e` |
| **`AXP3V16ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS region (legacy GPU safe) | `d9bb7ea5e1babbb4dffa44f0feed62d1` | `578e3a25140fbc3af86fbe1c7c0c559543b98319bbcbdd734ae2302432f4cc6b` |
| **`AXP3V16ZH.ROM`** | `16,777,216` | Modded 16MB full image (stock IFD/ME) | `06f3feaeb70a183b7356fe83631c3c66` | `b7e95a7f313ad628baa6a2881f462145030db2178ab6f6c7a8fd931c60e59f10` |
| **`AXP3V16ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (stock IFD/ME) | `8cf761a2a35b07b788cee7858c676069` | `fadf2744786b5fc8592ab88a123fc4bbaa866ac362c8d80edc725c35b36c6d9a` |
| [`bak/X99P3010.bin`](bak/X99P3010.bin) | `16,777,216` | Stock 16MB dump (`X99P3010`, 2026-03-11) | `69aa48296498739fc3e3a8ad5ac3e79b` | `cce5d169c9d3f17a3f3782ae04e0f3ff2f69639abf14d922cc04e7dbfba2dbf1` |

<details>
<summary>⚙️ Technical Summary</summary>

* Microcode `0x306F2:0x3D` removed; `0x0306F1 (0x80000013)`, `0x0406F0 (0x14)`, E5 v4 `0x0406F1 (0x0B000038)`, `MPDT`, and `FIT Type 0x01` preserved.
* `A134C001 v5.5` (`IntelSetup = 0x17CB`, diag `P316A134Dig`) + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch (`sigA`).
* In-place IFR unlocks (`0x168AC`, `0x388FE`, `0x3B6EC`); full 4-store sync (`NVRAM`/`9221315B`/`$SPF`/`IFR`) on `Setup = 0x7E` & `IntelSetup = 0x17CB`.
* Branding: `AMITSE` `SnowMod-X99BIOS` banner, `SnowModBrandDxe` (`SnowMod-AXP3V16-v5.5` / `12/23/2026`), static `492×400` Logo, `SimSun 16px` `899` glyphs (0 missing).
* Note: `UEFIExtract` reports 0 warnings in the BIOS region (`>=0x800000`); the 11 `FPT entry | Invalid` lines at `0x10D0–0x1210` are pre-existing in the untouched stock ME region.

</details>
