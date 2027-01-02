# Angxun ANGXUN X99-A3 V1.2 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `A3V12ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `A3V12ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Angxun ANGXUN `X99-A3 V1.2` (`$FID = X99A3004`, 2024-03-14, SMBIOS `INTEL / X99-A3 / V1.2`, SIO `NCT5532D`, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Not yet hardware-tested (completed full firmware structure, checksum, bitmap font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits; pending real-hardware power-on feedback)  
> **Quick Entry**: [📦 Download One-Click Flash Kit (Angxun-X99-A3-V1.2-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip) · [📄 Stock 16MB Base Backup](原厂底包/X99A3004.bin) ｜ [中文说明](README.md)

Deeply customized from the Angxun `X99-A3 V1.2` stock 16 MB base image [`原厂底包/X99A3004.bin`](原厂底包/X99A3004.bin). **No manual external EFI driver needed** — once flashed, you can directly tune Core/Cache/SA 3-rail undervolting and all-core turbo unlock inside the localized UI, with native ReBAR enabled out of the box.

---

## ✨ What Does This Flash Bring?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5.6 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Cache (CLR) / System Agent (SA)** `[-]` negative voltage offsets (`5–110 mV`) and synchronizing IFR PL1/PL2 with PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000038` microcode.
- 🌐 **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Built a `920`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 terminology blacklist hits, customized with SnowMod branding and a `568×151 4bpp` graphic logo.
- 🚀 **Factory Native ReBAR Out-of-the-Box**: Preserves the factory native `PciBus` ReBAR engine (`Setup[0x47]` / `Setup[0x48]`) enabled by default, taking effect automatically after clearing CMOS — **no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked (Including Anti-Grayout)**: Unlocks the outer `SuppressIf` and inner `GrayOutIf (0x13D5==1)` gating on `超频设置` (`OverClocking Feature`, `0x03F0`), and unlocks `页面策略` (`Page Policy`, `0x007D`), `内存训练` (`Memory Training`, `0x007E`), and `XE 倍频限制` (`XE Ratio Limit`, `0x0381`) (the `0x0081` timing/voltage menu is already open in stock under `Form 0x0004`).
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Edition Choice**: Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C-State limit to `C2`, and disables `C6` / `PCH DMI ASPM` / `PCIe RP1~8 L1 Substates`; also provides **`A3V12ZH_DEF`** Stock-Defaults companion edition for non-GOP legacy GPUs.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font, `audit-ffs`, and `capstone` disassembly audits have passed; hardware feedback pending). Confirm your board is **Angxun `X99-A3 V1.2` (`$FID = X99A3004` / `NCT5532D`)** before flashing.
> 2. **Choose `[1]` or `[2]` When Flashing**:
>    - **`[1]` Sweet-Spot Default Edition (`A3V12ZH_8M.bin` / `A3V12ZH.ROM`, recommended for modern GPUs)**: Disables CSM by default, enables Above 4G and native ReBAR, and applies turbo/C-State/ASPM/L1 tuning.
>    - **`[2]` Stock-Defaults Edition (`A3V12ZH_DEF_8M.bin` / `A3V12ZH_DEF.ROM`, legacy GPU compatible)**: Keeps all modded features and Chinese–English menus while restoring all 4 default stores to factory defaults (CSM enabled, Above 4G/ReBAR disabled), **specifically for legacy / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`一键刷写BIOS.bat`** → **Run as administrator** (automatically verifies `8388608` bytes, backs up the original BIOS, and performs read-back verification after flashing without touching IFD/ME).
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\A3V12\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Beginner Undervolt Guide
1. After flashing and rebooting, **disconnect power and clear CMOS** (or enter BIOS, press **`F3`** to load Optimized Defaults + **`F4`** to save and reboot).
2. Voltage offsets start safely at `0 mV` by default. To undervolt and reduce temps, enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)**:

| Setting (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Note |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, enabled by default) | Master switch for turbo unlock and voltage tuning |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent SA undervolt; stay conservative or leave `0` for large-capacity / quad-channel RAM |

> [!WARNING]
> **When tuning voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

1. **Factory Hardware Base & Three-Layer SnowMod Branding**
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`原厂底包/X99A3004.bin`](原厂底包/X99A3004.bin); preserves `NCT5532DPeiInit`, `GenericSio`, `SioDxeInit`, onboard NIC/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) top/bottom banners in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE `CheckSum` recalculated); boot Logo (`7BB28B99`) re-rendered as a factory-matching `568×151 4bpp` pure-black-background grayscale BMP; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-X99A3V12-V10`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
2. **`A134C001` v5.6 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5.6 (`VariableWrite AND CpuCsrAccess` DEPEX) matching this board's `IntelSetup` layout (total size `0x17CB`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A7`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely locates and patches the 3 sites of `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` lockup.
3. **Native ReBAR + IFR Unlocks & 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (ExtCap `0x15 @ 0xD73E`, reading `Setup[0x47]/[0x48]`) and is left untouched.
   - Simultaneously unlocked `0x03F0` (including `GrayOutIf 0x13D5==1`), `0x007D`, `0x007E`, and `0x0381` (`0x0081` is already open in stock).
   - Synchronized `FV[0] StdDefaults` + `9221315B` (precisely skipping the 6-byte secondary `Setup`) + `$SPF` (including `ReBAR` `ndef=2`, `CSM/Storage/Video` `ndef=1` explicit entries, and `PCIe RP1~8 L1 Substates`) + `Setup/Platform` IFR (including inverted `Overclocking Lock = 1` and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1`, `0x0406F0`, `0x0406F1 rev 0x0B000038` (E5 v4), and `MPDT`; updated `FIT[2..3]` and cleared `FIT[4]`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-A3-V1.2/
├─ A3V12ZH_8M.bin                       # Sweet-Spot 8MB BIOS-only region (Windows -bios preferred)
├─ A3V12ZH_DEF_8M.bin                   # Stock-Defaults 8MB BIOS-only region (legacy GPU compatible)
├─ A3V12ZH.ROM                          # Sweet-Spot 16MB full image
├─ A3V12ZH_DEF.ROM                      # Stock-Defaults 16MB full image
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS flash scripts
├─ 微码开关工具.bat            # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ 原厂底包/
   └─ X99A3004.bin                      # Stock 16MB base dump ($FID = X99A3004)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`A3V12ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `5c9312ed40dfaaec8415f414a1b36be5` | `a82ab1fc3cb631e577969f02c782bc37938ed9baa4bc1fee1c7396ea5978f6fb` |
| **`A3V12ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS Region only | `7d7138f2bd3694f29cfeb094f85f2b6e` | `c331d58eac113c2dadc9d836300cc89841b0a20888a376e0ddaab66f28d7781a` |
| **`A3V12ZH_DEF.ROM`** | `16,777,216` | Stock-Defaults 16MB full image (legacy GPU compatible) | `cef29ad677ad60014f08a485b51bfd1b` | `f06b1b4911f4bf26ec1138897cf3e9958ed924041a87c216108b3e8ca0086f15` |
| **`A3V12ZH_DEF_8M.bin`** | `8,388,608` | Stock-Defaults 8MB BIOS-only region (legacy GPU compatible) | `1bf4602240ec324608b4eddee4d96ed6` | `650af0d728100db024c2c2ac181ab2c7bd9e38f0d31097d289e49cc2cd707493` |
| [`原厂底包/X99A3004.bin`](原厂底包/X99A3004.bin) | `16,777,216` | Stock 16MB base dump (`X99A3004`) | `b905e3141015e644b5e69a55966e4e72` | `135693ec1a413adb0b81ef979b67857c40ee8e94eae8e09ff793dcf8541641e0` |

</details>
