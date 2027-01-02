# KOENAO ZX-X99D3 V2.0 (`X99D3201` Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `XD3201ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `XD3201ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: KOENAO `ZX-X99D3 V2.0` (`$FID = X99D3201`, 2025-10-13 factory version, C612 chipset / Quad-channel DDR3 / SIO `NCT6796D`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip) · [📄 Stock 16MB Base Backup](原厂底包/ZX99D3.rom) · [🔗 Requested in Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-X99D3 V2.0` stock 16 MB hardware dump [`原厂底包/ZX99D3.rom`](原厂底包/ZX99D3.rom) (`$FID = X99D3201`, 2025-10-13) provided by a user in [Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10). **No manual external EFI driver setup required**—after flashing, you can directly tune Core/Cache/SA three-rail undervolting and all-core turbo right inside the full Chinese UI, with native ReBAR enabled out of the box.

> [!NOTE]
> This repository also provides a build based on the **2026-09-17 public release (`$FID = JX9D3205`)** in [`Koenao-ZX-X99D3-V2.0`](../Koenao-ZX-X99D3-V2.0/README.md). If your board's factory BIOS is **2025-10-13 (`X99D3201`)**, we recommend flashing the **`XD3201ZH`** firmware series in this directory, tailored directly to your original machine base.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5.6 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000036` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `904`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine (`Setup[0x36]` / `Setup[0x37]`) and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Removes hide restrictions on `超频设置` (`0x03F0`), `页面策略` (`0x007D`), `内存训练` (`0x007E`), and `XE 倍频限制` (`0x0381`), and inserts the **`内存时序与电压手动调节` (`0x0081` / `Memory Timings & Voltage Override`)** entry inside `内存设置` (`0x0004` / `Memory Configuration`) with all 2,111 `$SPF` pointers synchronized.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; also includes the **`XD3201ZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP mining cards such as CMP 40HX / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, and `audit-ffs` static audits are complete; real-hardware feedback is pending). Before flashing, verify your board model is **KOENAO `ZX-X99D3 V2.0` (`$FID = X99D3201` / `NCT6796D`)**.
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`XD3201ZH_8M.bin` / `XD3201ZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`XD3201ZH_DEF_8M.bin` / `XD3201ZH_DEF.ROM`, legacy GPU / mining-card mixed-slot compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs / CMP mining cards in the primary slot that black-screen when CSM is disabled**.
>    - 💡 **Dual-GPU Mixed-Slot Tip** (e.g., `R5 240 + CMP 40HX`): When using the Sweet-Spot edition with CSM disabled, install the UEFI GOP-capable display GPU in the first primary PCIe x16 slot and the 40HX in a secondary slot; since the 40HX VBIOS itself does not support ReBAR, GPU-Z reporting ReBAR as unsupported on it is normal, and Code 43 on unlocked 40HX drivers is a GPU-side driver patch limitation.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`一键刷写BIOS.bat`** → Run as administrator (automatically verifies `8388608` bytes, backs up the existing region, and performs read-back verification after flashing without touching IFD/ME).
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\XD3201\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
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
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` for quad-channel DDR3 |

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
   - The first 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`原厂底包/ZX99D3.rom`](原厂底包/ZX99D3.rom); completely preserves `NCT6796DPeiInit`, `GenericSio`, `SioDxeInit`, onboard LAN/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer bars in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-XD3201-V11`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
2. **`A134C001` v5.6 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5.6 (`VariableWrite AND CpuCsrAccess` DEPEX) targeting this board's `IntelSetup` (total length `0x17CA`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A6`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely matched and patched at 3 sites against `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` locking.
3. **Native ReBAR + IFR Unlocks & `$SPF` Offset Shifting + 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (reading `Setup[0x36]/[0x37]`) and is left untouched.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`, inserted a 15-byte `EFI_IFR_REF` in `Form 0x0004` to expose **`0x0081` (Memory Timings & Voltage Override)**, and shifted 2,111 Platform IFR pointers and the length table (`0x7D23C..0x7D264`) in `$SPF` (`FE612B72`) by `+15` bytes.
   - Synchronized `FV[0]` + `FV[1]` `StdDefaults` (primary/backup dual NVRAM mirrors) plus `FV[1]` active `Setup`/`IntelSetup` list tail nodes (ensuring settings take effect on first boot after flashing even without clearing CMOS) + `9221315B` (skipping the 6-byte shadow `Setup`) + `$SPF` (including explicit `ReBAR` `ndef=2` and `CSM/Storage/Video` `ndef=1` table entries) + `Setup/Platform` IFR (including explicit `0x5B` `EFI_IFR_DEFAULT`, inverted `Overclocking Lock = 1`, and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0406F0`, `0x0406F1 rev 0x0B000036` (E5 v4), `0x0306F0`, `0x0306F1`, and `MPDT` (`0xEDF7F0`), and cleared `FIT[5]`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-ZX-X99D3-V2.0-X99D3201/
├─ XD3201ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ XD3201ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ XD3201ZH.ROM                         # Sweet-Spot 16MB full image
├─ XD3201ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS flash scripts
├─ 微码开关工具.bat            # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ 原厂底包/
   └─ ZX99D3.rom                        # Stock 16MB backup base image ($FID = X99D3201, 2025-10-13)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`XD3201ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `b765b9ad7b34dc9f03a2641ba5dcc027` | `903bb7019c6f6e9a98716cd83a2417bf8c8d9f184721a56a08fce0425bddd4dd` |
| **`XD3201ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `3d765ef8a6740c647ca23be6b70475b8` | `46c4f95665884d6cd57da0b0d049839c00c3cb5bfa33123458ca40e019bdd282` |
| **`XD3201ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `24d3dbd3712eef8495092a6a64f71be2` | `f4d304c665980229b5c3e4b7d25d66146a1fced015384629bcb9bc23ba6b8a85` |
| **`XD3201ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `d2c7831f8995bfcc6940a39016362135` | `7e4110a7090da32a495046fc3a3e44eaa8f7ab4fab1cf2af241f0ef246df0b62` |
| [`原厂底包/ZX99D3.rom`](原厂底包/ZX99D3.rom) | `16,777,216` | Stock 16MB backup base image (`X99D3201`) | `3dc2fa7ca9cfd6b0e32feab217650893` | `d4f53b634dd4f627cd298f3c7f5d5e537d713907e671323496d054eae4218d85` |

</details>
