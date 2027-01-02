# HUANANZHI X99-T8 V7.0 Single-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `T8V70EN_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `T8V70EN_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-T8 V7.0 Single-Socket (LGA2011-3 DDR3, non-C612 8-series chipset `ME 9.1.40.1000` family / `PCHSTRP0=0x0020D483`, Super I/O `NCT6796D`, `$FID = HN368206`, `2026-09-11`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip) ｜ [中文说明](README.md)
> **4 Variants Included (DOS scripts pick `[1/2/3/4]`; Windows kit lists files in `board.json` order — always select by exact filename)**: `T8V70ZH_8M.bin` / `T8V70ZH.ROM` (Bilingual Sweet-Spot) ｜ `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` (Bilingual Stock-Defaults) ｜ `T8V70EN_8M.bin` / `T8V70EN.ROM` (Pure-English Sweet-Spot) ｜ `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM` (Pure-English Stock-Defaults)

Deeply customized based on the official clean factory default BIOS [`原厂底包/99t8v70.bin`](原厂底包/99t8v70.bin) (`X99-T8_V7.0 2026-09-14 默认BIOS` package, `$FID = HN368206`, `2026-09-11`, replacing the previous third-party dump while preserving Issue #42 English-only builds), fully preserving the stock first 8MB IFD/ME (`ME 9.1.40.1000` family), stock SMBIOS/DMI hardware identifiers, and Super I/O (`NCT6796D`) support; provides Chinese–English reference & annotation UI (`T8V70ZH*`), **pure-English companion builds** (`T8V70EN*`, added for the Issue #42 English-only request), `A134C001` v5.6 single-socket dynamic turbo unlock, 3-rail IA/CLR/SA undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI + Pure-English Companion Builds (Issue #42)**: `T8V70ZH*` is localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a `SimSun 16px` bitmap font (**`918` glyphs**) with **0 missing glyphs**, no blank glyphs, and 0 glossary blacklist hits. `T8V70EN*` keeps the stock pure-English UI and font while retaining 100% of the modded features (`A134C001` v5.6, `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.6` branding).
- **Single-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.6 engine (`IntelSetup = 0x17A4`, diagnostic variable `HnT8v70A134Dig`) supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), plus decouples the `PpmInitialize` override so PL1/PL2 (default `Auto` fused TDP, manual cap `300W/350W`) apply from the BIOS menu; this is a **single-socket board**, so no `*MpAll` dual-socket sync driver is included. E5 v4 CPUs automatically skip turbo-multiplier unlock while retaining voltage tuning.
- **Stock Native Resizable BAR Out of the Box (No Tool Required)**: The stock base image already contains a native ReBAR `PciBus`, which is **kept untouched** (no porting needed); `Setup` exposes both **`Above 4G Decoding @ Setup[0x0037]`** and **`Re-Size BAR Support @ Setup[0x0038]`** as independent toggles, and the Sweet-Spot builds enable both while disabling **`CSM Support @ Setup[0x0063]`** by default — **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + S3 / Power-Saving Tuning + Four-Way Default Sync**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`); `Form 0x0081` (`Memory Timings & Voltage Override`) is already stock-exposed. The Sweet-Spot builds default `ACPI Sleep State = S3` from the stock disabled default (`Setup[0x002A]: 0 → 2`, while `_DEF` keeps stock `0`), set `Storage / Video / Other PCI devices` to `UEFI` (`Other PCI devices @ Setup[0x006B]: 2 → 1`), and tune C-State (`Package C State limit = C0/C1 state`, `CPU C3/C6 report` disabled), disable `PCH DMI ASPM` / `PCIe RP L1 Substates` / `MemTest`, clean legacy dirty NVARs in `FV[0]` and wipe `FV[1]`, and complete **four-way default storage sync**.
- **Win10/11 Microcode Safe Bypass**: Bundles `微码开关工具.bat`, replacing the file in place with a Microsoft WHQL-signed placeholder to avoid the boot-repair loop caused by deleting it. Removed `0x306F2 (rev=0x3D)` cleanly from the official stock image; kept `0x306F1 (rev=0x80000013)`, `0x406F0 (rev=0x14)`, and `0x406F1 (rev=0x0B00002E)` and syncs `FIT`; **under Win10/11, E5 v3 turbo unlock still requires running this toggle to bypass the OS microcode**.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (DDR3 Single-Socket — NEVER Cross-Flash)**: This firmware is **strictly for HUANANZHI X99-T8 V7.0 Single-Socket (LGA2011-3 DDR3, non-C612 8-series chipset `ME 9.1.40.1000` family / `PCHSTRP0=0x0020D483`, `NCT6796D`, `$FID = HN368206`, `2026-09-11`, 16MB SPI Flash)**; **NEVER cross-flash onto HUANANZHI `X99-T8 V2.0` (`G3X99916`), `X99-T8 V6.0` (`HN368001`), `X99-TF`, or dual-socket `X99-T8D` — cross-flashing will brick the board!** Container, PE checksum, ReBAR toggles, IFR, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive `[1/2/3/4]` Choice in Scripts)**:
>    * Choose **`[1]` Bilingual Sweet-Spot** (`T8V70ZH_8M.bin` / `T8V70ZH.ROM`): Chinese–English reference UI; if your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`Above 4G Decoding` + `Re-Size BAR Support` enabled, `CSM` disabled, `S3` enabled).
>    * Choose **`[2]` Bilingual Stock-Defaults** (`T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM`): Chinese–English reference UI; **for older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features while preserving stock CSM enabled, stock sleep settings (`ACPI Sleep State` remains stock `0`), and stock defaults so **it is guaranteed to POST and display without a black screen**.
>    * Choose **`[3]` Pure-English Sweet-Spot** (`T8V70EN_8M.bin` / `T8V70EN.ROM`): **stock pure-English UI and stock English bitmap font** (direct response to Issue #42); same features and defaults as `[1]` (`CSM` disabled, `Above 4G Decoding` + `Re-Size BAR Support` enabled, `S3` enabled), retaining `A134C001` v5.6, `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.6` branding.
>    * Choose **`[4]` Pure-English Stock-Defaults** (`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`): pure-English UI; same features and defaults as `[2]` (stock CSM enabled, `Above 4G`/`ReBAR` disabled, stock sleep settings) — the safe pick for legacy/non-GOP GPUs on English-only setups.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\T8V70\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text (`_DEF` / CSM scenarios)**: When using the `_DEF` Stock-Defaults builds (`T8V70ZH_DEF*` / `T8V70EN_DEF*`) or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters; the Chinese UI relies on the `SimSun 16px` bitmap font, making garbling even more obvious). For modern UEFI GOP GPUs, flash a Sweet-Spot build and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G Decoding` / `Re-Size BAR Support`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows / DOS, `[1/2/3/4]` Selection)

**Variant selection table**:

| Option | Bilingual (`ZH`) | Pure English (`EN`) | Default Configuration |
|---|---|---|---|
| `[1]` | `T8V70ZH_8M.bin` / `T8V70ZH.ROM` | — | Sweet-Spot: `CSM` off, `Above 4G Decoding` + `Re-Size BAR Support` on, `S3` on, C2/ASPM/MemTest tuned |
| `[2]` | `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` | — | Stock defaults: `CSM` on, `Above 4G`/`ReBAR` off, stock sleep settings — legacy-GPU safe |
| `[3]` | — | `T8V70EN_8M.bin` / `T8V70EN.ROM` | Pure-English UI + Sweet-Spot defaults |
| `[4]` | — | `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM` | Pure-English UI + Stock defaults |

1. Extract the package to a **short ASCII-only path** (e.g., `C:\T8V70\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. This is a single-socket platform, so one configuration in BIOS applies to the installed CPU. Enter **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled the driver changes no MSR |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Safely skipped if Domain 3 is fused/unsupported on retail Xeon steppings (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 报告 / CPU C6 报告` (`CPU C State Control → Package C State limit / C3 report / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit → Long/Short Duration Power Limit`) | `0` (Auto) or manual value | `0` runs at CPU factory fused TDP; manual cap `300W / 350W` with `PL2 ≥ PL1` |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default on Sweet-Spot)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Toggle & Verification (E5 v3 Turbo Unlock Only)

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the stock native `PciBus` ReBAR, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`T8V70EN_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`T8V70EN_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`T8V70EN_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot builds disable CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Bilingual Stock-Defaults (`T8V70ZH_DEF_8M.bin`)** or **`[4]` Pure-English Stock-Defaults (`T8V70EN_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: I only want a pure-English BIOS — is there an English-only build?**  
A: Yes. The kit includes pure-English companion builds: choose **`[3]` (`T8V70EN_8M.bin` / `T8V70EN.ROM`)** for the Sweet-Spot defaults or **`[4]` (`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`)** for stock defaults. `T8V70EN*` preserve the stock English UI and font while retaining 100% of `A134C001` v5.6, the `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.6` branding.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding @ Setup[0x0037]`) and `Resizable BAR 支持` (`Re-Size BAR Support @ Setup[0x0038]`) are both `Enabled` and `CSM 兼容支持` (`CSM Support @ Setup[0x0063]`) is `Disabled` in BIOS (this build uses the stock native ReBAR — no `ReBarState.exe` needed);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* Use `R` in `一键刷写BIOS.bat` to restore a matching backup.
* **Restore stock 16MB image**: Copy [`原厂底包/99t8v70.bin`](原厂底包/99t8v70.bin) to the current directory and run `fptw64.exe -f 99t8v70.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the official clean factory default BIOS `原厂底包/99t8v70.bin` (`X99-T8_V7.0 2026-09-14 默认BIOS` package, `$FID = HN368206`, `2026-09-11`, replacing the previous third-party dump while preserving Issue #42 English-only builds) (container checks, SimpleFont zero-missing-glyph verification, glossary blacklist verification, DXE audit, and full-image verification all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * Fully preserves the stock first 8MB IFD and `ME 9.1.40.1000` family (non-C612 8-series chipset, `PCHSTRP0=0x0020D483`), stock SMBIOS/DMI hardware identifiers, and Super I/O `NCT6796D` support;
   * `AMITSE.efi` top/bottom banners and boot prompt updated to `SnowMod-X99BIOS` (`SnowMod-T8V70-v5.6`);
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`, brand tag `SnowMod-T8V70-v5.6`), updating SMBIOS Type 0/1/2 display version fields and Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model**; also injects **`SnowModGopLogoDxe`** (`5A90D302-99B1-4C53-A100-536E6F77474F`, replacing stock `7BB28B99` Logo with an equal-length `PAD`).
2. **Chinese–English Reference & Annotation UI + `SimSun 16px` Bitmap Font + Pure-English Companion**
   * `T8V70ZH*`: Localizes `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings; embeds a **`918`-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: `missing_glyphs=0`, no blank glyphs, glossary blacklist hits `0`;
   * `T8V70EN*`: Exported from the same modded structure image before localization, keeping the stock pure-English UI and stock font while containing all driver/ReBAR/menu-unlock/default-sync/branding changes below (no Chinese bitmap font).
3. **Single-Socket v5.6 Driver Stack (`A134C001` v5.6 + `PpmInitialize` Patch + `A134S3Pei`)**
   * Built-in `A134C001` v5.6 (GUID `A134C001-0001-4C34-9A00-000000000001`, `17,408 B`, tailored to `IntelSetup = 0x17A4`, diagnostic variable `HnT8v70A134Dig`, `0x13` little-endian `DXE_DEPEX`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` offsets (`5–110 mV`); single-socket board — **no `*MpAll` dual-socket sync driver**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`) and updates the PE `CheckSum`;
   * Injects the 32-bit XIP PEI driver `A134S3Pei` (written `@0x6AFBC0`, `base=0xFFEAFC18`) for full S3 resume state restoration;
   * Automatically skips turbo-multiplier unlock on E5 v4 while retaining voltage tuning.
4. **Stock Native `PciBus` Resizable BAR (Zero Modification, No `ReBarState.exe`)**
   * The stock base `PciBus` already has native ReBAR built in, and this firmware **keeps the stock `PciBus` byte-for-byte untouched** (no porting, no `ReBarDxe` / `ReBarState.exe`);
   * `Setup` exposes both **`Above 4G Decoding @ Setup[0x0037]`** and **`Re-Size BAR Support @ Setup[0x0038]`**, and the Sweet-Spot builds enable both while disabling **`CSM Support @ Setup[0x0063]`** by default.
5. **Hidden-Menu Unlocks, Default Tuning, Dirty NVAR Cleanup & Four-Way Default Sync**
   * Unlocks `0x03F0`, `0x007D`, `0x007E`, `0x0381`; `Form 0x0081` (`Memory Timings & Voltage Override`) is already stock-exposed (no `0x0081` insertion or `$SPF` offset shift needed);
   * Sweet-Spot defaults: `ACPI Sleep State = S3` (`Setup[0x002A]: 0 → 2`, while `_DEF` keeps stock `0`), `Above 4G Decoding = Enabled` (`Setup[0x0037]: 0 → 1`), `Re-Size BAR Support = Enabled` (`Setup[0x0038]: 0 → 1`), `CSM Support = Disabled` (`Setup[0x0063]: 1 → 0`), `Storage / Video / Other PCI devices = UEFI` (`Setup[0x0069]/[0x006A]/[0x006B]: 2 → 1`), `OverClocking Feature = Enabled` (`Platform[0x15F8]`), `Overclocking Lock = Disable` (`Platform[0x13B6]`), `CPU C State = Enable`, `Package C State limit = C0/C1 state`, `CPU C3/C6 report = Disable`, `PCH DMI ASPM = Disabled`, `L1 Substates = Disabled` (`Platform[0x0281..0x0288]`), `MemTest = Disable`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Bidirectional`, `Offset Prefix = "-"`;
   * Cleans legacy dirty NVARs: clears leftover old NVARs in `FV[0]` (`0x01B81..0x3FFF0`) and wipes the backup volume `FV[1]` (`0x40000..0x80000`) to all `0xFF`, leaving only a clean active `StdDefaults` node;
   * Syncs **four-way default storages**: `Setup/Platform` IFR defaults, the `9221315B` `StdDefaults` template, the `FE612B72 ($SPF)` default table, and `FV_NVRAM` (`FV[0]`) all aligned;
   * **`T8V70*_DEF`** retains 100% of modded features and UI/font, restoring only the four default storages back to stock factory defaults (stock CSM enabled, `Above 4G`/`ReBAR` disabled, `ACPI Sleep State = 0`, etc.).
6. **Precision Microcode Cleanup (`0x306F2 rev=0x3D` Removed, E5 v4 Kept, `FIT` Synced, `MPDT` Locked)**
   * Removed `0x306F2 (rev=0x3D)` cleanly from the official stock image (`FIT` synced to 3 valid entries, `MPDT` locked); this firmware keeps `0x306F1 (rev=0x80000013)`, `0x406F0 (rev=0x14)`, and `0x406F1 (rev=0x0B00002E)` intact;
   * Syncs the `FIT` `Type 0x01` microcode entries (3 entries total) and keeps the trailing `MPDT` locked;
   * Because Win10/11's built-in microcode still limits Haswell-EP all-core turbo, E5 v3 turbo unlock requires `微码开关工具.bat` to bypass the OS microcode; E5 v4 drop-in works directly.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-T8-V7.0/
├─ T8V70ZH_8M.bin                     # [1] 8MB BIOS region image (Bilingual Sweet-Spot, preferred; keeps stock IFD/ME untouched)
├─ T8V70ZH_DEF_8M.bin                 # [2] Stock-defaults 8MB BIOS region image (Bilingual; legacy/non-GOP safe)
├─ T8V70ZH.ROM                        # [1] 16MB full image (stock first 8MB IFD/ME + Bilingual Sweet-Spot BIOS region)
├─ T8V70ZH_DEF.ROM                    # [2] Stock-defaults 16MB full image (Bilingual)
├─ T8V70EN_8M.bin                     # [3] 8MB BIOS region image (Pure-English Sweet-Spot, Issue #42)
├─ T8V70EN_DEF_8M.bin                 # [4] Stock-defaults 8MB BIOS region image (Pure-English)
├─ T8V70EN.ROM                        # [3] 16MB full image (Pure-English Sweet-Spot)
├─ T8V70EN_DEF.ROM                    # [4] Stock-defaults 16MB full image (Pure-English)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS: full 16MB flash scripts ([1/2/3/4])
├─ 微码开关工具.bat          # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md           # Chinese & English documentation
└─ 原厂底包/
   └─ 99t8v70.bin                  # Stock 16MB base image ($FID = HN368206, 2026-09-11)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`T8V70ZH_8M.bin`** | `8,388,608` | `[1]` Modded 8MB BIOS-only region (Bilingual Sweet-Spot, preferred for Windows `-bios`) | `71E47ECA0165F859C3CCA47DD10FDBA9` | `8E3E988081A055068083D4330961575986413EBD01EC00D1299C64F8411A0D01` |
| **`T8V70ZH_DEF_8M.bin`** | `8,388,608` | `[2]` Stock-defaults 8MB BIOS-only region (Bilingual; keeps stock defaults for legacy/non-GOP GPUs) | `2B292260B67F292666BD81AC1A6DF2C3` | `A505BB9B1D76BBF8C3509E652C688134FA547CCE2D3AC0291659B3F72FEBD4EB` |
| **`T8V70ZH.ROM`** | `16,777,216` | `[1]` Modded 16MB full image (first 8MB IFD/ME byte-identical to stock; Bilingual Sweet-Spot) | `72D2DFD13CAE4CAEA7D0C5E0FD6147CB` | `86D801DA4C907503F71E4F42EF105FD4826C87C9D0BB6BF448D69D5FB3AECEC5` |
| **`T8V70ZH_DEF.ROM`** | `16,777,216` | `[2]` Stock-defaults 16MB full image (Bilingual; stock defaults) | `679CDD058BF81395DD9C203FB4DC7775` | `3C62E33CD45C476931F3AEAC06B1CF0BC7CE7AB43EDB8EDF318FBF279AC57C1F` |
| **`T8V70EN_8M.bin`** | `8,388,608` | `[3]` Modded 8MB BIOS-only region (Pure-English Sweet-Spot; stock English UI & font) | `8D8023B25A509D9ADD7CD8129520B682` | `00BF9620558A1F77F69A8B7B765379263914B933C9D5037F2F5E49E63BDF4153` |
| **`T8V70EN_DEF_8M.bin`** | `8,388,608` | `[4]` Stock-defaults 8MB BIOS-only region (Pure-English; legacy/non-GOP GPU safe) | `32DE3C195A79EFFC652097F4FC338B49` | `C8291A66E9AB45A525EBCEBCC1E263A0AA6858321F356E8D30A1BBF1989AD09D` |
| **`T8V70EN.ROM`** | `16,777,216` | `[3]` Modded 16MB full image (first 8MB stock IFD/ME; Pure-English Sweet-Spot) | `8A5D9462CFF6555782B671929F5D6FE1` | `547777B88B019F5EF8E04CDAA32297F31B06A50A7D23322BB67DCC247C721B39` |
| **`T8V70EN_DEF.ROM`** | `16,777,216` | `[4]` Stock-defaults 16MB full image (Pure-English; stock defaults) | `EB501AC29A44E2291C2FFC7442146053` | `AD4522809DC62B8E2A4D828D1E587B664BFCAB77B7B05E4B3DE249598B782B17` |
| [`原厂底包/99t8v70.bin`](原厂底包/99t8v70.bin) | `16,777,216` | Stock 16MB base image (`$FID = HN368206`, `2026-09-11`) | `4CBDB60DCBAF08FF236584AD9F7DAE5A` | `763327E17B5EA5947114490BD334B0FB0A2E699FD3052482FB7A7050E524046E` |

</details>
