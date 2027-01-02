# HUANANZHI X99-TF V1.0 (`G3X99016` Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TFV10ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `TFV10ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI `X99-TF V1.0` (`$FID = G3X99016`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `2021-10-01`, `NCT5532D`) ｜ **Verification Status**: ✅ Community-tested (official site check-in: E5-2696 v3 + 64GB Samsung DDR3 + RX 570 booted cleanly on `_DEF` edition)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the QQ-group HUANANZHI `X99-TF V1.0` live-extracted dump [`原厂底包/tfjix30.bin`](原厂底包/tfjix30.bin) (`$FID = G3X99016`, `2021-10-01`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `NCT5532D`). Completely strips the third-party `XFMod` (`98171327`) into clean `PAD` and repairs the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared to `0xFF`), adds `Form 0x0081` with `$SPF` sync, and ports native ReBAR `PciBus`, enables S3 resume recovery, and integrates v5.1 3-rail independent undervolting + all-core turbo.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting + S3 Resume (`v5.6`)**: Built-in `A134C001` v5.6 turbo/voltage engine (diagnostic variable `Sm17CBA134D`) plus the 32-bit XIP `A134S3Pei` S3 resume driver, supporting independent **Core (IA) / Ring-Cache (CLR) / Uncore System Agent (SA)** `[-]` negative offsets (`5–110 mV`), with power-limit and multiplier sync; the Sweet-Spot edition enables S3 resume by default (`Setup[0x0A]=2`), while `_DEF` restores stock defaults.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; builds a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box (No External Tool)**: Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0` (`Setup=0x53`, bound to `Above 4G Decoding = Setup[0x1E]`); the Sweet-Spot edition enables `Above 4G` and `ReBAR` and disables `CSM` by default — works after clearing CMOS, with **no need to run `ReBarState.exe`**.
- 🧹 **Base Sanitization & FIT Repair**: Cleanly strips the third-party `XFMod` (`98171327`) to `PAD` and repairs the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared `0xFF`); unlocks hidden overclocking / Page Policy / Memory Training / XE Ratio Limit menus, adds `Form 0x0081` (Memory Timings & Voltage Override), and synchronizes `$SPF` `IfrInfo` / `CONTROL_INFO` / `PageParentID`.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: Sweet-Spot syncs `CPU C2` package limit, disables `C3/C6` and PCIe ASPM/L1, and disables MemTest fast-boot memory check; also includes **`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`** Stock-Defaults companion edition (keeping stock defaults and CSM enabled) for **legacy / non-GOP GPUs**.
- 🧬 **Microcode Policy**: Stock `tfjix30.bin` already had `0x0306F2` removed; this build retains `0x0306F1`, `0x0406F0`, and E5 v4 `0x0406F1`, supporting both E5 v3 turbo unlock and E5 v4 drop-in.
- 🛡️ **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `微码开关工具.bat`, compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Strict Board Batch Verification (Never Cross-Flash)**: This firmware is **✅ community-tested** (official site check-in: E5-2696 v3 + 64GB Samsung DDR3 + RX 570 booted cleanly on `_DEF` edition; FV/FFS checksums, LZMA streams, font, `$SPF`/NVRAM defaults, `UEFIExtract`, and `audit-ffs` static audits passed). **Strictly for HUANANZHI `X99-TF V1.0` (`$FID = G3X99016`, non-C612 8-series desktop bridge `ME 9.1.40.1000`, DDR4/DDR3 (subject to actual DIMM slots))**; **NEVER cross-flash with `X99-TF V2.0` / `X99-TF V3.0` (`C612` chipset or different board revision)!** Always keep a stock backup first; if the board fails to POST or hangs, write back the full 16MB `.ROM` or your original backup with an SPI programmer (**never flash an `_8M.bin` file onto a 16MB chip with a programmer**).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    - Choose **`[1]` Sweet-Spot Default** (`TFV10ZH_8M.bin` / `TFV10ZH.ROM`): If your GPU supports pure UEFI/GOP and your OS drive is GPT, choose this for **native ReBAR and S3 resume enabled out of the box**.
>    - Choose **`[2]` Stock-Defaults Variant** (`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps all modded features while restoring defaults to stock (keeping stock CSM enabled and stock sleep settings) so **it safely POSTs without a black screen**; adjust settings in BIOS afterward.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\TFV10\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **power off and clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. Sweet-spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`** (`*_DEF` keeps `0 mV` stock). Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build integrates the ported native ReBAR `PciBus`, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`TFV10ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`TFV10ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`TFV10ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f <backup file generated by the script> -bios`.
* **Restore stock 16MB base**: Copy [`原厂底包/tfjix30.bin`](原厂底包/tfjix30.bin) to the current directory and run `fptw64.exe -f tfjix30.bin` in an elevated terminal (or write it via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized from the QQ-group HUANANZHI `X99-TF V1.0` live-extracted dump [`原厂底包/tfjix30.bin`](原厂底包/tfjix30.bin) (`$FID = G3X99016`, `2021-10-01`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `NCT5532D`) (all FV/FFS checksums, LZMA streams and inner section alignment, `UEFIExtract`, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, and `audit-ffs` static audits passed):

1. **Dump Sanitization, Broken FIT Repair & Branding**
   * Stock base is the 16MB full image `原厂底包/tfjix30.bin` (`$FID = G3X99016`, `2021-10-01`, `ME 9.1.40.1000`);
   * Cleanly stripped the third-party `XFMod` (`98171327`) into `PAD`; repaired the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared to `0xFF`);
   * Updated `AMITSE` top/bottom bars to `SnowMod-X99BIOS` (recalculated PE CheckSum) and injected `SnowModBrandDxe` (`SnowMod-TFV10-v5.5`) for branding and SMBIOS info (product `X99-TF V1.0 (SnowMod-X99BIOS)`, version `V1.0 / SnowMod-v5.1`).
2. **`A134C001` v5.6 + `A134S3Pei` S3 Resume + `IntelSetup` Adaptation**
   * Injected `A134C001` v5.6 targeting this board's `IntelSetup` (total length **`0x17CB`**, diagnostic variable `Sm17CBA134D`), supporting all-core turbo unlock and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`), with PL1/PL2 and PCU CSR power-limit synchronization;
   * Injected the 32-bit XIP `A134S3Pei` driver; the Sweet-Spot edition enables S3 resume (`Setup[0x0A]=2`), while `_DEF` restores stock defaults; `has_s3_option=true`.
3. **Ported Native ReBAR `PciBus` + `Form 0x0081` Unlock & `$SPF` Sync**
   * Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0` (`Setup=0x53`, bound to `Above 4G Decoding @ Setup[0x1E]`); all 4 default stores enabled `Above 4G` / `ReBAR`, disabled `CSM`, and unified OpROMs to UEFI — no `ReBarState.exe` needed after clearing CMOS;
   * Unlocked hidden overclocking / Page Policy / Memory Training / XE Ratio Limit menus; added `Form 0x0081` (Memory Timings & Voltage Override) and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`;
   * Synced all 4 default storages: `FV[0] StdDefaults`, `9221315B`, `$SPF`, and `Setup/Platform IFR`; Sweet-Spot syncs `CPU C2` limit, disables `C3/C6` and PCIe ASPM/L1, while `_DEF` restores stock defaults.
4. **Chinese–English Reference Menus & SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` menus while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; right-pane help keeps `[Original English Name]` on the first line plus `[本固件]` effective notes and `[Above 4G Decoding]` anti-garble warning;
   * Built a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch; verification results: `Modified FV[1] (0x880000..0xd90000): 206 FFS checksums & 197 LZMA streams OK`, `SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0`, 0 terminology blacklist hits, 100% format-specifier parity, and all non-target regions byte-identical to stock.
5. **Microcode Policy**
   * Stock `tfjix30.bin` already removed `0x0306F2`; this build retains `0x0306F1 (rev=0x80000013)`, `0x0406F0 (rev=0x14)`, and E5 v4 `0x0406F1 (rev=0xB000038)`, supporting both E5 v3 turbo unlock and E5 v4 drop-in.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Huananzhi-X99-TF-V1.0/
├─ TFV10ZH.ROM                            # 16MB full image (stock IFD/ME + modded BIOS region)
├─ TFV10ZH_8M.bin                         # Sweet-Spot 8MB BIOS-only region (leaves first-8MB IFD/ME untouched)
├─ TFV10ZH_DEF.ROM                        # Stock-Defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ TFV10ZH_DEF_8M.bin                     # Stock-Defaults 8MB BIOS-only region (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ 微码开关工具.bat              # Win10/11 Microsoft-signed microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # Chinese & English documentation
└─ 原厂底包/
   └─ tfjix30.bin                          # OEM stock 16MB base image ($FID = G3X99016, 2021-10-01)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TFV10ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only region (preferred for Windows `-bios`) | `df9a9b5bad940ea451eff22ef26128c6` | `9a303be9f6d86041f3d7a433ed601c4d321a9b1502a370e553876911c0154e77` |
| **`TFV10ZH_DEF_8M.bin`** | `8,388,608` | Stock-Defaults 8MB BIOS-only region (stock defaults, legacy/non-GOP GPU compatible) | `3afa8623e2498efc991d4dafb4435f40` | `d48604f004af380bb6545547044c50a55dcc47e45ba319a81b508ee95dff8fb8` |
| **`TFV10ZH.ROM`** | `16,777,216` | Modded 16MB full image (stock IFD/ME + modded BIOS region) | `ff3804f489198f5d4fa48a932ae212f2` | `2176e06057187a92e79502c6ca9c2253f0b04174c62571d577ac016b1dd21bdb` |
| **`TFV10ZH_DEF.ROM`** | `16,777,216` | Stock-Defaults 16MB full image (stock defaults, legacy GPU compatible) | `76bda6fbadbf014dd4762ea15965c671` | `b12b79d1a339119a5b64d774d7e73d2c304cb88275cbf7ff55d0e4a0d21240a8` |
| [`原厂底包/tfjix30.bin`](原厂底包/tfjix30.bin) | `16,777,216` | Stock 16MB base image (`$FID = G3X99016`, `2021-10-01`) | `9ABE039FA76410561C410122F502F2E4` | `BCBD7594CA66F4D18D26A1D2980F238ACAFEDB8E2ED646DCBAA0E5D2297EE7AC` |

</details>
