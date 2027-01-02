# HUANANZHI X99-8M-T V1.3 (`X98MT005` Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `8MTZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `8MTZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI `X99-8M-T V1.3` (`$FID = X98MT005`, `12/01/2022` factory base, ME `9.1.30.1008` / `PCHSTRP0 = 0x0020D7A2` / DDR3 / `NCT5532D` + `ALC897`, 16 MB SPI Flash)
> **Verification Status**: ✅ Community-tested (GitHub user [qianyexiuci](https://github.com/snow930/SnowMod-X99BIOS/discussions/65) check-in: E5 2666 V3 + ADATA DDR3 2133MHz 8G×2 (running at 1866MHz) + AMD RX570 4G, Windows 10 22H2 UEFI, Sweet-Spot Default booted, all-core turbo, GPU-Z Resizable BAR enabled)  
> **Quick Entry**: [📦 Download One-Click Flash Kit (Huananzhi-X99-8M-T-V1.3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8M-T-V1.3/Huananzhi-X99-8M-T-V1.3-flash-kit.zip) · [📄 Stock Base Backup](原厂底包/8MTV13.bin) ｜ [中文说明](README.md)

Deeply customized from the official HUANANZHI `X99-8M-T V1.3` (`12/01/2022`, ALC897, Graphic Logo) stock 16 MB firmware [`原厂底包/8MTV13.bin`](原厂底包/8MTV13.bin) (`$FID = X98MT005`). Preserves the stock graphic boot logo, `NCT5532D` Super I/O, and `ALC897` audio initialization while adding native ReBAR, bilingual Chinese menus, and v5.1 3-rail undervolting + all-core turbo.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.6`)**: Built-in `A134C001` v5.6 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `907`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box**: Transplanted native `PciBus` ReBAR engine from `X99-TF V3.0` with `Setup` buffer size (`0x7D`) and both `Above 4G` / `ReBAR` policy reads relocated to `Setup[0x47]` and enabled by default—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks both `SuppressIf` and `GrayOutIf` gates on `OverClocking Feature` (`0x03F0`), unlocks `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `XE Ratio Limit` (`0x0381`), and inserts **`Memory Timings & Voltage Override` (`0x0081`)** into `Memory Configuration` (`0x0004`) with full `$SPF` synchronization.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets inverted `Overclocking Lock` to Disabled, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; Also includes the **`8MTZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Community-Tested Notice**: Strictly for **HUANANZHI X99-8M-T V1.3** (DDR3, `$FID = X98MT005`, `12/01/2022`, ME `9.1.30.1008`). Now **✅ Community-tested**; although all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, `UEFIExtract`, and `audit-ffs` static audits have passed, still verify your exact board model and keep a stock backup. **NEVER cross-flash onto DDR4 X99-8M-F or other HUANANZHI X99 boards!**
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`8MTZH_8M.bin` / `8MTZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`8MTZH_DEF_8M.bin` / `8MTZH_DEF.ROM`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\8MT\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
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
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` |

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

1. **Stock Hardware Base & SnowMod Branding**
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-identical to [`原厂底包/8MTV13.bin`](原厂底包/8MTV13.bin); preserves stock graphic splash logo (`7BB28B99`), `NCT5532D`, `ALC897`, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-8MT-V13-v5.6`).
2. **`A134C001` v5.6 + 3-Site `PpmInitialize` + `A134S3Pei`**
   - Injected `A134C001` v5.6 targeting `IntelSetup` (`0x17CB` layout) with little-endian DEPEX.
   - Patched `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) at all 3 sites; injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFEADD48`; `Setup[0x2A]` kept at `0` because stock IFR only exposes `Suspend Disabled`).
3. **Transplanted Native ReBAR + IFR Unlocks & `$SPF` Sync + 4-Store Defaults**
   - Transplanted `TF V3.0` native `PciBus` (`3C1DE39F`), relocated `Setup` buffer size (`0x53 -> 0x7D`), remapped all 33 `Setup` offsets, and bound both `Above 4G` and `ReBAR` reads to `Setup[0x47]`.
   - Unlocked `0x03F0` (including `GrayOutIf`), `0x007D`, `0x007E`, and `0x0381`, inserted 15B `EFI_IFR_REF` (`QID=0x2852`) for `Form 0x0081` (`Memory Timings & Voltage Override`) and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`; synced all 4 default stores (including inverted `Overclocking Lock = 1`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1`, `0x0406F0`, **E5 v4 `0x0406F1 rev 0x0B000038`**, `MPDT`, and `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Huananzhi-X99-8M-T-V1.3/
├─ 8MTZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ 8MTZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ 8MTZH.ROM                         # Sweet-Spot 16MB full image
├─ 8MTZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS flash scripts
├─ 微码开关工具.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ 原厂底包/
   └─ 8MTV13.bin                       # Stock 16MB base image ($FID = X98MT005)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`8MTZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `aafbc15dc9af5cc3d2e21e259dbf56bf` | `90aebeafeb622fa938e55a27c6549e8ba7b22a4d4161e1ac1e7e4ae2a5c180a3` |
| **`8MTZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `0d1348837e3e62c6d7d6ede4deaf0211` | `85676e080cac34b69d25fabd68da3715064f4acfbe6fc566d302c06b613b363b` |
| **`8MTZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `f73b4d5da9f0ba4cd879c71e0247c743` | `740a2bc1b1332781371e4766ce6bf07bb1001dd5294a16795bdf7607ecaba427` |
| **`8MTZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `fe1a00df478e367eaae8b34b167f8bcf` | `fcc164fc49faba4224a1163f5484e43c07a36650a856585e491f188fc6b04138` |
| [`原厂底包/8MTV13.bin`](原厂底包/8MTV13.bin) | `16,777,216` | Stock 16MB base image (`X98MT005`) | `d6891fa9de5b152aa62641e237bbeddb` | `4d227726d2fd216845742d536b49d8cc7c664e16ef792310f028758879c645f8` |

</details>
