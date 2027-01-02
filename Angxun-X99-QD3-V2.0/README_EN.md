# ANGXUN X99-QD3 V2.0 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `QD3V20ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `QD3V20ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: ANGXUN X99-QD3 V2.0 (Single-Socket LGA2011-3 DDR3, genuine C612 / Intel SPS `3.1.3.72`, 16MB SPI Flash, `$FID = X9QD3003`, `V2.0 / 2026-10-13`, `NCT5532D`, native stock ReBAR) ｜ **Verification Status**: ✅ Community-tested ([Website Waline #63](https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin): E5-2678 v3 / 64 GB DDR3 / Radeon R5 430; _DEF original defaults booted successfully. Exact image hash, flashing method, ReBAR and other features remain unverified. Always back up the stock BIOS before flashing.)
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-QD3-V2.0/Angxun-X99-QD3-V2.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **✅ Community-tested (_DEF boot only)**: This firmware has passed all static checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, and `UEFIExtract` 0 warnings). [Waline #63](https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin) reports a successful _DEF boot; exact image hash and other functions remain unverified. Always back up your stock BIOS before flashing.
>
> **Never Cross-Flash**: Strictly for ANGXUN X99-QD3 V2.0 (DDR3, genuine C612 / SPS `3.1.3.72`, `$FID = X9QD3003`, `2026-10-13`, `NCT5532D`, 16MB SPI); **NEVER flash onto DDR4 `X99-QD4` or any other model/version!**

Deeply customized based on the official Angxun `X99-QD3 V2.0_003_2026-10-13` base package (submitted/uploaded by Bilibili user **AngelDiDi777**, archived as [`X9QD3003.bin`](原厂底包/X9QD3003.bin), `$FID = X9QD3003`, `V2.0`, `2026-10-13`), preserving the stock first 8MB IFD/ME (Intel SPS `3.1.3.72`), hardware drivers, and board model, packed with strict zero-shift in-place `PAD (0xF0)` in `FV[1]` (`FV_MAIN`). Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR and full S3 resume state restoration.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items (including NCT5532D Smart Fan, Serial Console Redirection, TPM, HDD Security, and AMITSE hotkeys); includes a built-in `SimSun 16px` bitmap font (`924` glyphs) with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting + S3 Resume (`SnowMod v5.6`)**: No external EFI driver required — built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` anti-overwrite patch) plus the 32-bit XIP `A134S3Pei` v5.6 S3 resume driver lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS; sweet-spot defaults are `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1/PL2 Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, and `Pkg C0/C1` (`*_DEF` keeps stock conservative defaults); E5 v4 CPUs also work drop-in.
* **Stock Native ReBAR Out of the Box (No Tool Needed)**: Retains the stock native `PciBus` ReBAR engine (verified to read `Setup[0x48]` `Above 4G Decoding` and `Setup[0x49]` `Re-Size BAR Support`), with `Above 4G Decoding` and `Re-Size BAR Support` enabled and `CSM` disabled by default on the Sweet-Spot build — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Removes `SUPPRESS_IF` hiding for `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`); tunes C-State by default (Package `C0/C1` limit, C3/C6 reports disabled), disables PCH DMI ASPM / PCIe L1 Substates and fast boot with MemTest disabled, lowering idle-freeze and card-drop risk under undervolt.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status (Never Cross-Flash)**: This firmware is **strictly for ANGXUN X99-QD3 V2.0 (DDR3, genuine C612 / SPS `3.1.3.72`, `$FID = X9QD3003`, `2026-10-13` official base, 16MB SPI Flash, `NCT5532D`)**; **NEVER flash onto DDR4 `X99-QD4` or any other model/version (including `X99-DD31`/`X99-DD41`, `X99-DS3`/`X99-DS4`, `X99-2D3`/`X99-XD3`/`X99-XD4`, or any other board)!** Static checks have passed; the community reported a successful _DEF boot, but the exact image hash is unverified; always back up your stock ROM first. If a board fails to POST or hangs on a code, use an SPI programmer to write the full 16MB `.ROM` or original backup (never flash an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`QD3V20ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`QD3V20ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\QD3V20\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\QD3V20\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. Sweet-spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1/PL2 Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Pkg C0/C1`, `Above 4G` + `ReBAR` enabled, `CSM` disabled** (`*_DEF` keeps stock conservative defaults). Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps), with an OC Mailbox guard `<= 1000 mV`.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `Pkg C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`QD3V20ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`QD3V20ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`QD3V20ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`QD3V20ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB image**: Copy [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin) to the current directory and run `fptw64.exe -f X9QD3003.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the official Angxun `X99-QD3 V2.0_003_2026-10-13` base package (submitted/uploaded by Bilibili user AngelDiDi777, archived as `X9QD3003.bin`, `$FID = X9QD3003`, `V2.0`, `2026-10-13`, genuine C612 / Intel SPS `3.1.3.72`, `NCT5532D`, 16MB SPI) (verified for all FV/FFS checksums, LZMA headers & inner 4-byte section alignment, `UEFIExtract` 0 warnings, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, `audit-ffs`, `FV_MAIN` zero-shift packing, and byte-for-byte stock IFD/ME parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS / Zero-Shift Packing)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel SPS `3.1.3.72`) of both `QD3V20ZH.ROM` and `QD3V20ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin);
   * `FV[1]` (`FV_MAIN`) uses strict **zero-shift in-place `PAD (0xF0)` packing** (0 bytes moved for all untouched stock FFS), preserving every outer `0x13 DXE_DEPEX` and display mode configuration;
   * `AMITSE.efi` hardcoded top/bottom banners updated to `SnowMod-X99BIOS` (`SnowMod-QD3V20-v5.6`, preserving `%04x` / `%x.%02x.%04x`, syncing `DataDirectory[2].Size`, and recalculating PE CheckSum);
   * `SnowModBrandDxe` (`5A90D301`, v5.5) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-QD3V20-v5.6` / `01/01/2027`), Type 1 (`X99-QD3 V2.0 (SnowMod-X99BIOS)` / `SnowMod-QD3V20-v5.6`), Type 2 Version (`V2.0 / SnowMod-v5.5`), and the first Type 11 OEM string (`SnowMod-X99BIOS | Build: SnowMod-QD3V20-v5.6 | https://github.com/snow930/SnowMod-X99BIOS`) at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model**;
   * `SnowModGopLogoDxe` (`5A90D302`) adaptive GOP boot logo: stock `7BB28B99` Legacy Logo is replaced in-place with an exact-size `FFS_PAD (0xF0)`, and the new driver is appended to the free tail of `FV[1]`, rendering an 8-bit BMP at the highest available physical GOP mode with zero changes to `AMITSE`.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` while keeping `x-UEFI-AMI` language packages byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and `[Above 4G Decoding]` anti-garble warning;
   * Built a **924-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 S3 Resume + 3-Site `PpmInitialize` Patch**
   * Injected `A134C001` v5.6 (`Qd32A134Dig`) tailored to `IntelSetup` (`0x17EC` bytes: `OverClocking Feature = 0x163F`, `PL1 Val/En/Tau = 0x13D6/0x13D8/0x13D9`, `PL2 Val/En = 0x13DD/0x13DC`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) Voltage Offset/Prefix = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`, `SVID Support/Voltage = 0x16AE/0x16AF`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` v5.6 into `FV[2]` free `PAD` for full S3 resume state restoration;
   * Applied the 3-site anti-overwrite patch to `PpmInitialize (3FFCAE95)` with recalculated PE `CheckSum` and preserved outer `DXE_DEPEX`.
4. **Hidden OC Menu Unlock**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`; stock `Memory Timings & Voltage Override (0x0081)` remains open.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked Trailing `MPDT`)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from microcode region `17088572`, compacting forward to keep `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, keeping `MPDT` strictly locked at the stock tail `ffs_end - 0x10` and updating `FIT` (`@0xD90000`, vacated slot cleared to `0xFF`, all non-microcode `Type 0x02/0x07/0x08/0x0A` entries preserved).
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Verified that this board's `Setup` VarStore length is `0x7E`, and the stock `PciBus (3C1DE39F)` natively contains the PCIe ExtCap `0x15` Resizable BAR engine, reading `Setup[0x48]` (`Above 4G Decoding`) and `Setup[0x49]` (`Re-Size BAR Support`);
   * All 4 default storages sync `Above 4G Decoding` and `Re-Size BAR Support` to `Enabled` and `CSM` to `Disabled` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), so no `ReBarState.exe` is needed after clearing CMOS.
7. **Full 4-Store Default Sync + `_DEF` Stock-Defaults Companion**
   * Synced `FV[0] StdDefaults` (including active NVRAM tail alignment), `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1`), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B`): `ACPI Sleep State = S3 (Suspend to RAM)` (`0x002A=2`), `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Boot Option Filter = UEFI only` (`0x0079=2`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C0/C1` (`0x006C=0`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe L1 Substates = Disabled` (`0x0281=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `IA/CLR/SA Offset Prefix = [-]` (`0x1667/0x16A2/0x16A7=1`);
   * v5.6 sweet-spot fields: `PL1 Ovrd = Enabled` (`0x13D8=1`), `PL1 Val = Auto (0)` (`0x13D6=0`), `PL1 Tau = 56s` (`0x13D9=0x38`), `Core Voltage Offset = 30 mV` (`0x1665=30`), `CLR Voltage Offset = 20 mV` (`0x16A0=20`), `SA Voltage Offset = 0 mV` (`0x16A5=0`);
   * **`QD3V20ZH_DEF_8M.bin` / `QD3V20ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the 4 default storages above back to stock factory defaults (`0 mV`, `1.0x/1.2x TDP`, `Tau=1s`, CSM enabled, Above 4G/ReBAR disabled, etc.).

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Angxun-X99-QD3-V2.0/
├─ QD3V20ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ QD3V20ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ QD3V20ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ QD3V20ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ 微码开关工具.bat          # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md              # Chinese & English documentation
└─ 原厂底包/
   └─ X9QD3003.bin                       # Stock 16MB base image ($FID = X9QD3003, V2.0 / 2026-10-13 official)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD3V20ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `fce598d8a53c73ebd7eb1d443b2291c1` | `067d38e282e043dd7c7f1abf5339d86803258e970fe26193e43ef67ae78ce0aa` |
| **`QD3V20ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `8df4397b0a9d2c3dbe0bc13d00159d88` | `e157b7d72067f8aae5b1b82cfb5ba612019b39eacb2f01e91426d085d20cfa62` |
| **`QD3V20ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `f5944c9c135730324b2bfb9ae9be9f36` | `5f53b869c3a80889fce32e2612ad347649804c8b2952863dfaf6c5bd66314a2b` |
| **`QD3V20ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `c4c586de31f5a8f28a1afcc2605f8962` | `339eceb9c3e4a1423f44371d393b18fc0ed1ab49ab9b5b773c6a997b1bcdc2d1` |
| [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin) | `16,777,216` | Stock 16MB base image (`X9QD3003`, V2.0 / 2026-10-13 official) | `f23f48dfafa09da20e373264b37079f9` | `286a7b580b64c60cb785d77a7f9c0f922cdb2a59d41d27c0fe3ad867fb7a28f5` |

</details>
