# TG-X99G581 (Custom BIOS — SnowMod-X99BIOS v5.6)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `G581ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `G581ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: TG-X99G581 (Single-Socket LGA2011-3, 16MB SPI Flash, Intel ME `9.1.30.1008`, `$FID = X99H8816`, `H6.1`, `2022-11-02`, Super-I/O `NCT5567D`) ｜ **Verification Status**: ⚠️ Untested on real hardware (static structure & checksum verification completed; awaiting real-hardware feedback)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TG-X99G581/TG-X99G581-flash-kit.zip) ｜ [中文说明](README.md)
>
> **Same-Base Dedup Compatibility (verified 2026-12-30)**: Byte-by-byte comparison confirms **`X99H671 DDR3 h81芯片组双通道4插槽原bios.rom`** (`16,777,216 B`, `MD5=7dc8ae36b8d6f56185307cc2f7d01fcd`, `SHA-256=71fdda0887369c9010618e56cffb39397c03fec62d50539d7b57a1802dec65ff`, `$FID = X99H8816`, `11/02/2022`, `ME 9.1.30.1008`) has **0-byte difference** across `IFD+ME`, `FV_MAIN`, `FIT`, `FV_BB`, and `StdDefaults` (`6,400 B`) — differing only in runtime NVRAM. **X99H671 DDR3 (H81 chipset, dual-channel 4-DIMM) uses this exact firmware; no duplicate board folder is needed.**

Deeply customized based on the stock dump [`G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) from GitHub Discussion #71 ([@cqwoo](https://github.com/snow930/SnowMod-X99BIOS/discussions/71), `G581H6.1.zip`) (`$FID = X99H8816`, version `H6.1`, `2022-11-02`, BIOS version string `X99KR002`, Intel ME `9.1.30.1008`, 16MB SPI), fully preserving the stock first 8MB IFD/ME (Intel ME `9.1.30.1008`), board model strings, and major stock hardware drivers. Built for **tool-free, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR provided by a `PciBus` transplanted from JGINYUE X99M-H D3 and linked to `Above 4G Decoding`.

**Version identifiers**: `SnowMod-X99BIOS v5.6` / brand tag `SnowMod-G581-v5.6` / release tag `TG-X99G581` / flash script prefix `G581` / diagnostic variable `G581A134Dig` / `IntelSetup = 0x17A4` / `Setup = 0x6C`.

> [!CAUTION]
> **⚠️ Shared `$FID = X99H8816` — NEVER cross-flash!** This firmware is ONLY for **TG-X99G581** (`H6.1` / `2022-11-02`, 16MB SPI, ME `9.1.30.1008`). `$FID = X99H8816` is also shared by **JGINYUE X99M-H D3**, **X99 TITANIUM D3 V1.21**, and **X99 TITANIUM D4 V1.21**, which have different board layouts, memory/VRM designs, and BIOS configurations. **NEVER flash this firmware onto those JGINYUE boards, and NEVER flash their shared-FID firmware onto TG-X99G581!** Verify the PCB silkscreen and keep a stock `G581H6.1_full.bin` backup before flashing; never cross-flash based on `$FID` alone.

> [!WARNING]
> **⚠️ Untested on real hardware**: This firmware has passed static structure and checksum verification (all `FV/FFS` checksums, `LZMA` round-trips, `SimSun 16px` font, v5.5 4-store defaults sync, byte-for-byte stock IFD/ME parity, and `audit-ffs` DXE audit), but it has **not yet been validated on a real TG-X99G581 board**. Always keep a full backup before your first flash and have an SPI programmer ready; if the board fails to POST or hangs, write the full 16MB `.ROM` or original backup back with an SPI programmer.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; built-in `SimSun 16px` bitmap font (`905` glyphs) with `0` missing glyphs across the entire firmware; `Quiet Boot` is enabled by default with the SnowMod adaptive boot logo.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting (`SnowMod v5.6`)**: No external EFI driver required — built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` anti-overwrite patch) plus the 32-bit XIP `A134S3Pei` v5.6 driver (S3 resume restoration; note that this board's stock `ACPI Sleep State` is locked to `Suspend Disabled`, so S3 is not actually selectable and the driver is kept for compatibility). Sweet-Spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `PL1/PL2 Auto = 1.2x/1.4x TDP`, `Package C State = C0/C1`; `_DEF` starts from stock `0 mV` / `[+]` / `Tau = 1s`; E5 v4 CPUs also work drop-in.
* **Transplanted Native ReBAR (Reuses `Above 4G Decoding`, Tool-Free)**: Integrates a native ReBAR `PciBus` from JGINYUE X99M-H D3, relocated via `capstone` disassembly (`+0x16` exact shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`). This board has no standalone ReBAR menu item; the Sweet-Spot build enables `Above 4G Decoding` and disables `CSM` by default, so ReBAR works immediately after clearing CMOS — **no need to run `ReBarState.exe`**.
* **`SnowMod-X99BIOS` Branding & Adaptive Logo**: `SnowModBrandDxe` v5.6 (`5A90D301`) updates SMBIOS Type 0/1/2 Version and the first Type 11 OEM string at `ReadyToBoot` (fully preserving stock Type 2 Manufacturer/Product); `SnowModGopLogoDxe` (`5A90D302`) provides a 4K/1080p-adaptive SnowMod boot logo and replaces the stock `7BB28B99` static logo; `AMITSE` top/bottom banners show `SnowMod-G581-v5.6`.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `OverClocking Feature`, `Page Policy`, `Memory Training`, and `XE Ratio Limit`; tunes C-States (Package `C0/C1`, C3/C6 reports disabled), disables PCH DMI ASPM / PCIe L1 substates and MemTest for fast boot; stock already exposes `Memory Timings & Voltage Override (Form 0x0081)`.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Microsoft-signed microcode bypass script, fully compatible with Windows 10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice (Never Cross-Flash)**: This firmware is **strictly for TG-X99G581 (`H6.1` / `2022-11-02`, 16MB SPI, ME `9.1.30.1008`, `$FID = X99H8816`)**; **NEVER flash onto JGINYUE X99M-H D3, X99 TITANIUM D3 V1.21, or X99 TITANIUM D4 V1.21 that share `$FID = X99H8816`, nor onto any other X99 model!** This firmware is **⚠️ untested on real hardware**; keep a full backup and have an SPI programmer ready before your first flash. If a board fails to POST or hangs, use an SPI programmer to write back the full 16MB `.ROM` or original backup (never write an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default** (`G581ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`G581ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\G581\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\G581\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
   * **Note**: The Sweet-Spot `CSM Support = Disabled` default is written into NVRAM `FV[0] StdDefaults` (`Setup[0x5F]=0`); the `Setup` base defaults in `9221315B`/`$SPF` remain stock. If you press `F3` and enter `CSM Configuration`, verify `CSM 兼容支持` is `Disabled`, `大于 4G 地址解码` is `Enabled`, and `Video` is `UEFI` before pressing `F4`. If unsure, power off and clear CMOS instead.
2. Sweet-Spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `PL1/PL2 Auto = 1.2x/1.4x TDP`, `C0/C1`** (`*_DEF` starts from stock `0 mV` / `[+]` / `Tau = 1s`). Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `30` / **`[-]`** (Sweet-Spot default); try `50` ~ `65` / **`[-]`** | Sweet-Spot defaults to Core `-30 mV`; start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `20` / **`[-]`** (Sweet-Spot default); try `35` ~ `45` / **`[-]`** | Sweet-Spot defaults to CLR `-20 mV`; with large RAM, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `0` (Auto) or `28` / `29` | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` / **`[-]`** (Sweet-Spot default); try `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1` / `Disabled` / `Disabled`, default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `CPU 封装 RAPL 配置 → 长期功耗限制手动指定 / 长期功耗限制 (PL1) / 长期功耗时间窗口 / 短期功耗限制 (PL2)` | `启用` / `0 (Auto)` / `56` / `0 (Auto)` (Sweet-Spot default) | With `0 = Auto`, `A134C001` writes PL1/PL2 at `1.2x / 1.4x` factory fused TDP; `Tau` extends sustained heavy-load window |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign)!** Sweet-Spot builds pre-set `[-]`; the `_DEF` Stock-Defaults build keeps the stock `[+]`, so change it to `[-]` manually if you want negative offsets. Never leave `[+]` when you intend to undervolt (the engine safely ignores positive offsets); `A134C001` v5.6 retains the OC Mailbox overflow guard `<= 1000 mV` (locked-multiplier E5-26xx v3 supports only `[-]`; unlocked XE / 16xx v3 also supports `[+]` and fixed-voltage Override).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **Sweet-Spot** defaults to `Long Pwr Limit Ovrd (PL1 Ovrd) = Enabled`, `Long Dur Pwr Limit (PL1) / Short Dur Pwr Limit (PL2) = Auto` (**`1.2x / 1.4x`** factory fused TDP), `Long Dur Time Window (PL1 Tau) = 56s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`_DEF` does not preset any negative voltage and keeps stock `0 mV` / `[+]` / `Tau = 1s`**, but it still includes the v5.5 engine, and this board's stock NVRAM `StdDefaults` already has `Long Pwr Limit Ovrd = Enabled`, so PL1/PL2 still follow the current Auto policy. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, set `PL1 Tau` back to `1 s` / disable `Long Pwr Limit Ovrd`, and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the transplanted native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`G581ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`G581ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`G581ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`G581ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why is there no standalone `Re-Size BAR` option under `大于 4G 地址解码` in the BIOS menu?**  
A: This is **by design**, not an omission! The stock menu structure has no separate ReBAR control. The transplanted native ReBAR `PciBus` (from JGINYUE X99M-H D3) is bound directly to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default on the Sweet-Spot build; the right-pane help also explains this). Keep it `Enabled` to enable ReBAR; set it to `Disabled` to disable ReBAR.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing (and confirm `CSM 兼容支持 = Disabled`);
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: Why is there no S3 sleep option in BIOS?**  
A: The stock `ACPI Sleep State` is locked to `Suspend Disabled` (gated `Setup[0x0A]` with range `0–0`). Although `A134S3Pei` v5.6 is included for compatibility, S3 is not selectable on this board; this is a stock limitation.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB image**: Copy [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) to the current directory and run `fptw64.exe -f G581H6.1_full.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock dump [`G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) from GitHub Discussion #71 ([@cqwoo](https://github.com/snow930/SnowMod-X99BIOS/discussions/71), `G581H6.1.zip`) (`$FID = X99H8816`, `H6.1`, `2022-11-02`, BIOS version string `X99KR002`, Intel ME `9.1.30.1008`, 16MB SPI, Super-I/O `NCT5567D`) (verified for all `FV/FFS` checksums, `LZMA` headers & inner 4-byte section alignment, `UEFIExtract` 0 warnings, `SimSun 16px` zero-missing-glyph bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS / Logo)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME `9.1.30.1008`) of both `G581ZH.ROM` and `G581ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` / `SnowMod-G581-v5.6` (preserving `%04x` / `%x.%02x.%04x`, syncing `DataDirectory[2].Size`, and recalculating PE CheckSum);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) v5.5 updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-G581-v5.6` / `01/01/2027`), Type 1, Type 2 Version (`H6.1 / SnowMod-v5.5`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model**;
   * `SnowModGopLogoDxe` (`5A90D302`) renders a 4K/1080p-adaptive SnowMod boot logo (`EFI_OEM_BADGING_PROTOCOL`, `Attribute = 8`, Windows BGRT compliant) and replaces the stock `7BB28B99` static `Logo.bmp` in-place with an `FFS_PAD`.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` while keeping `x-UEFI-AMI` language packages byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and the `[Above 4G Decoding]` anti-garble warning;
   * Built a **905-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs**;
   * `Quiet Boot` enabled by default: a Type-A patch sets the `Setup` IFR `Quiet Boot` explicit `DefaultId 0/1` to `1` and syncs `AMITSESetup[0x50]=1` in `FV[0]/FV[1]`.
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 + 3-Site `PpmInitialize` Patch**
   * Injected `A134C001` v5.6 (diagnostic variable `G581A134Dig`) tailored to `IntelSetup` (`0x17A4` bytes: `OverClocking Feature = 0x15F8`, `Overclocking Lock = 0x13B6`, `PL1 Ovrd = 0x1391`, `PL1 = 0x138F`, `PL1 Tau = 0x1392`, `PL2 En/Val = 0x1395/0x1396`, `Core Max OC Ratio = 0x161A`, `Core Voltage Offset/Prefix = 0x161E/0x1620`, `CLR Max OC Ratio = 0x1655`, `CLR Min Ratio = 0x1780`, `CLR Voltage Offset/Prefix = 0x1659/0x165B`, `Uncore (SA) Voltage Offset/Prefix = 0x165E/0x1660`, `SVID Support/Voltage = 0x1667/0x1668`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` v5.6 (`0xE994F0`) into `FV[3]` (`FV_BOOT`) free `PAD` for full S3 resume state restoration; note that the stock `ACPI Sleep State` is locked to `Suspend Disabled`, so S3 is not selectable;
   * Applied the 3-site anti-overwrite patch to `PpmInitialize (3FFCAE95)` (PE `15,008 B`) with recalculated PE OptionalHeader `CheckSum` and preserved outer DXE_DEPEX.
4. **Hidden OC Menu Unlock**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`; the stock `Memory Timings & Voltage Override (0x0081)` is already open, so no extra `EFI_IFR_REF` insertion is needed.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked Trailing `MPDT`)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from microcode region `17088572`, compacting forward to keep `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B00002E`**, keeping `MPDT` strictly locked at `ffs_end - 0x10` and updating `FIT` (vacated slot cleared to `0xFF`, all non-microcode `Type 0x02/0x07/0x08/0x0A` entries preserved).
6. **Native `PciBus` Resizable BAR Transplant (Path B: Linked to `Above 4G Decoding`)**
   * The stock `PciBus (3C1DE39F, PE 68,704 B)` has no native ReBAR branch (byte-identical to the stock JGINYUE X99M-H D3 `PciBus`);
   * Transplanted the JGINYUE X99M-H D3 `capstone`-relocated native ReBAR `PciBus` (PE `69,440 B`, `+0x16` exact shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`); the final `PciBus` PE is byte-identical to the JGINYUE X99M-H D3 modded `PciBus`, with policy-read offsets verified via `capstone`;
   * This board has no standalone ReBAR menu item; keeping `大于 4G 地址解码` enabled automatically enables ReBAR. After clearing CMOS, the Sweet-Spot build enables `Above 4G` and disables `CSM` by default — no `ReBarState.exe` needed.
7. **Default Storage Sync (v5.5 4-Store) + `_DEF` Stock-Defaults Companion**
   * **Setup base defaults**: `Above 4G Decoding = Enabled` (`Setup[0x34]=1`), `CSM Support = Disabled` (`Setup[0x5F]=0`), `Boot option filter = UEFI only` (`Setup[0x63]=2`), `Storage/Video/Other PCI OpROM = UEFI` (`Setup[0x65/0x66/0x67]=1`) are written into `FV[0] StdDefaults` and `Setup IFR` (the `CSM Support` IFR explicit default was not rewritten; see the note below); the `Setup` base defaults in `9221315B` and `$SPF` remain stock and were not rewritten;
   * **`IntelSetup` v5.5 4-store defaults** (`FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` including `ndef > 0` trailing `DefaultId=0/1`, and `Platform IFR`): `OverClocking Feature = Enabled` (`0x15F8=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13B6=1`), `CPU C State = Enable` (`0x69=1`), `Package C State limit = C0/C1` (`0x6C=0`), `CPU C3/C6 = Disable` (`0x6D/0x6E=0`), `PCH DMI ASPM = Disabled` (`0x1B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x281–0x288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `PL1 Ovrd = Enabled` (`0x1391=1`), `PL1/PL2 = Auto` (`0x138F/0x1396=0`), `PL1 Tau = 56s` (`0x1392=56`), `Core -30 mV` (`0x161E=30`, `0x1620=1`), `CLR -20 mV` (`0x1659=20`, `0x165B=1`), `SA 0 mV` (`0x165E=0`, `0x1660=1`);
   * **`Quiet Boot = Enabled`**: synced to `Setup IFR` (`DefaultId 0/1 = 1`) and `AMITSESetup[0x50]=1` in `FV[0]/FV[1]`;
   * **Note**: The `CSM Support` `Setup` IFR question carries `QuestionFlags=0x14`; the build tool updated `Setup[0x5F]=0` in `FV[0] StdDefaults`, but did not rewrite the IFR explicit `DefaultId=0` (still stock `1`), and the `Setup` base defaults in `9221315B`/`$SPF` remain stock. Therefore, **after clearing CMOS the default reads `FV[0] StdDefaults` (`CSM=0`, `Above 4G=1`)**; if you manually press **F3 (Load Optimized Defaults)**, please check `CSM 兼容支持`, `大于 4G 地址解码`, and `Video`, confirm `CSM=Disabled`, `Above 4G=Enabled`, `Video=UEFI`, and then press **F4** to save;
   * **`G581ZH_DEF_8M.bin` / `G581ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages above back to stock factory defaults (`Above 4G=0`, `CSM=1`, `Video=Legacy`, `0 mV`, `[+]`, stock `Tau=1s`, stock C-state/OC/memory-test settings; `Quiet Boot` remains enabled).

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
TG-X99G581/
├─ G581ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ G581ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ G581ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ G581ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat        # Windows 10/11 Microsoft-signed microcode bypass script
├─ G581ZH.ROM.report.txt / G581ZH_DEF.ROM.report.txt  # UEFIExtract structure reports (optional verification)
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md            # Chinese & English documentation
└─ 原厂底包/
   └─ G581H6.1_full.bin                # Stock 16MB base image ($FID = X99H8816, H6.1, 2022-11-02, ME 9.1.30.1008)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`G581ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `baadb3c5e5e028fd1b3e5c2b843b2f56` | `94d7d9b52d736a1dc21fa786e029802f876e565bd74687314c0dcaafc63c4b56` |
| **`G581ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `c99a954d59816049cf9f58b8a5c4c724` | `5aece2ac69a778400d4a68a9e3e6a1c4da3dd8fbf27d4477d1d56f6e77b77f0b` |
| **`G581ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `6e6f1687a18f67c9b5210a6ce17f51de` | `5dae6fbf9fc1f0efd38e03b69226351b35faf72bbb42f6224b8878519a979a75` |
| **`G581ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `7eef09eae510835a26e8f48c2b846f4c` | `c93a1f86688d734e9b3a350de08892a31dc4107e4ce7a86366107917e0139909` |
| [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) | `16,777,216` | Stock 16MB base image (`X99H8816`, `H6.1`, `2022-11-02`, ME `9.1.30.1008`) | `6d66012702817ec7ed176996bc370beb` | `77d254337ca046dbc20513954d9cdc1944baa74c61b48188e09634704d655b8b` |

</details>
