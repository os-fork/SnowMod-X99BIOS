# HSGM X99-PF7 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `PF7ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `PF7ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: HSGM (Huoshengeming) X99-PF7 (Single-Socket LGA2011-3, 16 MB SPI Flash, `$FID = G3X99911`)  
> **Verification Status**: ✅ Community-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit (X99-PF7-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the already-localized HSGM X99-PF7 firmware [`原厂底包/火神革命X99_PF7_ZH_16M.rom`](原厂底包/火神革命X99_PF7_ZH_16M.rom). **Eliminates the hassle of manually attaching external EFI turbo-unlock drivers** — once flashed, you can directly adjust Core/Cache undervolting and multiplier locks inside the localized BIOS UI, with both a **`ReBarDxe` edition** and a **tool-free Native ReBAR edition** available.

## ✨ What Does This Flash Bring?

- ⚡ **E5 v3 All-Core Turbo Unlock + Independent Core/Cache Undervolting**: Built-in `A134C001` full-dynamic turbo engine; no external EFI needed — tune Core (IA) and Ring/Cache (CLR) negative offsets and all-core multipliers directly in BIOS; also preserves E5 v4 microcode so v4 CPUs work as drop-in replacements.
- 🚀 **Dual ReBAR Editions (Including Tool-Free Native Edition)**: Offers both **`PF7ZH_NATIVE` Native Edition** (recommended, active out of the box after clearing CMOS with no extra tool required) and **`PF7ZH` ReBarDxe Edition** (run `ReBarState.exe` in Windows and enter `32` to enable).
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Directly unlocks the previously hidden `超频设置` (`OverClocking Feature`), `内存时序与电压手动调节` (`Memory Timings & Voltage Override`, Form `0x0081`), `页面策略 / 内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus for intuitive timing, voltage, and multiplier tuning.
- 🌐 **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Completely preserves the stock Chinese UI, boot Logo, and `HSGM` board branding with 0 missing glyphs across all characters.
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model**: Flashing carries risk! Confirm your board is **HSGM (Huoshengeming) X99-PF7 (16 MB SPI Flash)** and do not blind-flash across models. While this release has been community-verified on real hardware, still ensure stable power (UPS) and keep your backup file safe.
> 2. **Know How to Choose Among the Firmware Editions**: The flash script presents `[1]`–`[4]` (plus optional `[5]`/`[6]`):
>    - **`[3]` Native ReBAR Sweet-Spot Default Edition (`PF7ZH_NATIVE_8M.bin`, top recommendation for modern GPUs)**: Disables CSM by default, enables Above 4G and native ReBAR, taking effect right after clearing CMOS **without running `ReBarState.exe`**.
>    - **`[1]` ReBarDxe Sweet-Spot Default Edition (`PF7ZH_8M.bin`)**: Uses the `ReBarDxe` approach with CSM disabled by default; requires running `ReBarState.exe` once in Windows and entering `32` to enable ReBAR.
>    - **`[2]` / `[4]` Stock-Defaults Editions (`*_DEF_*`, legacy GPU compatible)**: Keeps all modded features and localized menus while restoring defaults to stock factory values (CSM enabled, Above 4G/ReBAR disabled), **specifically for legacy / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: After extracting, place the folder in a **short ASCII-only path** (e.g., `C:\PF7\`) and preferentially run **`一键刷写BIOS.bat`** to flash only the 8 MB BIOS region — preserving your board's factory IFD/ME and NIC MAC address with lowest risk.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click BIOS Flash

1. Extract the downloaded kit to a short ASCII-only path (e.g., `C:\PF7\`, never on a non-ASCII Desktop or long path with spaces).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Beginner Undervolt Guide

1. After flashing and rebooting, **power off, unplug AC power, and clear CMOS once** (or enter BIOS, load Optimized Defaults, and save & reboot) so the new firmware defaults take full effect.
2. At this point, the master turbo switch, relaxed power limits (default `PL1 = 220W / PL2 = 250W`), C2 droop protection, and ReBAR (Sweet-Spot editions) are active, starting safely at `0 mV` default undervolt.
3. To undervolt for lower temps or set custom multipliers, enter BIOS: **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)**:

| Setting (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Note |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, enabled by default) | Master gate for turbo unlock and voltage tuning; set to Disabled to turn everything off |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or target ratio | `0` automatically unlocks max all-core turbo; enter `12–45` manually to cap temps/noise |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` in `5 mV` steps (supports `-20 ~ -110 mV`) |
| `环形总线最大倍频` (`CLR Max OC Ratio`) | `0` (auto `30x`) or `28 / 29` | Stepping down 1–2 bins noticeably improves stability with large quad-channel RAM kits |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Do not undervolt cache too aggressively to avoid WHEA BSODs (supports `-20 ~ -110 mV`) |
| `封装 C 状态限制` / `CPU C6 报告` (`Package C State limit` / `CPU C6 report`) | `C2 状态` / `禁用` (`C2 state` / `Disable`, default) | Prevents black-screen reboots during idle or rapid load transitions under heavy undervolting |

> [!WARNING]
> **When undervolting, `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative)!** Choosing the wrong sign causes overvoltage or an ignored setting; test stability with stress tools (e.g., AIDA64 / Prime95 / R23) rather than dropping too low in one step.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify ReBAR

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. **Enabling ReBAR (depends on your choice in Step 1)**:
   - If you flashed **`PF7ZH_NATIVE_8M.bin` / `PF7ZH_NATIVE.ROM`** (options `[3]`/`[4]`, Native `PciBus` edition): **Do not run `ReBarState.exe`** — it takes effect directly after clearing CMOS (`PF7ZH_NATIVE_DEF*` requires manually enabling Above 4G and disabling CSM in BIOS).
   - If you flashed **`PF7ZH_8M.bin` / `PF7ZH.ROM`** (options `[1]`/`[2]`, `ReBarDxe` edition): Right-click **`ReBarState.exe`** → **Run as administrator**, enter **`32`**, and press Enter.
3. **Reboot** and open HWiNFO / CPU-Z / GPU-Z to confirm all-core turbo, IA/CLR negative offsets, and Resizable BAR are all active.

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`PF7ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`PF7ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`PF7ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: Fails to boot, hangs on POST, or black-screens so I cannot enter BIOS?**
- Most black screens occur because legacy GPUs do not support pure UEFI (no display output when CSM is disabled). First power off, remove the CMOS battery to clear CMOS; if still black, use a modern GOP-capable GPU or external programmer to flash **`[2]` / `[4]` Stock-Defaults Edition (`PF7ZH_DEF_8M.bin` / `PF7ZH_NATIVE_DEF_8M.bin`)**, which keeps CSM enabled by default for legacy GPU display out of the box.

**Q: GPU-Z still shows Resizable BAR as Disabled in Windows?**
- First verify `大于 4G 地址解码` (`Above 4G Decoding`) is enabled and `CSM 兼容支持` (`CSM Support`) is disabled in BIOS. If you flashed `PF7ZH_8M.bin` (option `[1]` `ReBarDxe` edition), clearing CMOS resets the state variable — run **`ReBarState.exe`** as Administrator again, enter **`32`**, and reboot (no need on the `PF7ZH_NATIVE_8M.bin` native edition).

**Q: How do I roll back to my pre-flash backup or the original base firmware?**
1. **Method 1 (recommended, restore pre-flash backup)**: In an Administrator terminal inside a short ASCII-only directory, restore the 8 MB backup automatically saved by the flash script:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
2. **Method 2 (flash back the original localized base)**: Copy [`原厂底包/火神革命X99_PF7_ZH_16M.rom`](原厂底包/火神革命X99_PF7_ZH_16M.rom) to the current ASCII-only directory, rename it to `PF7_ORIG.rom`, and run:
   `fptw64.exe -f PF7_ORIG.rom`
3. **Restore stock Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** for one-click lossless restoration of the stock Intel microcode.

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the already-localized firmware `火神革命X99_PF7_ZH_16M.rom` (SMBIOS ID `HSGM`, AMI Aptio V `5.11`, `$FID = G3X99911`, build date `06/28/2021`) following the [X99-TF V3.0 Mod](../Huananzhi-X99-TF-V3.0/README.md) architecture.

1. **Zero Changes to Factory Hardware Regions + Full Preservation of Base Chinese UI & Bitmap Font**:
   - The first 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `PF7ZH.ROM` is byte-for-byte identical to the base `火神革命X99_PF7_ZH_16M.rom`;
   - Completely preserves base `DAF4BF89` SMBIOS (`HSGM`), boot Logo, and `AMITSE` 16px bitmap font (`905` glyphs), adding `[本固件]` effective-range notes to right-pane help on key OC/voltage/C-State/ReBAR items (verified **0 missing glyphs** across all characters);
   - Cleaned dirty NVRAM leftover from the original live dump (such as foreign-machine `MemoryConfig0..A` memory training data and `Boot0000..0004` boot entries), resetting `FV[0]` to clean factory `StdDefaults` and clearing `FV[1]` to avoid memory training conflicts when flashed onto other boards.
2. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**:
   - Removed only `0x306F2` (Haswell-EP production `rev 0x3D`) from the `FV_BB` microcode container (`17088572`) and FIT table (`0xFFD90000`), ensuring Haswell-EP boots with `MSR 0x8B = 0`;
   - Completely preserves `0x306F1` (`rev 0x80000013`), `0x406F0` (`rev 0x14`), **`0x406F1` (`rev 0x0B000038`, Broadwell-EP E5 v4 production)**, and the trailing `MPDT` table for drop-in E5 v4 CPU support.
3. **`A134C001` Full-Dynamic Menu-Linked Turbo Unlock & IA/CLR Independent Undervolt Engine**:
   - Item-by-item verification confirmed PF7's `IntelSetup` struct (`GUID = EC87D643-EBA4-4BB5-A1E5-3F3E36B20DA9`, `DataSize = 0x17CB`) and all 9 key field offsets match X99-TF V3.0 identically (`OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, enabled by default); setting it to `禁用` (`Disabled`) bypasses all voltage and turbo modifications;
   - **IA / CLR Independent Undervolt**: Dynamically reads Core/Ring offset settings and writes `MSR 0x150` Plane 0 / Plane 2 independently (supports `-20 ~ -110 mV`, `5 mV` steps, `0 mV` default for zero risk);
   - **SDM Standard Hardware Check**: Strictly executes `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` and unlocks all-core turbo only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on microcode-loaded CPUs such as E5 v4;
   - **All-Core Multiplier & Ring/Uncore Dynamic Linking**: `核心最大超频倍频` (`Core Max OC Ratio`) defaults to `0` to unlock to the fused max single-core turbo automatically, or accepts `12–45` for manual capping broadcast to `MSR 0x1AD / 0x1AE / 0x1AF`; `CLR Max/Min Ratio` dynamically writes `MSR 0x620`;
   - **Smart Power-Limit Relaxation (`MSR 0x610`)**: When unlocked, smoothly relaxes default TDP below the sweet-spot threshold up to `PL1 = 220W / PL2 = 250W`, while preserving higher user settings or active locks in `SOCKET RAPL Config`; finally sets `MSR 0x194` bit 20 (`OC_LOCK`).
4. **Hidden Overclocking & Memory Menu Unlocks (`Platform` IFR + `$SPF`)**:
   - Removes the `SUPPRESS_IF` restriction for non-K Xeon E5 CPUs on **`超频设置` (`OverClocking Feature`, Form `0x03F0`)** so Xeon CPUs can access core/ring multiplier and voltage menus directly;
   - Adds the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, Form `0x0081`)** submenu entry under `内存配置` (Form `0x0004`) and syncs the `$SPF` static menu cache (switch `DIMM profile` from `Disabled` to `MANUAL` to unlock timing & voltage controls);
   - Also removes hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`)**.
   - **Upgraded to `A134C001 v5.5` + `A134S3Pei v5.5` (2026-12-22)**: Brand version bumped to `SnowMod-PF7-v5.5` (`12/22/2026`), adding **direct `MSR 0x601` (PP0 ICC current limit) control**, **removing the `-110 mV` undervolt cap**, and **`XE OC bypass`** (`PL1/PL2` remain `Auto` by default for safety; manual up to `300W/350W`).
   - **Factory `UncoreInitPeim` Command Timing `3N` Lock Fix (2026-12-22, Plan B)**: Stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`, ignoring BIOS Command Timing settings. All editions (`PF7ZH`, `PF7ZH_NATIVE`, and `_DEF`) are now patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N`, while manual `1N / 2N / 3N` genuinely takes effect**.
5. **Resizable BAR Support (Dual Editions Available)**:
   - **`PF7ZH.ROM` / `PF7ZH_8M.bin` (`ReBarDxe` + `ReBarState.exe` Edition)**: Preserves stock `PciBus` and injects `ReBarDxe` (`A8EE1777-A4F5-4345-9DA4-13742084D31E`); run the bundled `ReBarState.exe` in Windows and enter `32` to enable ReBAR;
   - **`PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin` (New: Native `PciBus` Edition)**: Removes `ReBarDxe`, transplants the same-lineage native ReBAR `PciBus` (`3C1DE39F`), and binds ReBAR to `大于 4G 地址解码` (`Above 4G Decoding`, `Setup[0x1E]`), enabled by default with `CSM` disabled — **active out of the box after clearing CMOS without running `ReBarState.exe`**.
6. **4-Store Out-of-the-Box Default Synchronization** (`FV[0]` factory NVRAM, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `超频功能总开关 (OverClocking Feature) = 启用` (`IntelSetup+0x161E = 1`, `0 mV` default undervolt for zero risk)
   - `超频锁定 (Overclocking Lock) = 禁用` (`IntelSetup+0x13DC = 1`)
   - `CPU C 状态 (CPU C State) = 启用` (`IntelSetup+0x0069 = 1`)
   - `封装 C 状态限制 (Package C State limit) = C2 状态` (`IntelSetup+0x006C = 1`)
   - `CPU C3 报告 / CPU C6 报告 = 禁用` (`IntelSetup+0x006D = 0`, `0x006E = 0`)
   - `大于 4G 地址解码 (Above 4G Decoding) = 启用` (`Setup+0x001E = 1`)
   - `CSM 兼容支持 (CSM Support) = 禁用` (`Setup+0x004A = 0`)
   - `ACPI 睡眠状态 (ACPI Sleep State / S3) = 禁用挂起` (`Setup+0x000A = 0`, prevents S3 wake from losing MSR state)
   - **Stock-Defaults Editions (`*_DEF_*`)**: Preserve all modded features while restoring all 4 default stores to factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.).
7. **Windows 10/11 Microsoft-Signed Microcode Safe Bypass (`微码开关工具.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (dual backup and `TrustedInstaller` ACL restoration), avoiding Automatic Repair loops caused by deleting or renaming the microcode DLL directly.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
HSGM-X99-PF7/
├─ PF7ZH_8M.bin                    # 8MB BIOS region image (ReBarDxe edition, requires ReBarState.exe)
├─ PF7ZH_DEF_8M.bin                # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ PF7ZH.ROM                       # 16MB full image (ReBarDxe edition, factory IFD/ME + modded BIOS region)
├─ PF7ZH_DEF.ROM                   # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ PF7ZH_NATIVE_8M.bin             # 8MB BIOS region image (New: transplanted native PciBus ReBAR bound to Above 4G, no ReBarState.exe)
├─ PF7ZH_NATIVE_DEF_8M.bin         # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ PF7ZH_NATIVE.ROM                # 16MB full image (New: transplanted native PciBus ReBAR, factory IFD/ME + modded BIOS region)
├─ PF7ZH_NATIVE_DEF.ROM            # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ ReBarState.exe                  # ReBAR enable utility (only needed for PF7ZH edition, not PF7ZH_NATIVE)
├─ 微码开关工具.bat       # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                       # Chinese documentation
└─ 原厂底包/
   └─ 火神革命X99_PF7_ZH_16M.rom   # Original already-localized PF7 base backup
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`PF7ZH_8M.bin`** | 8,388,608 | `6591fb3111edc5af3dd0a05c439c615d` | `8b08b13ab022680136c1d1da5348da7b0243ba64d04656710f7de6f40f652be0` |
| **`PF7ZH_DEF_8M.bin`** | 8,388,608 | `7228896a12e990b5a0aabdc3426ce071` | `2b7c453ae483229eca54e23aded051f5b83f3f20c6fa2a86acdf12a5dee3a296` |
| **`PF7ZH.ROM`** | 16,777,216 | `d62c5de2597122706897c75e65dffd4a` | `1430328a62ada3e2d70a6603e44db86e57a8f010a6958933bc0f7396664d4da3` |
| **`PF7ZH_DEF.ROM`** | 16,777,216 | `2d548cf42b17c26601b4be65d811775b` | `635f66262fa1461ec54e6d9e3340e1712de5670c587cbac73fda8c3d866fe022` |
| **`PF7ZH_NATIVE_8M.bin`** | 8,388,608 | `4c2030e08e2358f1d9ec0e5f6d86f0d3` | `6672df6acdf256fc41e5fee07447240b4b2eae72761fb4f8af989d52f148b956` |
| **`PF7ZH_NATIVE_DEF_8M.bin`** | 8,388,608 | `95232669fda1173d69117dc0db5d7cc6` | `cd967872ebe06dd120a91c5230bbb40b808016340181cd4462783791d3161d67` |
| **`PF7ZH_NATIVE.ROM`** | 16,777,216 | `484a6fddf763e1aeb4296527a2583a97` | `38aff17056f744728a45a8ecd3bd86da1778d47f9987c1734604575a227cdee7` |
| **`PF7ZH_NATIVE_DEF.ROM`** | 16,777,216 | `bc48eacf8d4fa90cfc36bb104d6c0404` | `91fae08df2e35b195a131dbe5d7fbf7165eb9ccb0d3d8f5a77b55aa7b711ae6c` |
| [`原厂底包/火神革命X99_PF7_ZH_16M.rom`](原厂底包/火神革命X99_PF7_ZH_16M.rom) | 16,777,216 | `fbf57795d7b1e7a485ce62be4cd17007` | `632fbe04aaaee3c679e19e4b0da9de357d9815eabd9b415d9743d0c9853cf888` |

</details>
