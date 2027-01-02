# KOENAO ZX-99EV3 V2.0 (Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `EV3V2ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `EV3V2ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: KOENAO `ZX-99EV3 V2.0` (C612, 4×DDR4 2+2 layout, `$FID = 99EV3408`, AMI 5.11 `2024-08-29`, SIO `NCT5532D`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Koenao-X99-EV3-V2.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip) · [📄 Stock 16MB Base Backup](原厂底包/ZX-99EV3_V2.0.rom) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-99EV3 V2.0` stock 16 MB firmware [`原厂底包/ZX-99EV3_V2.0.rom`](原厂底包/ZX-99EV3_V2.0.rom) (distinct from earlier `V1.51 / A9EV3403` in [`Koenao-X99-EV3/`](../Koenao-X99-EV3/README.md) and `V1.23` in [`Koenao-X99-EV3-V1.23/`](../Koenao-X99-EV3-V1.23/README.md)—do NOT cross-flash). **No manual external EFI driver setup required**—after flashing, you can directly tune Core/Cache/SA three-rail undervolting and all-core turbo right inside the full Chinese UI, with native ReBAR enabled out of the box.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5.6 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; completely preserves stock `FV_BB` and E5 v4 `0x0406F1 rev 0x0B000036` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `915`-glyph (`103` narrow + `812` wide) `SimSun 16px` bitmap font from scratch with **0 missing glyphs**, plus custom SnowMod branding and a `568×151` grayscale boot logo.
- 🚀 **Stock Native ReBAR Out of the Box**: Completely preserves the stock native `PciBus` ReBAR engine (`Setup[0x1D]` / `Setup[0x1E]`) and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Removes hide restrictions on `超频设置` (`0x03F0`), `页面策略` (`0x007D`), `内存训练` (`0x007E`), and `XE 倍频限制` (`0x0381`), and adds the **`内存时序与电压手动调节` (`0x0081` / `Memory Timings & Voltage Override`)** entry inside `内存设置` (`Memory Configuration`) with synchronized `$SPF` offsets.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; also includes the **`EV3V2ZH_DEF`** Stock-Defaults companion edition for legacy non-GOP GPUs and dual-GPU display troubleshooting.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, `UEFIExtract`, and `ifrextractor` static audits are complete; real-hardware feedback is pending). Before flashing, verify your board model is **KOENAO `ZX-99EV3 V2.0` (`$FID = 99EV3408` / `NCT5532D`)** and never cross-flash with `V1.51` / `V1.23`.
> 2. **Choose `[1]` or `[2]` When Flashing? (Must-Read for Dual-GPU / Legacy GPU Users)**:
>    - **`[1]` Sweet-Spot Defaults Edition (`EV3V2ZH_8M.bin` / `EV3V2ZH.ROM`, recommended for modern UEFI GOP GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`EV3V2ZH_DEF_8M.bin` / `EV3V2ZH_DEF.ROM`, legacy GPU / dual-GPU compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy or non-GOP display GPUs (such as older R5 240 / R9 models) that black-screen when CSM is disabled**.
>    - **Dual-GPU (e.g., `CMP 40HX + R5 240`) Slot Tip**: After flashing and clearing CMOS, **install the display card with video outputs (`R5 240`) in primary PCIe slot 1 and the headless `CMP 40HX` mining card in the secondary slot**; if `R5 240` lacks pure UEFI GOP support and causes a black screen on the Sweet-Spot edition, flash **`[2]` Stock-Defaults Edition** instead (or temporarily use a GOP-capable GPU to enter BIOS and enable CSM).
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`一键刷写BIOS.bat`** → Run as administrator (automatically verifies `8388608` bytes, backs up the existing region, and performs read-back verification after flashing without touching IFD/ME).
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\EV3V2\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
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
   - The first 8 MB IFD/ME (`0x000000..0x7FFFFF`) and entire `FV_BB` (`0xDA0000..0xFFFFFF`) are byte-for-byte identical to stock [`原厂底包/ZX-99EV3_V2.0.rom`](原厂底包/ZX-99EV3_V2.0.rom); completely preserves `NCT5532D` Super I/O, onboard LAN/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer bars in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); boot Logo (`7BB28B99`) updated to a matching `568×151 1bpp` grayscale BMP; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-EV3-V2.1`) to update SMBIOS Type 0/1/2/11.
2. **`A134C001` v5.6 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5.6 (`VariableWrite AND CpuCsrAccess` DEPEX) targeting this board's `IntelSetup` (total length `0x17CA`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A6`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely matched and patched at 3 sites against `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` locking.
3. **Native ReBAR + IFR Unlocks & `$SPF` Offset Shifting + 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (ExtCap `0x15 @ 0xD6C2`, reading `Setup[0x1D]` / `Setup[0x1E]`) and is left untouched.
   - Unlocked `0x03F0` (`12 06 D4 13 00 00 → FF 00`), `0x007D`, `0x007E`, and `0x0381`, inserted a 15-byte `EFI_IFR_REF` in `Form 0x0004` to expose **`0x0081` (Memory Timings & Voltage Override)**, and shifted 2,111 Platform IFR pointers and the length table (`0x761BC`) in `$SPF` (`FE612B72`) by `+15` bytes.
   - **`SnowMod-EV3-V2.1` Fix Note**: Restored missing `0x18` Freeform Subtype GUID and `0x15` UI section wrappers inside `$SPF` (`FE612B72`) with exact LZMA uncompressed length, fixed `A134C001` little-endian `DEPEX`, and synced active NVRAM tails.
   - Synchronized `FV[0]/FV[1] StdDefaults` plus active `Setup`/`IntelSetup` tail nodes (precisely skipping the 6-byte shadow `Setup`), `9221315B`, `$SPF`, and `Setup/Platform` IFR (Sweet-Spot edition enables `Above 4G` / `Re-Size BAR`, disables `CSM`, sets OpROM `UEFI`, enables `OverClocking Feature`, disables `Overclocking Lock`, presets `C2`, and disables `C3/C6`/`PCH DMI ASPM`).
4. **Stock Microcode Verification**
   - Stock `FV_BB` and `FIT` already contain no `0x000306F2` microcode, holding only `0x000406F0`, `0x000406F1 rev 0x0B000036` (E5 v4), `0x000306F0`, `0x000306F1`, and `MPDT`, which are kept completely intact.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-X99-EV3-V2.0/
├─ EV3V2ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ EV3V2ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy/dual-GPU compatible)
├─ EV3V2ZH.ROM                         # Sweet-Spot 16MB full image
├─ EV3V2ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS flash scripts
├─ 微码开关工具.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                # SnowModBrandDxe.c / .efi
├─ README.md
└─ 原厂底包/
   └─ ZX-99EV3_V2.0.rom                # Stock 16MB base image ($FID = 99EV3408)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`EV3V2ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `6b01bedb3e1ebba0d8af855d15bb4947` | `d70c21d1e1b7fd93c0c794871a9dbaafb70ccdb8cc8e56b770da3f465f94ff0c` |
| **`EV3V2ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `6cfc80b7ecb024cce633402e5b87f496` | `03da5e50333b7c9ed066604d56de878d614e27ae03fed72b9a1754ef8463543c` |
| **`EV3V2ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `cf56c945e3af1b3c933b709e8efbe2c0` | `16c7fcd86dd88da1257a46b7a7f3bf731df793b54c7c674cf473e0310124d006` |
| **`EV3V2ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `938c483bc53c0e0e3b08bf0b1de721fe` | `639ac364bd51a819dd742f21dc3cb52bcde2ddb717b0b50d980b292638619606` |
| [`原厂底包/ZX-99EV3_V2.0.rom`](原厂底包/ZX-99EV3_V2.0.rom) | `16,777,216` | Stock 16MB base image (`99EV3408`) | `57df71ed31e82dfde4d856b25106b397` | `1dbdc07afb687ae321a6a3710f63772370552630f679a4070b0d4e82dd5fb33c` |

</details>
