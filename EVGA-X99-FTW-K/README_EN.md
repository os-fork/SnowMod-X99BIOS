# EVGA X99 FTW K (151-BE-E097, SnowMod-X99BIOS v5.6 Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `E097ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `E097ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: EVGA X99 FTW K (`151-BE-E097`, single-socket LGA2011-3 **DDR4**, Intel ME `9.1.35.1006`, 16MB SPI Flash, `$FID = 1ASUX208`, official BIOS `2.08` / `2019-06-28`) ｜ **Verification Status**: ⚠️ **Untested on real hardware** — back up the full 16MB SPI image (preferably with an SPI programmer) before your first flash
> **Quick Entry**: [📦 Download One-Click Flash Kit (EVGA-X99-FTW-K-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/EVGA-X99-FTW-K/EVGA-X99-FTW-K-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official EVGA `E097_flashtool_208.zip` package (submitted by Bilibili user **不要踩井盖儿**; stock `1E097208.bin`, BIOS `2.08`, `2019-06-28`), fully preserving the stock first 8MB IFD/ME (Intel ME `9.1.35.1006`) and hardware drivers, built on **`SnowMod-X99BIOS v5.6`** (brand tag **`SnowMod-E097-v5.6`**, Release Tag **`EVGA-X99-FTW-K`**, flash script prefix **`E097`**). Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the bilingual Chinese–English reference & annotation menus, with the stock `PciBus` native Resizable BAR and S3 resume support.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Fully localized `AMITSE`, `Setup`, and `Platform` (`63` AMITSE strings, `745` left-pane labels, `333` help entries) with `[Original English Name]` pinned on the first line of the right-pane help and practical `[本固件]` notes on key items (including `Above 4G Decoding` anti-garble warning, CSM/OpROM notes, `A134C001` voltage/power-limit notes, and `[-]` offset-prefix reminders); includes a built-in `SimSun 16px` bitmap font (**`935` glyphs, 0 missing glyphs across the entire firmware**).
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting + S3 Resume (`SnowMod v5.6`)**: No external EFI driver required — built-in `A134C001` v5.6 engine (diagnostic variable `E097A134Dig`, tailored to this board's `IntelSetup = 0x17CB`) with the **EVGA-specific 3-site `PpmInitialize` anti-overwrite patch (`0x20DC` / `0x337F` / `0x364E`)** plus the 32-bit XIP `A134S3Pei` v5.6 S3 resume driver. Sweet-Spot defaults to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`**, offset prefix `[-]`, **`PL1 = Auto` (`1.2x / 1.4x` factory fused TDP)**, **`PL1 Tau = 56s`**, Package C-State limit **`C0/C1`** (`_DEF` keeps stock `0 mV`, `1.0x / 1.2x`, `Tau = 1s`); E5 v4 CPUs also work drop-in.
* **Stock Native ReBAR Out of the Box (No Tool, No `PciBus` Transplant)**: The stock `PciBus` (`70,560 B`) is **kept byte-for-byte untouched**; its native ReBAR engine reads `Setup[0x1E0]` (`Above 4G Decoding`) via **`disp32 [rsi+0x1E0]`**, which matches the EVGA Setup layout exactly, so no cross-board transplant is needed. Sweet-Spot enables `Above 4G Decoding`, disables `Launch CSM`, and sets all OpROMs to `UEFI` by default — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Branding + Adaptive High-Res Boot Logo**: Injects `SnowModBrandDxe` v5.6 (`5A90D301`, brand tag `SnowMod-E097-v5.6`, date `01/01/2027`) and `SnowModGopLogoDxe` (`5A90D302`, adaptive high-resolution GOP boot logo); the `AMITSE` top/bottom banners live inside the `.rsrc` resource section and are **kept as-is without hard patching**, avoiding PE resource-directory/layout risks.
* **Out-of-the-Box Stability Tuning + Precision Microcode Cleanup**: Sweet-Spot disables CPU C3/C6 report, `PCH DMI ASPM`, PCIe L1 Substates, and `MemTest`, unlocks `Overclocking Lock`, and preserves the stock S3 sleep default (`ACPI Sleep State = S3`); removes only Haswell-EP `0x000306F2` (rev `0x43`) from the `FV[2]` microcode region while keeping E5 v4 `0x0406F1` (rev `0x0B000036`), `0x0406F0`, `0x0306F1`, and the trailing `MPDT`, updating `FIT` in sync.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `微码开关工具.bat`, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model (Never Cross-Flash) + Treat This Untested Build With Caution**: This firmware is **strictly for EVGA X99 FTW K (`151-BE-E097`, `$FID = 1ASUX208`, DDR4, Intel ME `9.1.35.1006`, 16MB SPI, official BIOS `2.08` / `2019-06-28`)**; **NEVER flash onto EVGA X99 FTW (`151-HE-E997`), EVGA X99 Classified, EVGA X99 Micro (incl. Micro2), any other EVGA model, or any other-brand X99 board!** This build is ⚠️ **not yet hardware-tested**: before the first flash, back up the full original 16MB image with an SPI programmer (or full FPT dump) and verify the backup is readable; prefer flashing only the 8MB BIOS region. If the board fails to POST, shows a black screen, or hangs on a code, write back `原厂底包/1E097208.bin` or the full 16MB `.ROM` with an SPI programmer (**never flash an `_8M.bin` file directly onto a 16MB chip**).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`E097ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **Above 4G + native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`E097ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features (turbo/UV/S3/font/branding), only leaving stock CSM enabled and `0 mV` defaults so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\E097\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification; keep the original BIOS backup file created by the script.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G Decoding`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\E097\`; do not use backslashes in the ROM image file name).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. Sweet-Spot defaults to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 = Auto` (`1.2x / 1.4x` TDP), `PL1 Tau = 56s`, Package C-State limit `C0/C1`, `C3/C6` disabled** (`_DEF` keeps stock `0 mV`, `Tau = 1s`, `C6` enabled). **All three overclocking entry layers are now unlocked**:
   - **`Intel Platform Setup` (`IntelRCSetup`) → `Overclocking Settings` (`Form 0x03F0`)**: **the actual entry consumed by `A134C001` for multipliers and voltage offsets** (edits `IntelSetup` — tune Core/CLR/SA undervolting here; power limits and C-States live under sibling `Advanced Power Management Configuration`).
   - **`Advanced` → `Performance Tuning` (`Form 0x2855`)**: stock EVGA tuning menu (mostly edits stock `OcSetupData`/`Setup`; except `VCCIN` and `VccIO`, its Core/CLR/SA offset items are not consumed by `A134C001`).

| Menu Path (under `Intel Platform Setup`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `Overclocking Settings → Overclocking master switch` (`超频功能总开关`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning (`OverClocking Feature`) |
| `Overclocking Settings → Core → Core Max OC Ratio` | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `Overclocking Settings → Core → Core Voltage Offset / Offset Prefix` | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `Overclocking Settings → CLR/Ring → CLR Voltage Offset / Offset Prefix` | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `Overclocking Settings → CLR/Ring → CLR Max OC Ratio` | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `Overclocking Settings → Uncore → Uncore Voltage Offset / Offset Prefix` (SA) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `Advanced Power Management Configuration → CPU Package RAPL Configuration → Long Dur Time Window` (`Form 0x03C0`, PL1 Tau) | `56` s default on Sweet-Spot; use `1` s on weak VRM | Long-duration power time window; `PL1/PL2 = 0` means Auto (`1.2x/1.4x` fused TDP) |
| `Advanced Power Management Configuration → CPU C State Control → Package C State limit / CPU C3 report / CPU C6 report` (`Form 0x0390`) | `C0/C1 state` / `Disable` / `Disable` (already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `Offset Prefix` MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps), with the OC Mailbox `<= 1000 mV` overflow guard retained.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **Sweet-Spot** defaults to `PL1/PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Tau = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and Package `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`, `C6` enabled). **On EVGA X99 FTW K boards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable power-limit override (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!** This build is ⚠️ not hardware-tested yet — start conservatively on the first boot.

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the stock native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`E097ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`E097ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`E097ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen, no display, or a POST code hang after flashing?**  
A: This build is not yet hardware-tested, and the Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`E097ZH_DEF_8M.bin`)** instead; if it still fails to boot, power off, clear CMOS, and use an SPI programmer to write back your original backup `原厂底包/1E097208.bin` or the full `E097ZH_DEF.ROM` / `E097ZH.ROM`.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `Above 4G Decoding` is `Enabled`, `Launch CSM` is `Disabled`, and `Video OpROM Policy` is `UEFI` in BIOS (this board has no separate `Re-Size BAR` toggle; the stock `PciBus` enables it based on `Setup[0x1E0]`, no `ReBarState.exe` needed);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB image**: Copy [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin) to the current directory and run `fptw64.exe -f 1E097208.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on `1E097208.bin` (16MB, BIOS `2.08` / `2019-06-28`, `$FID = 1ASUX208`, Intel ME `9.1.35.1006`) from the official EVGA `E097_flashtool_208.zip` package (submitted by Bilibili user **不要踩井盖儿**):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / FV / Zero-Shift)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + GbE + Intel ME `9.1.35.1006`) of both `E097ZH.ROM` and `E097ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin); `E097ZH_8M.bin` / `E097ZH_DEF_8M.bin` are exactly the latter 8MB BIOS-region images of the corresponding 16MB `.ROM`.
   * `3` top-level FVs: `FV[0] @ 0x800000` (`0x40000`, NVRAM/StdDefaults), `FV[1] @ 0x890000` (`0x500000`, `389` files, main firmware), `FV[2] @ 0xDA0000` (`0x260000`, `61` files, boot/PAD/PEI region).
   * The `AMITSE.efi` top/bottom banners live inside the `.rsrc` resource section and are **kept as stock without hard overwrite** (avoiding `.rsrc` directory/layout risks); menu UI strings are fully localized.
   * `SnowModBrandDxe` (`5A90D301`, `4,696 B` FFS) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-E097-v5.6` / `01/01/2027`), Type 1 (`EVGA X99 FTW K 151-BE-E097 (SnowMod-X99BIOS)`), Type 2 Version (`2.08 / SnowMod-v5.5`), and the first Type 11 OEM string (`SnowMod-X99BIOS | Build: SnowMod-E097-v5.6 | https://github.com/snow930/SnowMod-X99BIOS`) at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + `SimSun 16px` Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` while keeping `x-UEFI-AMI` language packages byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and the `[Above 4G Decoding]` anti-garble warning;
   * Built a **`935`-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs**.
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 + EVGA-Specific 3-Site `PpmInitialize` Patch**
   * This board's `Setup` variable is **`0x27A`** bytes and `IntelSetup` is **`0x17CB`** bytes; injected `A134C001` v5.6 (`E097A134Dig`, new FFS in `FV[1]` at ~`0xC31E60`) tailored to `IntelSetup` (`OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `PL1/PL2 Enable = 0x13B7/0x13BB`, `PL1 Tau = 0x13B8`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Min Ratio = 0x17A7`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) Offset/Prefix = 0x1684/0x1686`, `SVID = 0x168D/0x168E`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` v5.6 (`0xE90` B, ~`0xEA8700`) into `FV[2]` free `PAD` for full S3 resume state restoration;
   * Applied the **EVGA-specific 3-site anti-overwrite patch** to `PpmInitialize (3FFCAE95)` (`16,032 B`): `0x20DC` (`72` → `EB`), `0x337F` (`0F 83` → `90 E9`), `0x364E` (`0F 83` → `90 E9`), with recalculated PE `CheckSum`.
4. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked Trailing `MPDT`)**
   * Removed only Haswell-EP `0x000306F2` (stock rev `0x43`, `0x8800 B`) from the `FV[2]` microcode region `17088572`, compacting forward to keep E5 v4 `0x0406F1` (rev `0x0B000036`), `0x0406F0` (rev `0x14` / `0x10`), and `0x0306F1` (rev `0x80000013`), keeping `MPDT` strictly locked at `ffs_end - 0x10` and updating `FIT` (vacated slot cleared to `0xFF`, all non-microcode `Type 0x02/0x07/0x08/0x0A` entries preserved).
5. **Stock `PciBus` Kept Untouched + Native ReBAR Path (Safe Board-Specific Fit)**
   * Disassembly audit with `capstone` confirmed the stock `PciBus (3C1DE39F, 70,560 B)` already has the native PCIe ExtCap `0x15` ReBAR engine and at `0xE458` reads **`Setup[0x1E0]` (`Above 4G Decoding`) via `disp32 [rsi+0x1E0]` (`8A 86 E0 01 00 00`)**, which exactly matches the EVGA X99 FTW K Setup layout; `PciBus` is **byte-for-byte untouched in both Sweet-Spot and `_DEF`** — no cross-board transplant, avoiding offset-mismatch risk;
   * This firmware has **no `$SPF` variable store** (NO `$SPF`); Sweet-Spot defaults are synced through `FV[0] StdDefaults`, `9221315B`, `Setup/Platform IFR`, and active NVRAM tail nodes: `Above 4G Decoding = Enabled` (`0x01E0=1`), `Launch CSM = Disabled` (`0x020A=0`), `Boot option filter = UEFI only` (`0x020E=2`), `Storage/Video/Other PCI OpROM = UEFI` (`0x0210/0x0211/0x0212=1`), `ACPI Sleep State = S3` (`0x000A=2`, stock default).
6. **Full Multi-Store Default Sync + `_DEF` Stock-Defaults Companion**
   * Synced `Setup` and `Platform/IntelSetup` defaults: `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13DC=1`), `Package C State limit = C0/C1` (`0x006C=0`), `CPU C3/C6 report = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe L1 Substates = Disabled` (`0x0281=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`);
   * v5.5 Sweet-Spot defaults: `Core Voltage Offset = 30` (`-30 mV`), `CLR Voltage Offset = 20` (`-20 mV`), `SA Voltage Offset = 0` (`0 mV`), `IA/CLR/SA Offset Prefix = [-]` (`0x1646/0x1681/0x1686=1`), `PL1/PL2 = Auto` (`0x13B5=0` / `0x13BC=0`, engine programs `1.2x / 1.4x` fused TDP), `PL1 Tau = 56s` (`0x13B8=56`);
   * **`E097ZH_DEF_8M.bin` / `E097ZH_DEF.ROM`**: Retains 100% of the modded features (`A134C001` v5.6, 3-site `PpmInitialize` patch, `A134S3Pei`, localized font, `SnowModBrandDxe`, `SnowModGopLogoDxe`), restoring only the default storages above back to stock factory defaults (`0 mV`, `Tau = 1 s`, CSM enabled, `Above 4G` disabled, `C6` enabled).
7. **Three-Layer Branding & Boot Visuals**
   * Stock `AMITSE` `.rsrc` banners are kept intact; `SnowModBrandDxe` v5.6 handles SMBIOS branding; `SnowModGopLogoDxe (5A90D302)` is injected into `FV[1]` (~`0xC53120`), replacing the stock `7BB28B99` static Logo in place with `PAD` and rendering an adaptive high-res boot logo.
8. **3-Layer Overclocking Menu Unlock (2026-12-31 Fix)**
   * `Platform (ABBCE13D)` `Form 0x0001` `Ref(0x03F0)` was unconditionally suppressed by `SuppressIf UINT64(1)` — patched in-place to `UINT64(0)`;
   * `AMITSE (B1DA0ADF)` `gPagesToRemove` (`0x2150..0x216F`) removed `Platform Form 0x0001`, hiding the entire top-level `Intel Platform Setup` (`IntelRCSetup`) tab — zeroed that 32B entry;
   * `Setup (899407D7)` `Form 0x2712` (`Advanced`) `Ref(0x2855)` (`Performance Tuning`) was hidden by `Setup[0x1DF]==1` — patched only that `SuppressIf` comparison to `== 0x00FF` (leaving `Setup[0x1DF]` default untouched so the other 7 shared `QID=0x0010` hidden entries stay hidden);
   * Applied via zero-move FV updates (equal-size `PAD (0xF0)` + append to FV trailing `0xFF` slack), preserving outer `0x13 DXE_DEPEX`, inner `0x18` section, and PE `CheckSum`.
9. **Current Verification Status**
   * Build and read-back checks passed (`935` glyphs / 0 missing, v5.5 Sweet-Spot default store read-back `0` errors, byte-for-byte stock first-8MB IFD/ME parity, `E097ZH_8M.bin` byte-identical to `.ROM` latter 8MB); **⚠️ hardware POST, stress testing, and S3 resume verification have NOT been performed yet** — real-hardware feedback is welcome.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
EVGA-X99-FTW-K/
├─ E097ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ E097ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ E097ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ E097ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat        # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md            # Chinese & English documentation
└─ 原厂底包/
   └─ 1E097208.bin                     # Stock 16MB base image (official E097_flashtool_208.zip, BIOS 2.08 2019-06-28)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`E097ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `bd967077e630f3f9918dfbb14660c30c` | `05f15dd21a736a9dc1a75d7e70299c3a7f59e8323d4bca333dfd4eee723af4c9` |
| **`E097ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `e9347c9edf6d39099a3d2bd350799329` | `d99414acba870704889d8ce6ef0c084cc3ea9a057108420fb08d45bc73c340f8` |
| **`E097ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `e831b773682c125cb24168cd4d209fee` | `2d2f8d7cd6c08c7f0f7fd48b9679e7692518c047f73d1fbe10d5e9b37e31ce59` |
| **`E097ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `a00705c4a1da5bc09c3e1e553323c4a3` | `160ac51f6d483dc8776ac955fa4e657988529ec5ca94172c95526f1d62c1e34e` |
| [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin) | `16,777,216` | Stock 16MB base image (`1ASUX208`, BIOS 2.08, `2019-06-28`, official `E097_flashtool_208.zip`) | `b22f05a632c9f37ccfb908cd83f44269` | `2a30c17b73b6b28b453a70e44d20a80503ef2f6064822028dc69796fe03ef52f` |

</details>
