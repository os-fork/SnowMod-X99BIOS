# HUANANZHI X99-AD3 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

> **Supported Board**: HUANANZHI X99-AD3 (10-phase VRM edition, **V1 / V2 compatible**, 16 MB SPI Flash; **V3 / V4 require a dedicated build — do NOT cross-flash**)  
> **Verification Status**: ✅ Community-tested (real-hardware community feedback confirms OC/turbo unlock, native ReBAR, and manual memory timing tuning all work properly)  
> **Quick Entry**: [📦 Download Release Flash Kit (X99-AD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip) ｜ [中文说明](README.md)

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `AD3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `AD3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

Deeply customized from HUANANZHI's official **X99-AD3 V4.4 (2023-03-01)** stock image `AD3V44.bin` (`$FID = X9AD3008`). Integrates full-dynamic E5 v3 turbo unlock, independent IA/CLR undervolting, unlocked hidden overclocking and manual memory timing/voltage tuning menus, transplanted native Resizable BAR (linked directly to `大于 4G 地址解码` / `Above 4G Decoding`, no `ReBarState.exe` needed), and Chinese–English reference & annotation menus.

---

## ✨ What Does This Flash Bring?

- **E5 v3 All-Core Dynamic Turbo Unlock + Drop-In E5 v4 Compatibility**: Precisely cleans `0x306F2` microcode while preserving E5 v4 microcode and `MPDT`; supports menu-based multiplier capping and power-limit relaxation when unlocked, and automatically skips multiplier unlock on E5 v4 CPUs.
- **2-Rail Independent Undervolting + Manual Memory Timing & Voltage Tuning**: Supports independent Core (IA) and Ring/Cache (CLR) negative voltage offsets (`20–110 mV`, `5 mV` steps), and adds the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`)** menu under `内存配置` (`Memory Configuration`) (set `DIMM 配置文件` / `DIMM profile` to `手动` / `Manual` inside to tune Command Rate, primary/secondary timings, and DRAM voltage).
- **Transplanted Native Resizable BAR (Single-Switch Linked, No `ReBarState.exe`)**: Bound directly to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default, CSM disabled by default), enabling ReBAR automatically after clearing CMOS — **having no separate ReBAR option in the BIOS menu is expected by design**.
- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Built-in `SimSun 16px` font with 0 missing glyphs across the entire firmware.
- **Win10/11 Microcode Safe Bypass**: Includes `微码开关工具.bat`, using a Microsoft official signature replacement scheme to avoid Win10/11 microcode-deletion BSOD Automatic Repair loops.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Strictly No Cross-Hardware-Revision Flashing**: This firmware is ONLY for HUANANZHI **X99-AD3 (10-phase VRM edition, V1 / V2 compatible**, 16 MB SPI Flash); **V3 / V4 require their dedicated build — do NOT force-flash this image!** While this build has community real-hardware confirmation (turbo unlock, native ReBAR, and memory timing tuning all verified), always confirm your hardware revision and keep your stock backup before flashing.
> 2. **Choose Correctly Between `[1]` Sweet-Spot Default Edition and `[2]` Stock-Defaults Edition (`_DEF`)**:
>    - **`[1]` Sweet-Spot Default Edition** (`AD3ZH_8M.bin` / `AD3ZH.ROM`, top choice for most users): Enables the master turbo switch, Package C2 limit (C3/C6 off), pure UEFI (CSM off), and native ReBAR (via `Above 4G`) by default — ideal for mainstream UEFI GOP GPUs from the past decade.
>    - **`[2]` Stock-Defaults Edition** (`AD3ZH_DEF_8M.bin` / `AD3ZH_DEF.ROM`, for legacy / non-GOP display-only GPUs): Keeps 100% of modded features while restoring factory default settings (**CSM enabled, Above 4G/ReBAR disabled by default**) to prevent black screens on older GPUs.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: Back Up & Flash Firmware

1. **Windows (8MB-Only Recommended)**: Place `Huananzhi-X99-AD3` in a **short ASCII-only path** (e.g., `D:\X99AD3\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as administrator**, select `[1]` (Sweet-Spot edition) or `[2]` (Stock-Defaults edition), and press `Y` when FPT asks for confirmation.
   - The script automatically backs up the current 8MB BIOS to `本机备份/<run>-BIOS备份.bin`, flashes `AD3ZH_8M.bin` (or `_DEF_8M.bin`), and performs read-back verification.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Parameters as Needed

1. After flashing, reboot and clear CMOS — or enter BIOS, press **`F3`** to load Optimized Defaults, and press **`F4`** to save and reboot.
2. At this point, the master turbo switch, native Resizable BAR (enabled with `Above 4G Decoding`), pure UEFI, C0/C1 package limit, and ASPM optimizations are active, starting safely at `0 mV` default voltage offset. To tune voltages or cap multipliers further, go to **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** using the table below:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or manual cap | `0` automatically unlocks max all-core turbo; set a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **Always verify the voltage sign: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative undervolt)!**  
> If `偏移符号` (`Offset Prefix`) is set to `[+]` (positive), the engine does not take effect; supported range is `20–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify ReBAR

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build transplants native `PciBus` Resizable BAR bound directly to `大于 4G 地址解码` (`Above 4G Decoding`, enabled by default). **No need to run `ReBarState.exe`** — reboot into Windows and verify `Resizable BAR` shows `Enabled` in **GPU-Z**.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`AD3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`AD3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`AD3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: Why is there no standalone `Re-Size BAR` option below "Above 4G Decoding" in the BIOS menu?**  
A: This is **expected by design**, not an omission! The HUANANZHI X99-AD3 stock base menu structure has no reserved standalone ReBAR control, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), `SR-IOV 虚拟化支持` (`SR-IOV Support`) follows immediately below `大于 4G 地址解码` (`Above 4G Decoding`). This firmware binds native ReBAR directly to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default, also noted in the right-hand help pane): keeping it enabled turns ReBAR on automatically; if a specific legacy device needs ReBAR disabled, simply set `大于 4G 地址解码` (`Above 4G Decoding`) to `禁用` (`Disabled`).

**Q: Black screen, cannot enter BIOS, or no display on an older GPU after flashing?**  
A: The Sweet-Spot edition disables CSM by default (pure UEFI). If you use an older GPU without UEFI GOP support, select `[2]` Stock-Defaults Edition (`AD3ZH_DEF_8M.bin`) in the flash script, or use a UEFI-capable GPU to enter BIOS and enable CSM.

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows. How do I troubleshoot?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is enabled and `CSM` is disabled in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the official factory base image?**  
A:
- **Restore pre-flash BIOS**: Open an Administrator terminal in the kit directory and run the following command to flash back the auto-generated 8MB backup:
  ```bat
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  ```
- **Restore official factory base image**: Copy the official factory 16MB image [`原厂底包/AD3V44.bin`](原厂底包/AD3V44.bin) from this directory to the current directory and run:
  ```bat
  fptw64.exe -f AD3V44.bin
  ```
- **Restore stock Windows microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) and press `R` for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the stock image **`AD3V44.bin`** inside HUANANZHI's official **X99-AD3 V4.4 (2023-03-01)** BIOS archive [`X99-AD3V4.423-03-01.rar`](https://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99-AD3V4.423-03-01.rar) (`$FID = X9AD3008`, SMBIOS `HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`, single-socket LGA2011-3 DDR3, 10-phase VRM edition, V1/V2 compatible) — all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph bitmap font, `$SPF` offset relocation, 4-store default sync, native `PciBus` relocation, and byte-for-byte factory IFD/ME verification completed:

1. **Full Preservation of Factory Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `AD3ZH.ROM` is byte-for-byte identical to official `AD3V44.bin`;
   - The upper 8 MB BIOS region completely preserves factory `DAF4BF89` static SMBIOS data (`HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`), boot Logo, `NCT5532D` SmartFan thermal control, NVMe stack, TPM 1.2/2.0, `RtkUndiDxe` (`32d4b2dd`) onboard Gigabit LAN, and factory audio/USB drivers.
2. **Chinese–English Reference & Annotation UI + Same-Lineage SimSun 16px Bitmap Font**
   - Fully localized the three core interactive modules `AMITSE` (`B1DA0ADF`, 161 entries), `Setup` (`899407D7`, 679 left-pane / 153 help entries), and `Platform` (`ABBCE13D`, 4,314 left-pane / 863 help entries), keeping the `x-UEFI-AMI` language package byte-for-byte intact; right-pane help pins `[Original English Name]` on line 1 and attaches `[本固件]` practical notes on OC, voltage, C-State, Above 4G/ReBAR, CSM, and ASPM options;
   - Preserves stock `AMITSE` executable code while embedding the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `814` wide, `917` glyphs total), verified with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` Full-Dynamic Menu-Linked Turbo Unlock & IA / CLR Independent Undervolt Engine**
   - Precisely matches this board's `Platform` `IntelSetup` struct (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644 / Prefix = 0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F / Prefix = 0x1681`, `CLR Min Ratio = 0x17A7`), injecting the `A134C001-0001-4C34-9A00-000000000001` dynamic DXE driver into `FV[1]`;
   - **Master Switch & Independent Tuning**: `超频功能总开关` (`OverClocking Feature`, `0x161E`) defaults to enabled (set to disabled to skip); issues IA Core and CLR Ring negative voltage offsets independently via `MSR 0x150` Plane 0 / Plane 2 (`20–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + Power-Limit Relaxation**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips multiplier unlock on E5 v4), relaxes default power limits when unlocked to `PL1 = 220 W / PL2 = 250 W`, and finally sets `MSR 0x194[20]` (`OC_LOCK`).
4. **All Hidden Overclocking & Memory Timing Menus Unlocked (`Platform` IFR)**
   - Removes `SUPPRESS_IF` restrictions for Xeon E5 CPUs on **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)** (`OverclockingSupport == 0 → 0xFF`), **`页面策略` (`Page Policy`, `0x007D`)**, **`内存训练` (`Memory Training`, `0x007E`)**, and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**;
   - Directly inserts the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** entry inside `内存配置` (`Memory Configuration`, `0x0004`), allowing manual adjustment of Command Rate (`1N/2N/3N`), primary timings (`tCL/tRCD/tRP/tRAS`), secondary timings, and DRAM voltage (after entering, change **`DIMM 配置文件`** / `DIMM profile` from `禁用` to `手动` to expose all timing and voltage items), and accurately shifts all `2,113` subsequent `Platform` IFR offsets inside `$SPF` (`fe612b72`) by `+15` bytes.
   - **`SnowMod-AD3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7A4F0` (`207106 → 207121`, `+15`) with exact LZMA uncompressed length.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   - Removes Haswell-EP **`0x000306F2 rev 0x3D`** (`0x8400` B) from the `FV[2]` microcode region `17088572` (`0xE91118`), shifts and aligns `0x000406F0` (`0xE99930`) and **`0x000406F1 rev 0x0B000038` (`0xEA1530`, Broadwell-EP E5 v4 production)**, updates `FIT[1..3]` (`0xD90000`), and **completely preserves the trailing `MPDT` structure (`0xEB1130`)** and `0x000306F1` microcode.
6. **Transplanted Native `PciBus` Resizable BAR Engine (Single-Switch Linked to `大于 4G 地址解码`, No `ReBarState.exe`)**
   - Transplanted the same-lineage native ReBAR `PciBus` (`3C1DE39F`) driver and relocated it to this board's `Setup` struct (`DataSize = 0x7D`, `Above 4G Decoding = Setup[0x48]`, with offsets `0x49..0x6A` aligned item-by-item);
   - Because stock `AD3V44.bin`'s menu structure reserves no separate `Re-Size BAR Support` slot, this firmware binds `Re-Size BAR Support` directly to **`大于 4G 地址解码` (`Setup[0x48]`)** — **no standalone ReBAR option appears below "Above 4G Decoding" in the BIOS menu (`SR-IOV 虚拟化支持` follows immediately); do not mistake this for a missing feature**;
   - `Above 4G Decoding` is enabled and `CSM` is disabled by default — **native Resizable BAR activates out of the box after clearing CMOS and shows `Resizable BAR: Enabled` in GPU-Z without running `ReBarState.exe`** (to disable ReBAR, set `大于 4G 地址解码` to `禁用`).
7. **4-Store Default Synchronization (`FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`Setup[0x0048] = 1`, enables native ReBAR), `CSM Support = Disabled` (`Setup[0x0074] = 0`), `ACPI Sleep State = Suspend Disabled` (`Setup[0x002A] = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1` (`0x006C = 0`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

> **`原厂底包/` Folder Note**: [`AD3V44.bin`](原厂底包/AD3V44.bin) inside `原厂底包/` is the official factory 16 MB base image for **HUANANZHI X99-AD3 (10-phase VRM V1/V2 compatible, V4.4 2023-03-01)** used as the foundation for this mod (also kept for first-8 MB consistency comparison and factory rollback).

```text
Huananzhi-X99-AD3/
├─ AD3ZH_8M.bin                      # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ AD3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ AD3ZH.ROM                         # 16MB full image (factory IFD/ME + modded BIOS region)
├─ AD3ZH_DEF.ROM                     # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat         # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
└─ 原厂底包/
   └─ AD3V44.bin                     # Official factory X99-AD3 V4.4 (2023-03-01, X9AD3008) 16MB base backup
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for `-bios` in Windows) | `062732689e45a45360eb501236a1138e` | `da7bf2bb20ce5a7f8cfc1f1eee32d573163a632bc8d66f6588ac3fea8d907ebb` |
| **`AD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `ce604670f5d55a90c8f16cf1b6cc5a73` | `058f4b99b5d7de5bd4797c7961ae667a908b1b65b562f1874a5e6d081d380d43` |
| **`AD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `06791ecab7962d6a3c14db81b619c51d` | `cb5134e88dcf96e31aac0c212b25807b5cc15b13162d8bde66e91b31745418bf` |
| **`AD3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `50411f1d395515a62a6f70bf847d4b49` | `6fe14ed256d12efa0f63e5625558720118ad6da80717365344c3e17dae8273b6` |
| [`原厂底包/AD3V44.bin`](原厂底包/AD3V44.bin) | `16,777,216` | Official factory 16MB base dump (`X9AD3008`, 2023-03-01) | `be755fc9775ca79f8f4ce800417c08f2` | `7df684454181f8fa439e59be0a57c95dc10f0fa78922988997c772cbab395fe6` |

</details>
