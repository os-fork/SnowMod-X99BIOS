# Angxun ANGXUN X99-P3 V9.01 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `AXP3V901ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `AXP3V901ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> [!CAUTION]
> **ANGXUN `X99-P3` has 10+ official revisions spanning incompatible chipsets (C612 server PCH with SPS vs. desktop 8-series PCH with ME 9.1). Cross-flashing causes an immediate black screen — ALWAYS check the exact revision silk-screened on your motherboard PCB before flashing!**
> * **This page is ONLY for `X99-P3 V9.01`** (desktop 8-series PCH / ME 9.1, `$FID = X99P3002`, DDR3).
> * Other supported revisions: [`V5.23` (C612/X99 server PCH with SPS, `X99P3005`)](../Angxun-X99-P3-V5.23/README_EN.md) ｜ [`V1.6` (desktop 8-series PCH / ME 9.1, `X99P3010`)](../Angxun-X99-P3-V1.6/README_EN.md).
> * **Do NOT flash unsupported revisions**: `V1.2/V1.4/V1.5/V1.61/V1.62`, `V9.02`, or `P32/P33/P3X`.

> **Supported Board**: Angxun ANGXUN X99-P3 V9.01 (LGA2011-3 DDR3, desktop 8-series PCH / ME 9.1, 16MB SPI chip, `$FID = X99P3002`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/X99-P3-V9.01-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from `X99P3002.bin` inside Angxun's official `X99-P3 (V9.01)` package `X99-P3V9.01_002_2025-11-19.rar` (`$FID = X99P3002`, SMBIOS `INTEL / X99-P3 / V9.01 / MB-202511192025`, 2025-11-19, desktop 8-series PCH / ME 9.1, `NCT5532D`), keeping factory IFD/ME, drivers, and board model strings untouched.

---

## ✨ Key Features

* **Bilingual Reference UI + SimSun 16px Font**: Concise Chinese left pane with `[Original English Name]` and `[本固件]` notes in help pane; **896 glyphs**, 0 missing.
* **E5 v3 All-Core Turbo + IA/CLR/SA Undervolt (`SnowMod-X99BIOS v5.5`)**: Built-in `A134C001 v5.5` + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch (`SmOcSnap` snapshot readable via `鸡血超频检测.bat`). Sweet-spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1` (`_DEF` keeps stock defaults). E5 v4 drop-in compatible.
* **Factory Native ReBAR Out-of-the-Box**: Keeps stock native `PciBus` ReBAR engine with `Above 4G` (`Setup[0x47]`) and `Re-Size BAR` (`Setup[0x48]`) enabled and `CSM` (`Setup[0x74]`) disabled — no `ReBarState.exe` needed.
* **Hidden Menus Unlocked & Stability Tuning**: Unlocks `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)` (`Memory Timings 0x0081` is natively open); disables C3/C6, PCIe ASPM/L1, and MemTest by default.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Do NOT cross-flash across `X99-P3` revisions!** Angxun ships incompatible chipsets under the same `X99-P3` name:
>    * **This directory is ONLY for `X99-P3 V9.01` (`$FID = X99P3002`, desktop 8-series PCH / ME 9.1, 2025-11-19)**.
>    * For `V5.23` (C612/X99 server PCH with SPS), use [`Angxun-X99-P3-V5.23`](../Angxun-X99-P3-V5.23/README_EN.md).
>    * For `V1.6` (desktop 8-series PCH / ME 9.1), use [`Angxun-X99-P3-V1.6`](../Angxun-X99-P3-V1.6/README_EN.md).
>    * Do NOT cross-flash onto `V1.2/V1.4/V1.5/V1.61/V1.62`, `V9.02`, or `P32/P33/P3X` (**instant black screen**).
> 2. **Untested Notice**: **⚠️ Not yet hardware-tested** (passed `x99_rom_inspect.py verify`, `x99_bios_localize.py verify`, `audit-ffs`, and `UEFIExtract` with **0 warnings**). Keep a backup and consider having an SPI programmer ready.
> 3. **Pick the right variant**: `[1]` Sweet-Spot (`AXP3V901ZH_8M.bin`) for UEFI/GOP GPUs + GPT; `[2]` Stock-Defaults (`AXP3V901ZH_DEF_8M.bin`) for legacy/non-GOP GPUs or Legacy/MBR installs.
> 4. **Avoid garbled Chinese BIOS text**: Never enable `Above 4G Decoding` while `CSM → Video = Legacy`.
> 5. **Prefer 8MB BIOS-region flash**: Extract to a short ASCII path (e.g., `C:\AXP3V901\`) and run `一键刷写BIOS.bat` as Administrator.

---

## 🚀 Quick Flash & Recovery

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
2. Clear CMOS (or press `F3` → `F4` in BIOS).
3. Check turbo/ReBAR in CPU-Z/HWiNFO/GPU-Z; run `微码开关工具.bat` only if all-core turbo is not active.
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AXP3V901ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS region (`-bios` preferred) | `cc7026829b45432382fc773f3551ea64` | `adbe4ae071497a82dafb3d39a5281d0db89d7fe8ead6b9c650eccbe0d2250078` |
| **`AXP3V901ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS region (legacy GPU safe) | `1a05daf317892810d04f9c3b0c908460` | `438008a182a95e27d7618373a7f3d99a39332da8d063e98a039525a65ad0ffc2` |
| **`AXP3V901ZH.ROM`** | `16,777,216` | Modded 16MB full image (stock IFD/ME) | `f62ba1d90d8d400d4d4d86a248eee833` | `acf5d07e41cdec639fa7e28f1444579e8aa10ae2be678510c4a9bbffa1e501f2` |
| **`AXP3V901ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (stock IFD/ME) | `8f5b80490aa685c88e4c69350641e4e4` | `7fd6fd0e6d211d17b040d74ba0aa0837cc4c0d4caf736fa77c342456077cc72a` |
| [`bak/X99P3002.bin`](bak/X99P3002.bin) | `16,777,216` | Stock 16MB dump (`X99P3002`, 2025-11-19) | `689760454b8bddf851d7c9690c1a4657` | `a3399bdac8f7e51119a25b7c662464a204228c30f94fefdf1f5fc5ee5a487d33` |

<details>
<summary>⚙️ Technical Summary</summary>

* Microcode `0x306F2:0x3D` removed; `0x0306F1 (0x80000013)`, `0x0406F0 (0x14)`, E5 v4 `0x0406F1 (0x0B000038)`, `MPDT`, and `FIT Type 0x01` preserved.
* `A134C001 v5.5` (`IntelSetup = 0x17CB`, diag `P390A134Dig`) + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch (`sigA`).
* In-place IFR unlocks (`0x1620C`, `0x37A0C`, `0x3A7FA`); full 4-store sync (`NVRAM`/`9221315B`/`$SPF`/`IFR`) on `Setup = 0x7D` & `IntelSetup = 0x17CB`.
* Branding: `AMITSE` `SnowMod-X99BIOS` banner, `SnowModBrandDxe` (`SnowMod-AXP3V901-v5.5` / `12/23/2026`), static `492×400` Logo, `SimSun 16px` `896` glyphs (0 missing).
* `UEFIExtract_win64.exe report`: **0 warnings** across the full 16MB image.

</details>
