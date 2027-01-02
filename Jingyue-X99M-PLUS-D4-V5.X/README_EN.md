# JGINYUE X99M-PLUS D4 V5.X (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99MZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99MZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99M-PLUS D4 V5.X (`$FID = X9MP2014`, 2024-06-14 package, Single-Socket LGA2011-3 DDR4, 16 MB SPI Flash)
>
> **Verification Status**: `⚠️ Untested on real hardware` (all FV/FFS checksums, HII/IFR structures, zero-missing-glyph bitmap font, and 4-store defaults sync fully verified, awaiting real-hardware power-on feedback)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-PLUS-D4-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **2024-06-14 X99M PLUS D4 V5.X stock base image** [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Frees you from the fixed `-30 mV` non-tunable limitation of the official turbo package—tune 3-rail Core, Cache, and SA negative voltage offsets, ratios, and power limits directly inside the Chinese BIOS menu, with native Resizable BAR included.

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Replaces the official fixed `-30 mV` static driver `Ser8989_DXETurboHack` with the `A134C001` v5.6 dynamic engine (keeping stock `PpmInitialize` untouched), allowing independent negative voltage offsets (`5–110 mV`, starting safely at `0 mV`) for **IA (CPU Core)**, **CLR (Ring/Cache)**, and **SA (Uncore/System Agent)** right inside the menu while synchronizing IFR PL1/PL2 and PCU CSR power limits; automatically skips ratio unlocking while retaining undervolting support when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; preserves the `F3 / F4` hotkey scheme and embeds a `SimSun 16px` bitmap font (0 missing glyphs across the entire firmware).
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively includes a Resizable BAR engine. This build enables `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) and disables `CSM 兼容支持` (`CSM Support`) by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
- **Hidden Menus Unlocked + Stability Defaults Tuned**: Unlocks hidden `超频设置` (`OverClocking Feature`), `页面策略 / 内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus; enables Package `C2` state and disables `C3/C6`, S3 sleep, and redundant PCIe ASPM/L1 power saving by default to reduce light-load idle freezes and voltage-droop risks under heavy undervolting.
- **Stock Low-Level Base Preserved + Win10/11 Anti-BSOD Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official release, preserving SmartFan control, the NVMe/TPM stack, and stock drivers; includes `微码开关工具.bat` for safe one-click OS microcode update bypass.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **This release is currently `⚠️ Untested on real hardware`**: Double-check that your board is **JGINYUE X99M-PLUS D4 V5.X** (Single-Socket LGA2011-3, DDR4, 16 MB SPI Flash) before flashing; never cross-flash across models, and keep a stock backup or SPI programmer ready.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus turbo efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `X99MZH_DEF_8M.bin` / `X99MZH_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`一键刷写BIOS.bat`](一键刷写BIOS.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with automatic backup and read-back verification; place the folder in a **short ASCII-only path** (e.g. `C:\X99M\`) and run as Administrator, and never cut power during flashing.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `C:\X99M\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script backs up `本机备份/<run>-BIOS备份.bin`, flashes `X99MZH_8M.bin`, and runs read-back comparison verification—press `Y` when FPT prompts.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS Method**: Copy to the root of a FreeDOS USB drive, boot into DOS, run [`X_DOS.bat`](X_DOS.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, power off, unplug AC, and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `Resizable BAR 支持` (`Re-Size BAR Support`), `CSM Disabled`, `Package C2 limit / C3 Disabled / C6 Disabled`, and `PCH DMI ASPM Disabled / PCIe L1 Disabled` are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress stability testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = Auto ceiling) | Stepping down 1–2 bins noticeably improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / CPU C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective—always verify the prefix is `[-]` when tuning Core or CLR voltage offsets.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Bypass & Verify ReBAR
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. After rebooting, confirm all-core turbo unlock, independent IA/CLR/SA undervolt, and Resizable BAR are all active in HWiNFO / CPU-Z / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`X99MZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`X99MZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`X99MZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Black screen / unable to enter OS after flashing, or older GPU shows no display?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and use a modern GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS, or re-run the flash script and choose **`[2]` Stock Default (`X99MZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `启用` (`Enabled`), and `CSM 兼容支持` (`CSM Support`) is `禁用` (`Disabled`).
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with updated drivers.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official stock base image**: Copy [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win10/11 stock microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) again and press `R` for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Stock Base + Full Preservation of Hardware Config & DMI/IFD/ME**
   - Source: <https://jginyue.com.cn/index/Article/show/cat_id/48/id/76>, stock base `JGINYUE_X99M.bin` inside the package, `$FID = X9MP2014`, SMBIOS `JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`, integrated with `JX_BIOS.bin`'s `0x306F2` microcode cleanup and FIT update, deeply customized following the [X99-TF V3.0 Mod](../Huananzhi-X99-TF-V3.0/README.md) architecture.
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `X99MZH.ROM` is byte-for-byte identical to the official `JGINYUE_X99M.bin`;
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`), `Logo.bmp`, NCT5532D SmartFan control, NVMe configuration stack, TPM 1.2/2.0 protocol stack, and all stock UEFI drivers, bundled with the original `fparts.txt` (`9,290` bytes) from JGINYUE's official package.
2. **Chinese–English Reference & Annotation Menu + Same-Origin 16px Bitmap Font**
   - Fully localized from stock English `AMITSE` (169 strings, preserving the `F3 / F4` hotkey system), `Setup` (993 strings), and `Platform` (5,722 strings), pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G, ReBAR, CSM, and PCIe ASPM/L1 options;
   - Embedded the same-origin `SimSun 16px` 1bpp bitmap font (`103` narrow + `811` wide, `914` glyphs total) while keeping stock `AMITSE` executable code untouched, verified to cover all `908` deduplicated characters across all 3 modules with **0 missing glyphs across the entire firmware**.
3. **`A134C001` v5.6 Dynamic Menu-Linked Turbo Unlock & 3-Rail IA/CLR/SA Undervolt Engine (Replacing Stock Fixed -30 mV Static Driver)**
   - Removed the fixed non-tunable `Ser8989_DXETurboHack` (`E7DF4CFA`) from the official turbo package and replaced it with the `A134C001` v5.6 dynamic engine (GUID `A134C001-0001-4C34-9A00-000000000001`, keeping stock `PpmInitialize` untouched) matched precisely to the X99M-PLUS D4 `IntelSetup` struct (`DataSize = 0x17CB`, `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F/0x1681`, `SA Voltage Offset = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, `0x161E`, enabled by default); setting it to `禁用` (`Disabled`) skips all voltage and turbo modifications in one click;
   - **3-Rail Independent Undervolt (IA / CLR / SA)**: Dynamically reads Core, Ring, and SA offset settings and independently writes `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probed via `0x80000310` before writing `0x80000311`; handles only `[-]` negative offsets `5–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Standard Hardware Self-Check**: Strictly follows `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; when swapped to an E5 v4 or microcode-loaded CPU, automatically skips ratio unlocking while retaining dynamic undervolting;
   - **All-Core & Ring Ratio Coupling + IFR PL1/PL2 & PCU CSR Power-Limit Sync (`MSR 0x610` + `0x0A0040E8/EC`)**: Automatically detects the silicon fused max single-core turbo ratio and max Ring ratio, supporting dynamic `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` control; reads IFR PL1/PL2 (`0`/disabled falls back to `205W / 230W`, clamped at `300W / 350W`) and writes both `MSR 0x610` and PCU CSR `0x0A0040E8/EC`, finally setting `MSR 0x194` bit 20 (`OC_LOCK`).
4. **Hidden OC & Memory Menus Unlocked (`Platform` IFR)**
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 non-K CPUs for **`超频设置` (`OverClocking Feature`, Form `0x03F0`)**, ensuring Xeon CPUs can directly enter Core/Ring ratio and voltage tuning menus;
   - Also removed hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`)**.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**
   - Synchronized the microcode and FIT table (`0xFFD90000`) cleanup scheme from official `JX_BIOS.bin`: **removed only `0x000306F2` rev `0x0000003D`** (Haswell-EP production microcode) from the `FV_BB` microcode region (`17088572`), fully preserving `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), and **`0x000406F1` rev `0x0B000038` (Broadwell-EP E5 v4 production microcode)**.
6. **Official Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**
   - Disassembly verified that stock `PciBus` (`3C1DE39F`) natively includes the PCIe Extended Capability `0x15` Resizable BAR engine (linked to `Setup[0x0047] Above 4G Decoding` and `Setup[0x0048] Re-Size BAR Support`);
   - `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are set to **`启用` (`Enabled`)** and `CSM 兼容支持` (`CSM Support`) to **`禁用` (`Disabled`)** by default—active out of the box after clearing CMOS, **no need to run `ReBarState.exe`**.
7. **Full 4-Location Out-of-the-Box Defaults Sync + PCIe Stability Tuning** (`FV_NVRAM (StdDefaults)`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1` (`0x006C = 0`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `Above 4G Decoding = Enabled` (`0x0047 = 1`), `Re-Size BAR Support = Enabled` (`0x0048 = 1`), `CSM Support = Disabled` (`0x0074 = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`)
   - `ACPI Sleep State (S3) = Disabled` (`0x002A = 0`), `MemTest = Disabled` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)
8. **Windows 10/11 Microsoft-Signed Microcode Safe Bypass (`微码开关工具.bat`)**
   - Uses Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` in-place to replace `mcupdate_GenuineIntel.dll` (with automatic dual backups and `TrustedInstaller` permission restoration), avoiding boot-repair loops caused by direct deletion or renaming.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D4-V5.X/
├─ X99MZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ X99MZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ X99MZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ X99MZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat           # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ 原厂底包/
   └─ JGINYUE_X99M.bin                 # Official JGINYUE stock X99M-PLUS D4 (2024-06-14 package) base backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`X99MZH_8M.bin`** | 8,388,608 | `24cd30c71ccf3aa5dce0979f20166251` | `83fe08530a494b19f5ba6317ba13f3db528e79fb15222ad88fc3cd7fd04951b2` |
| **`X99MZH_DEF_8M.bin`** | 8,388,608 | `52648767c89d57ac3a56d74012e50e7b` | `26560c2d8df39559b53a172ddc324a814b953270fc6f687929523bc9cc57b1bd` |
| **`X99MZH.ROM`** | 16,777,216 | `912cc1a9744e6c68a3cd0d14ddec80a0` | `8bfcb801ae606624ef2b5a4e55c2b8d20d497299f408615bca0e603d66da6586` |
| **`X99MZH_DEF.ROM`** | 16,777,216 | `eae437980f139049bb1874941e30ef2f` | `882d4f22b98a95e8aee1e2fcdfc4e321543de6433c6aa1b71974b6fff2690ce9` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | 16,777,216 | `79916934981eef6597807529f1531c5b` | `300f320a0422da118a3a4b888b9a0166465c3feab700b9b8c16a02ad31ec3526` |

</details>
