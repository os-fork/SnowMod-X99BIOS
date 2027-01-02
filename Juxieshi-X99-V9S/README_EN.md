# JUXIESHI MACHINIST X99-V9S (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `JXV9SZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `JXV9SZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JUXIESHI MACHINIST X99-V9S (`G796K-V1.0`, Single-Socket LGA2011-3 DDR4, non-C612 8-series chipset / `ME 9.1.40.1000` family, `PCHSTRP0=0x0020D483`, `$FID = G796K010`, `2025-09-05`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXV9S/Juxieshi-X99-V9S-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`原厂底包/machinist-x99-v9s.rom`](原厂底包/machinist-x99-v9s.rom) (`machinist-x99-v9s.rom`, collected via GitHub Issue #57 from `miyconst/Mi899`) (`$FID = G796K010`, `2025-09-05`), fully preserving the stock first 8MB IFD/ME and SMBIOS/DMI hardware identifiers; provides Chinese–English reference & annotation menus, `A134C001` v5.1 full dynamic all-core turbo unlock and 3-rail IA/CLR/SA independent negative voltage offsets, power-limit decoupling, S3 resume persistence, stock native `PciBus` Resizable BAR dual switches, and hidden menu unlocks.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help (including anti-garble and voltage-tuning notes for `Above 4G Decoding`, `CSM Support`, `ACPI Sleep State`, `OverClocking Feature`, etc.); embeds a `SimSun 16px` bitmap font with **`918` glyphs**, **0 missing glyphs**, and **0** terminology blacklist hits.
- **E5 v3 All-Core Turbo Unlock + 3-Rail IA/CLR/SA Independent Undervolting & Power-Limit Decoupling**: Integrates the `A134C001` v5.6 main engine (`IntelSetup = 0x17CA`, diagnostic variable `JxV9sA134Dig`) and the 3-site `PpmInitialize` anti-overwrite patch, supporting independent `5–110 mV` negative voltage offsets for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` per factory fused TDP, manual cap `300W/350W`) work from the BIOS menu; E5 v4 CPUs automatically skip multiplier unlock while retaining voltage tuning. This is a **single-socket board**, with no `*MpAll` dual-socket sync driver.
- **Stock Native `PciBus` Resizable BAR with Dual Switches (No Tool Required)**: The stock `PciBus` binary is **left untouched**, fully preserving the native ReBAR engine, with dual switches **`Above 4G Decoding @ Setup[0x0041]`** and **`Re-Size BAR Support @ Setup[0x0042]`**; the Sweet-Spot variant enables both by default and disables `CSM`, and **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + Stock `Form 0x0081` + Clean NVRAM**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D`/`0x007E` (`Page Policy` / `Memory Training`), and `0x0381` (`XE Ratio Limit`); stock already exposes **`Form 0x0081`** (`Memory Timings & Voltage Override`) and all `$SPF` offsets are fully synced; stale legacy NVAR entries are cleaned and dual NVRAM volumes are converged into a clean single `StdDefaults` + four default storages. The Sweet-Spot variant preserves stock `ACPI Sleep State = S3`, `CSM = Disabled`, `Storage/Video = UEFI`, Package `C2`, disables `C3`/`C6`/`DMI ASPM`, and sets `OverClocking Feature = Enabled` and `Offset Prefix = [-]`; the `_DEF` variant preserves stock CSM enabled and Legacy defaults.
- **Win10/11 Microcode Safe Bypass**: Bundles `微码开关工具.bat`, using an in-place Microsoft-signed placeholder replacement to avoid the boot-repair loop caused by directly deleting `System32\mcupdate_GenuineIntel.dll`.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (Single-Socket DDR4 — NEVER Cross-Flash)**: This firmware is **strictly for JUXIESHI MACHINIST X99-V9S (`G796K-V1.0`, Single-Socket LGA2011-3 DDR4, non-C612 8-series chipset / `ME 9.1.40.1000` family, `PCHSTRP0=0x0020D483`, `$FID = G796K010`, `2025-09-05`, 16 MB SPI Flash)**; **NEVER cross-flash onto the newer `X99-V9S` revision (`$FID = MV872000`, `2026-07-08`, `NCT6796D` — use [`Juxieshi-X99-V9S-MV872000`](../Juxieshi-X99-V9S-MV872000/) instead), JUXIESHI DDR3 `X99-K9-D3` (`X9XK9007`), `X99-K9 V5.2` (`X9XK9008`), or any other brand's X99 motherboard — cross-flashing will brick the board!** Container, PE checksum, IFR/`$SPF`, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`JXV9SZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`CSM` disabled, both `Above 4G Decoding` and `Re-Size BAR Support` enabled, `S3` preserved).
>    * Choose **`[2]` Stock-Defaults Variant** (`JXV9SZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It retains 100% of all modded features while keeping stock CSM enabled, `Storage/Video = Legacy`, and all stock defaults (`Above 4G`/`Re-Size BAR` disabled by default, `OverClocking Feature` disabled by default, `Offset Prefix` default `[+]`; stock `ACPI Sleep State = S3` preserved) so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\JXV9S\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and power off to clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows)

1. Extract the package to a **short ASCII-only path** (e.g., `C:\JXV9S\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After flashing, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. This is a single-socket platform, so one configuration applies directly to the single CPU. Enter **`Intel 平台设置 → 超频设置`** and tune as needed (for the `_DEF` variant, first set `OverClocking Feature` to `Enabled` and change all four `Offset Prefix` items to `[-]` before tuning negative offsets):

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `Enabled` (already default on Sweet-Spot; enable manually on `_DEF`) | Master switch for turbo unlock and voltage tuning; when disabled the driver changes no MSR |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Safely skipped if Domain 3 is fused/unsupported on retail Xeon steppings (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 state` / `Disabled` / `Disabled` (already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit → Long/Short Duration Power Limit`) | `0` (Auto) or manual value | `0` runs at CPU factory fused TDP; manual cap `300W / 350W` with `PL2 ≥ PL1` |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `Offset Prefix` (`偏移符号`) MUST be set to `[-]` (minus sign)!** The Sweet-Spot variant pre-configures `[-]`; the `_DEF` variant defaults to `[+]` under stock settings, so be sure to change it to `[-]` first. Never use `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Toggle & Verification (E5 v3 Turbo Unlock Only)

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the stock native `PciBus` ReBAR, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`JXV9SZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`JXV9SZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`JXV9SZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`JXV9SZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether **both** `Above 4G Decoding @ Setup[0x0041]` and `Re-Size BAR Support @ Setup[0x0042]` are **enabled** and `CSM` is disabled in BIOS (this build does not need `ReBarState.exe`);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB base image**: Copy [`原厂底包/machinist-x99-v9s.rom`](原厂底包/machinist-x99-v9s.rom) to the current directory and run `fptw64.exe -f machinist-x99-v9s.rom` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `原厂底包/machinist-x99-v9s.rom` from `miyconst/Mi899` (`machinist-x99-v9s.rom`, `$FID = G796K010`, `2025-09-05`, GitHub Issue #57) (container, PE checksum, IFR/`$SPF` sync, font coverage, and four-way default storage checks all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * Fully preserves the stock first 8MB IFD and `ME 9.1.40.1000` family (`PCHSTRP0 = 0x0020D483`) plus stock SMBIOS/DMI hardware identifiers;
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (2 PE string hits, PE CheckSum recomputed);
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`, `4,184 B`) with brand tag `SnowMod-JXV9S-v5.6`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Localized `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings;
   * Embeds a **`918`-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: **0 missing glyphs**, **0** terminology blacklist hits.
3. **Single-Socket v5.1 Driver Stack (`A134C001` v5.5 + `PpmInitialize` 3-Site Patch + `A134S3Pei`)**
   * Built-in `A134C001` v5.6 (GUID `A134C001-0001-4C34-9A00-000000000001`, `11,866 B`, `0x13 DXE_DEPEX`, tailored to `IntelSetup = 0x17CA`, diagnostic variable `JxV9sA134Dig`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`, `5 mV` steps); this is a single-socket board, with **no `*MpAll` dual-socket sync component**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`) and updates the PE OptionalHeader `CheckSum`;
   * Injects the 32-bit XIP PEI driver `A134S3Pei` into `FV[3]` (`@0x6DE590`, XIP base `0xFFEDE5E8`) for full S3 resume state restoration.
4. **Stock Native `PciBus` Resizable BAR (Zero Binary Modification)**
   * Fully preserves the stock native ReBAR `PciBus` (GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`, `0x811D` bytes, Setup policy offsets verified), **with zero modification to the stock `PciBus` binary and no `ReBarState.exe` needed**;
   * Provides independent dual switches: `Above 4G Decoding @ Setup[0x0041]` and `Re-Size BAR Support @ Setup[0x0042]`; the Sweet-Spot variant enables both and disables `CSM` by default, while `_DEF` keeps stock defaults (disabled).
5. **Hidden Menu Unlocks, `$SPF` Sync, Clean NVRAM & Defaults**
   * Unlocks hidden menus: `0x03F0` (`OverClocking Feature`, Platform Gate `0x16A23: 0x00 → 0xFF`), `0x007D`/`0x007E` (`Page Policy` / `Memory Training`, Gate `0x38ABC: 0x46 → 0x47`), and `0x0381` (`XE Ratio Limit`, Gate `0x3B8B9: 0x46 → 0x47`); stock already exposes `Form 0x0081` (`Memory Timings & Voltage Override`) and all `$SPF` offsets are fully synced;
   * Cleans stale legacy NVAR entries in the base image: clears the legacy NVAR area in `FV[0]` (`0x01AA8..0x3FFF0`) and writes the backup NVRAM volume `FV[1]` (`0x40000..0x80000`) to all `0xFF`, converging to a clean single `StdDefaults`;
   * Four default storages (NVRAM `StdDefaults`, `9221315B` default template, `$SPF`, and `Setup/Platform` IFR) are synchronized: the Sweet-Spot variant preserves stock `ACPI Sleep State = S3`, `CSM = Disabled`, `Storage/Video = UEFI`, Package `C2`, disables `C3`/`C6`/`DMI ASPM`, and sets `OverClocking Feature = Enabled` and `Offset Prefix = [-]`;
   * **`JXV9SZH_DEF_8M.bin` / `JXV9SZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock defaults (stock CSM enabled, `Storage/Video = Legacy`, `Above 4G`/`Re-Size BAR` disabled by default, `OverClocking Feature` disabled by default, `Offset Prefix` default `[+]`; stock `ACPI Sleep State = S3` preserved).
6. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked `MPDT` / `FIT`)**
   * Stock base microcodes: `0x0306F0 (rev=0xFFFF0017)`, `0x0306F1 (rev=0x14)`, `0x0306F2 (rev=0x43)`, `0x0406F0 (rev=0x14)`, `0x0406F1 (rev=0x0B000036)`;
   * The modded image removes only Haswell-EP `0x0306F2 (rev=0x43)`, keeping `0x306F0`, `0x306F1`, `0x406F0`, and E5 v4 `0x406F1`, updates `FIT` (4 Type `0x01` entries), and strictly locks the trailing `MPDT @+0x27000`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Juxieshi-X99-V9S/
├─ JXV9SZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ JXV9SZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ JXV9SZH.ROM                          # 16MB full image (stock first 8MB IFD/ME + modded BIOS region)
├─ JXV9SZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md             # Chinese & English documentation
└─ 原厂底包/
   └─ machinist-x99-v9s.rom             # Stock 16MB base image ($FID = G796K010, 2025-09-05)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JXV9SZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `2BEC7750C67A7221BA1BCC2497EA8FD7` | `B0EFBEDD3F1F801E90FC1B6234B2F774FE3A388434947C18643A12F3A0CE0160` |
| **`JXV9SZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `4DF5DA619C2A38F0D305CD0751554A8B` | `3F67ABCD03882ABFFFE49C2DE393EA28E9CAA147DC0825D1088995E8FBF15983` |
| **`JXV9SZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `1E0783649867CAECBFB5BE198E34E26F` | `335EC1CE35858F5C2737EC5C5F3FA8B074F6D71E99CA5E3256150CBABB47EE59` |
| **`JXV9SZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `52ADDC44A5943158A1C1E90FE478ED3A` | `D40758E267AD5BF40D0AC9B63CE003758B5769ADF1E80DE5B471B3F7782FE637` |
| [`原厂底包/machinist-x99-v9s.rom`](原厂底包/machinist-x99-v9s.rom) | `16,777,216` | Stock 16MB base image (`$FID = G796K010`, `2025-09-05`) | `E2C7F94F6E5C88958CD08CD8638D05B1` | `977740164B55FA5A748A3734EF44D45C975206126668CBE2FC6186021BB2A103` |

</details>
