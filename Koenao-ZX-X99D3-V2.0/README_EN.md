# KOENAO ZX-X99D3 V2.0 (Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `ZXD3V2ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `ZXD3V2ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: KOENAO `ZX-X99D3 V2.0` (`$FID = JX9D3205`, 2026-09-17 vendor public release, SIO `NCT6796D`, 16 MB SPI Flash)
> **Verification Status**: ✅ Community-tested (Bilibili user [大西瓜没你甜](https://www.bilibili.com/video/BV1mQCqz5ExC) confirmed 8M Sweet-Spot build `JX9D3205` flashed and running normally; note: isolated reports mentioned missing memory timing menu or garbled BIOS UI on differing revisions—verify `$FID = JX9D3205` and keep a backup)
>
> [Discussion #23](https://github.com/snow930/SnowMod-X99BIOS/discussions/23) — Screenshots from nihaoya29 show the ZX-X99D3 V2.0 (`JX9D3205`) running Windows 10 22H2 with SnowMod-X99BIOS, an E5-2696 v3, 4×8 GB DDR3-1600 and an Intel Arc A770 16 GB. GPU-Z shows ReBAR enabled.
> **Quick Entry**: [📦 Download One-Click Flash Kit (Koenao-ZX-X99D3-V2.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip) · [📄 Stock 16MB Base Backup](原厂底包/JX9D3205.bin) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-X99D3 V2.0` stock 16 MB public image [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin). **No manual external EFI driver setup required**—after flashing, you can directly tune Core/Cache/SA three-rail undervolting and all-core turbo right inside the full Chinese UI, with native ReBAR enabled out of the box.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5.6 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000036` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `912`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom SnowMod branding and a `568×151 4bpp` graphic boot logo.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine (`Setup[0x36]` / `Setup[0x37]`) and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Removes hide restrictions on `超频设置` (`0x03F0`), `页面策略` (`0x007D`), `内存训练` (`0x007E`), and `XE 倍频限制` (`0x0381`), and adds the **`内存时序与电压手动调节` (`0x0081` / `Memory Timings & Voltage Override`)** entry inside `内存设置` (`Memory Configuration`) with synchronized `$SPF` offsets.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; also includes the **`ZXD3V2ZH_DEF`** Stock-Defaults companion edition for legacy non-GOP GPUs.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Model Verification & Community Feedback**: This firmware is **✅ Community-tested** (Bilibili user [大西瓜没你甜](https://www.bilibili.com/video/BV1mQCqz5ExC) confirmed 8M Sweet-Spot `JX9D3205` working normally; isolated reports noted missing memory timings or garbled BIOS UI on other board revisions). Before flashing, verify your board matches **KOENAO `ZX-X99D3 V2.0` (`$FID = JX9D3205` / `NCT6796D`)** and keep a stock backup.
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`ZXD3V2ZH_8M.bin` / `ZXD3V2ZH.ROM`, recommended for modern GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`ZXD3V2ZH_DEF_8M.bin` / `ZXD3V2ZH_DEF.ROM`, legacy GPU compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy or non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`一键刷写BIOS.bat`** → Run as administrator (automatically verifies `8388608` bytes, backs up the existing region, and performs read-back verification after flashing without touching IFD/ME).
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\ZXD3V2\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Beginner Undervolting Guide
1. After flashing and rebooting, **power off and clear CMOS** (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and reboot).
2. Sweet-spot builds default to `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1` (`*_DEF` keeps `0 mV`); to undervolt for lower temps, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` with large/quad-channel RAM |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Stock Hardware Base & SnowMod 3-Layer Branding**
   - The first 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin); completely preserves `NCT6796DPeiInit`, `GenericSio`, `SioDxeInit`, onboard LAN/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer bars in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); boot Logo (`7BB28B99`) re-rendered to match the stock `568×151 4bpp` pure-black-background grayscale BMP; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-ZXD3V2-V10`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
2. **`A134C001` v5.6 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5.6 (`VariableWrite AND CpuCsrAccess` DEPEX) targeting this board's `IntelSetup` (total length `0x17CA`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A6`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely matched and patched at 3 sites against `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` locking.
3. **Native ReBAR + IFR Unlocks & `$SPF` Offset Shifting + 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (ExtCap `0x15 @ 0xD6C2`, reading `Setup[0x36]/[0x37]`) and is left untouched.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`, inserted a 15-byte `EFI_IFR_REF` in `Form 0x0004` to expose **`0x0081` (Memory Timings & Voltage Override)**, and shifted 2,111 Platform IFR pointers and the length table (`0x7E3B0`) in `$SPF` (`FE612B72`) by `+15` bytes.
   - Synchronized `FV[0] StdDefaults` + `9221315B` (precisely skipping the 6-byte shadow `Setup`) + `$SPF` (including explicit `ReBAR` `ndef=2` and `CSM/Storage/Video` `ndef=1` table entries) + `Setup/Platform` IFR (including inverted `Overclocking Lock = 1` and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0406F0`, `0x0406F1 rev 0x0B000036` (E5 v4), `0x0306F0`, `0x0306F1`, and `MPDT`, and cleared `FIT[5]`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-ZX-X99D3-V2.0/
├─ ZXD3V2ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ ZXD3V2ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU compatible)
├─ ZXD3V2ZH.ROM                         # Sweet-Spot 16MB full image
├─ ZXD3V2ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS flash scripts
├─ 微码开关工具.bat            # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ 原厂底包/
   └─ JX9D3205.bin                      # Stock 16MB public base image ($FID = JX9D3205)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3V2ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `44fd6a3f4d956a5d8da042bff8ef1e6f` | `bb33c52c69edfc0a9d2cd49abbc6980689f99bece7269f3357ff2935343ed82e` |
| **`ZXD3V2ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `911a93da1e4562230cffaafc7c034ac5` | `6a9915ba85ce80a493890f1bbb10e1f34326fd78066153e62b371a1808219e77` |
| **`ZXD3V2ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `538fc86289f25a9a4cd2fa8128b0e128` | `f09e56c7d18438451d458295d86d6d0462ce3b41b139ceed0a9ea937dcd08a8a` |
| **`ZXD3V2ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `365cdbf2eb3f7ce77b78374f36e13b4e` | `747e4d8da73e2c93daf41e5c0baed744b33b1960e7ffb1c82766e30ee5a09b46` |
| [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin) | `16,777,216` | Stock 16MB public base image (`JX9D3205`) | `efbd3cdd51324baf3659ffd4da4c3d91` | `7978d1d778d4dc53a414bab68598b0c024d394ce933f3edaf6e1b81355bcaab5` |

</details>
