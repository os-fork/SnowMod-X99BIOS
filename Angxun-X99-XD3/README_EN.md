# Angxun X99-XD3 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `XD3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `XD3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Angxun X99-XD3 V2.11 / V2.2 (single-socket DDR3, C612 SPS PCH, `PCHSTRP0 = 0x41209783`, `$FID = X9XD3003` (V2.11, `2026-05-07`) / `X9XD3004` (V2.2, `2026-12-14`, verified byte-identical IFD/ME/FIT/microcode/hardware drivers via full-ROM module diff), `NCT5532D`, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested (Bilibili user [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016), 12-22 21:35: "Angxun XD3 succeeded"; followed up at 23:59 about high voltage and AVX2 throttling)  
> **Never Cross-Flash**: DDR4 `X99-XD4` (`X9XD4001` / `X9XD4006`), desktop-PCH `X99-DS3` (`X9DS3009`), `X99-DS4`, `X99-QD3`, dual-socket `DD31` / `DD41` / `2D3`, `P3` / `P8D3` / `DM3`, or other non-`X9XD3003` / `X9XD3004` batches!
>
> [Discussion #63](https://github.com/snow930/SnowMod-X99BIOS/discussions/63) — jcss01 booted with sweet-spot defaults on an E5-2673 v3, 2×8 GB DDR3-1600 and an RX 580 2048SP. All-core turbo reached 3.1 GHz with ReBAR enabled.
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the already-localized **X99-XD3** BIOS base [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) (`V2.11 / MB-202605072026`) following the [X99-TF V3.0 Mod](../Huananzhi-X99-TF-V3.0/README.md) architecture. Completely preserves the base localization, bitmap font, and factory IFD/ME, replaces the stock boot Logo with the adaptive `SnowModGopLogoDxe` v2 minimal `SnowMod` Logo, and adds PowerCut power-limit spoofing, full-dynamic turbo unlock, 3-rail IA/CLR/SA independent undervolting (`v5.6 RC9`), and native ReBAR.

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Preserves the base Chinese UI and built-in 16px bitmap font with 0 missing glyphs across the firmware.
- **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting + S3 Resume**: Built-in **`A134C001 v5.6 (RC9)`** full-dynamic engine and **`A134S3Pei v5.6`**, supporting independent Core (IA), Ring/Cache (CLR), and Uncore (SA) negative offsets (`5–1000 mV`, `1 mV` steps), unlocked E5-16xx v3 / XE `OC_LOCK` safety handling, and Haswell-EP SVID `CC=0x07` single-shot anti-loop auto warm reset; automatically skips multiplier unlock and SVID PowerCut on E5 v4 CPUs while keeping dynamic voltage tuning.
- **Official Native Resizable BAR**: Base `PciBus` already supports ReBAR natively; the firmware enables `Above 4G` and `Resizable BAR` while disabling `CSM` by default. No `ReBarState.exe` needed, and it survives CMOS clears.
- **Out-of-the-Box Stability Tuning**: Sweet-spot defaults apply `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, and `C0/C1` with `C3/C6` disabled to prevent low-load droop freezes (`*_DEF` keeps `0 mV`, `1.0x/1.2x TDP`, `Tau = 1s` stock conservative defaults); hidden OC, memory timing, and `PP0` current-limit menus unlocked. Includes a Stock-Defaults edition image for legacy GPUs without GOP and MBR OS drives.
- **Win10/11 Microcode Safe Bypass**: Bundled with `微码开关工具.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Specs**: Confirm your board is **Angxun X99-XD3 V2.11 / V2.2** (single-socket DDR3, C612 SPS PCH, `PCHSTRP0 = 0x41209783`, `$FID = X9XD3003` / `X9XD3004`, `NCT5532D`, 16 MB SPI Flash) before flashing. **Never** cross-flash with DDR4 `X99-XD4` (`X9XD4001` / `X9XD4006`), desktop-PCH `X99-DS3` (`X9DS3009`), `X99-DS4`, `X99-QD3`, dual-socket `DD31` / `DD41` / `2D3`, `P3` / `P8D3` / `DM3`, or other non-`X9XD3003` / `X9XD3004` batches!
> 2. **Choose `[1]` or `[2]` Based on Your GPU & Partition Style**: For UEFI/GOP GPUs + GPT OS drives, select **`[1]` Sweet-Spot Default** (`XD3ZH_8M.bin`, CSM off, native ReBAR on, upgraded to **`SnowMod v5.6 RC9`** with **`FV_MAIN` zero-move `PAD (0xF0)` rebuild**, `A134C001 v5.6 RC9` + `A134S3Pei v5.6` + `SnowModGopLogoDxe` v2, 3-rail `5–1000 mV` undervolt, `PL1/PL2 = Auto` at `1.2x/1.4x` fused TDP). For legacy/mining/non-GOP GPUs, MBR OS drives, or when unsure, select **`[2]` Stock Defaults** (`XD3ZH_DEF_8M.bin`, keeps all modded features with CSM on, Above 4G/ReBAR off, `0 mV`).
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`一键刷写BIOS.bat`** (automatically backs up the original BIOS to `本机备份/<run>-BIOS备份.bin`), leaving factory IFD/ME and NIC MAC untouched for lower risk and easy rollback.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-XD3` folder in a **short ASCII-only path** (e.g., `D:\XD3\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, power off, disconnect AC power, and clear CMOS once — or reboot into BIOS, **Load Optimized Defaults**, and save & reboot.
2. At this point, the Sweet-Spot edition has already enabled `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `Resizable BAR 支持` (`Re-Size BAR Support`), disabled `CSM`, and applied `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, and `Package C0/C1 limit / C3 disabled / C6 disabled` (`*_DEF` keeps `0 mV`, `1.0x/1.2x TDP`, `Tau = 1s`, CSM on, Above 4G/ReBAR off).
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust undervolting and multipliers as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting; set to `禁用` (`Disabled`) to bypass all modifications |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or `36` | `0` automatically unlocks max all-core turbo; set a manual cap to reduce sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `30` ~ `65` / **`[-]`** | Sweet-spot defaults to `-30 mV`; start stress testing from `30–65 mV` (`5–1000 mV` range, `1 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = auto ceiling) | Stepping down 1–2 bins significantly improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `20` ~ `45` / **`[-]`** | Sweet-spot defaults to `-20 mV`; avoid undervolting cache too deeply with high-capacity RAM (`5–1000 mV` range, `1 mV` steps) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Factory-matching low-latency Package C-State; paired with C3/C6 disabled to prevent voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **When adjusting voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** Locked Xeon CPUs (E5-26xx v3, etc.) only apply negative offsets; selecting `[+]` is skipped (unlocked XE / E5-16xx v3 accept both directions — be cautious with positive voltage).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using an **E5 v4 processor**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify all-core turbo, IA/CLR negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`XD3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`XD3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`XD3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |
| Cannot enter BIOS (black screen/hang) or must clear CMOS every reboot to boot OS | Older pre-zero-move build (e.g. `v5.5` with shifted `FV_MAIN`, older GOP EDID matching, or `OC_LOCK` handling), aggressive undervolt, or CSM/GOP mismatch | Upgrade to the latest zero-move **`v5.6 RC9`** build (`XD3ZH_8M.bin`) and clear CMOS once; if it persists, flash **`XD3ZH_DEF_8M.bin`** first to isolate GOP/CSM/undervolt issues |

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`XD3ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: GPU-Z still shows Resizable BAR as `Disabled` in Windows?**
  - Confirm your GPU and driver support ReBAR (e.g., RTX 30/40, RX 6000/7000, Intel Arc, etc.) and that Windows boots in pure UEFI mode (`CSM` disabled, GPT OS drive).
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are both `启用` (`Enabled`) in BIOS. This build uses native ReBAR — do not run `ReBarState.exe`.
  - **Special Note for NVIDIA Turing GPUs (GTX 16xx / RTX 20xx / CMP 30HX / CMP 40HX)**: Turing stock VBIOS does not expose PCIe Extended Capability `0x15` (Resizable BAR), so even with `Above 4G` and `Re-Size BAR Support` enabled and `CSM` disabled on the board side, GPU-Z will still report `Resizable BAR enabled in BIOS: No` and `BAR1: 64 MB`. These GPUs require injecting [`terminatorul/NvStrapsReBar`](https://github.com/terminatorul/NvStrapsReBar):
    1. Open `XD3ZH_8M.bin` in **UEFITool 0.28.0 (non-NE)**, locate the `FV_MAIN` volume containing `PciBus` (GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`, approx. `1.34 MB` free space reserved at the end), right-click the last module in that volume (`A134C001`) → `Insert after...` to insert **`NvStrapsReBar.ffs`** (~13.3 KB), and save as a new image (e.g., `XD3ZH_8M_NvStraps.bin`).
    2. Back up your original BIOS before flashing; to roll back later, use `R` in `一键刷写BIOS.bat` to restore a verified local BIOS backup.
    3. In Windows, run `NvStrapsReBar.exe` as Administrator (enter `E` → `S` → `Q` in sequence; if ineffective after reboot, try `P` to set the PCI-side BAR size manually), and import the Turing ReBAR profile in [NVIDIA Profile Inspector](https://github.com/Orbmu2k/nvidiaProfileInspector) (`rBAR - Feature = 1`, `rBAR - Options = 1`, `rBAR - Size Limit = 0`; CMP 30HX users can also run `Setup_ReBar_CMP30HX.bat` from [`ngthaihoc/CMP30HXmodtoGEN2`](https://github.com/ngthaihoc/CMP30HXmodtoGEN2) to automate this and profile persistence).
    4. After rebooting, check **`BAR1`** expansion in GPU-Z `Advanced → PCIe Resizable BAR` or `nvidia-smi -q -d memory` (e.g., `8192 MiB` is typical for a 6 GB card; `BAR0` staying at `16 MB` is normal).
    5. **Notes**: Changing any BIOS setting automatically invalidates `NvStrapsReBar` and requires re-enabling it in Windows; disable `NvStrapsReBar` before swapping or adding GPUs; if an incompatible BAR size prevents POST, clear CMOS (or roll the BIOS date back by one year) to disable it and recover automatically.
- **Q: How do I roll back to my pre-flash backup or the original localized base image?**
  - **Restore pre-flash backup**: Use `R` in `一键刷写BIOS.bat` to restore a verified local BIOS backup.
  - **Restore original localized base image**: Copy [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) to the kit root directory and run `fptw64.exe -f X9XD3003_ZH_16M.bin`.
  - **Restore stock Win10/11 Intel microcode**: Run **`微码开关工具.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the already-localized **X99-XD3** BIOS base `X9XD3003_ZH_16M.bin` (`$FID = X9XD3003`, SMBIOS `INTEL / X99-XD3 / V2.11 / MB-202605072026`) following the [X99-TF V3.0 Mod](../Huananzhi-X99-TF-V3.0/README.md) architecture, completely preserving the base localized UI, bitmap font, factory IFD/ME, and SMBIOS/DMI info (stock boot Logo replaced by the adaptive `SnowModGopLogoDxe` v2 minimal `SnowMod` Logo).

1. **Factory Base + Full Localization & DMI/IFD/ME Preservation**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME, `PCHSTRP0 = 0x41209783`, C612 SPS) of `XD3ZH.ROM` is byte-for-byte identical to `X9XD3003_ZH_16M.bin`;
   - `V2.2` (`$FID = X9XD3004`, `2026-12-14`) has been verified against `X9XD3003_ZH_16M.bin` via full-ROM module diff: the 8 MB IFD/ME (`b5c3cc2c...2e5e46fe`), FIT/microcode table, `NCT5532D` Super-I/O, and all hardware drivers are byte-for-byte identical (differences are limited to `$FID`/SMBIOS/timestamps, English HII resources, and 2023 Secure Boot certificates). `X9XD3004` is registered in `compatibleFids` so V2.2 boards flash without triggering FID mismatch warnings;
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS data (`INTEL / X99-XD3 / V2.11 / MB-202605072026`), stock native ReBAR `PciBus`, all stock UEFI drivers, and the localized bitmap font (**0 missing glyphs across the firmware**);
   - **`FV_MAIN` Zero-Move `PAD (0xF0)` Rebuild (`2027-01-02`)**: Eliminates the legacy 209 shifted untouched stock FFS modules (plus 1 removed stock Logo slot). The 7 replaced/removed stock slots (`PpmInitialize`, `Setup`, `Platform`, `9221315B`, `AMITSE`, stock `Logo`, `$SPF`) are replaced in-place with exact-length `PAD (0xF0)`, and updated/added modules (`SnowModBrandDxe`, `SnowModGopLogoDxe`, `A134C001`) are appended sequentially at the stock `FV[1]` tail (`0xBD44F8` in 16 MB ROM / `0x3D44F8` in 8 MB image), yielding **`0` moved stock modules, `0` gaps**, and `1.34 MB` remaining free space.
2. **`A134C001 v5.6 (RC9)` + `A134S3Pei v5.6` Full-Dynamic Turbo & 3-Rail Undervolt Engine**:
   - Relocated for the X99-XD3 `IntelSetup` struct (`DataSize = 0x17EC`, `OverClocking Feature = 0x163F`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset = 0x16A0/0x16A2`, `CLR Min Ratio = 0x17C8`, `SA = 0x16A5/0x16A7`, `SVID = 0x16AE/0x16AF`), injected into `FV_MAIN` (`A134C001-0001-4C34-9A00-000000000001`, `19,968 B`), plus `A134S3Pei v5.6` (`A134C001-0002-...`) in `FV[2]`;
   - **3-Rail Independent Undervolt**: Writes `MSR 0x150` dynamically for IA/CLR/SA (locked CPUs: `[-]` `5–1000 mV` overflow-clamped; unlocked E5-16xx v3 / XE: `+/-` `1–1000 mV` without setting `0x1AF[63]` / `0x194[20]`);
   - **`OC_LOCK` Safety & Diagnostics**: Removed the legacy force-clear `OC_LOCK` path (logs `DIAG_OC_SKIPPED = 0x10000` safely if already locked); exports volatile `BS|RT` snapshots **`SmPerfSnap`** (`224 B`), **`SmPwrSnap v2`** (`168 B`), and `SmOcSnap` (`56 B`);
   - **SVID PowerCut Single-Shot Auto Warm Reset Guard (`0x306F2` only)**: Handles cold-boot SVID disable `CC=0x07` via the 1 B NV guard `SmSvidRst` (write+readback verified), performing one automatic Warm Reset and clearing it on boot 2 with `DIAG_SVID_RST = 0x00040000`; `A134S3Pei.c` remains zero-reset;
   - **Power & Current Limits**: IFR-first `PL1/PL2` + fused TDP Auto (Sweet-Spot enables `OverClocking Feature = 1` and `OFF_PL1_EN = 1` for `1.2x/1.4x TDP` and `Tau = 56s`; `_DEF` restores `OverClocking Feature = Disabled (0)` at `IntelSetup[0x163F] = 0` so `A134C001` exits early and leaves stock `1.0x/1.2x TDP`, `0 mV`, and `Tau = 1s`), 16-bit `PL1 Tau` mapping, RMW `MSR 0x610` and BSP PCU CSR `0x0A0040E8/EC` (never sets `Lock`); `MSR 0x601` PP0 current limit clamped to `<= 2040` (`255 A`).
3. **Precision Microcode Cleanup + `PpmInitialize` 3-Site Patch**:
   - Removes **only `0x000306F2` rev `0x0000003D`** from the `FV[2]` microcode FFS (`17088572`) and FIT (`0xFFD90000`), preserving `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), and **`0x000406F1` rev `0x0B000038` (E5 v4 production)**; `MPDT` stays locked at `ffs_end - 0x10`;
   - `PpmInitialize` (`3FFCAE95`) applies the 7 B 3-site anti-overwrite patch (`sigA`) with recomputed PE CheckSum.
4. **Official Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**:
   - Stock `PciBus` (`3C1DE39F`) natively contains PCIe Extended Capability `0x15` ReBAR support (linked to `Setup[0x0048] Above 4G Decoding` and `Setup[0x0049] Re-Size BAR Support`); Sweet-Spot defaults enable both and disable `CSM` (`*_DEF` keeps factory defaults).
5. **4-Store Default Synchronization** (`FV_NVRAM (StdDefaults)`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - Sweet-Spot: `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (`0x13FD = 1`), `Core = -30 mV` / `CLR = -20 mV` / `SA = 0 mV` (`[-]` prefix), `PL1 Ovrd = Enabled` / `PL1 = PL2 = 0 (Auto)` / `PL1 Tau = 56s` (`0x0038`), `Package C State limit = C0/C1 (0)` / `C3 = C6 = Disabled`, `Above 4G = ReBAR = Enabled` / `CSM = Disabled` / `Storage & Video OpROM = UEFI`, `PCH DMI ASPM = Disabled`;
   - Stock-Defaults (`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`): Keeps all modded features and unlocked menus while restoring all 4 default stores to conservative stock defaults (`OverClocking Feature = Disabled (0x163F = 0)` so `A134C001` exits early; `CSM` on, `Above 4G/ReBAR` off, `0 mV`, `1.0x/1.2x TDP`, `Tau = 1s`).
6. **Hidden Menu Unlocks (`Platform` IFR)**:
   - Unlocks `OverClocking Feature` (`0x03F0`), `Page Policy / Memory Training` (`0x007D`), `XE Ratio Limit` (`0x0381`), and `PP0_CURT_CFG_CTRL_MSR` (`Form 0x03A3` current limit menu).
7. **3-Layer Branding & Adaptive Splash Logo (`SnowMod-XD3-v5.6`)**:
   - `AMITSE` header/footer strings, `SnowModBrandDxe` (`5A90D301`) SMBIOS Type 0/1/2 Str 3/11 updates, and **`SnowModGopLogoDxe` v2** (`5A90D302`, prefers same-handle physical GOP `EDID_ACTIVE` with safe mode clamping to prevent no-signal black screens, rendering the unified `492×400` minimal `SnowMod` logo scaled to display height).
8. **Windows 10/11 Microsoft-Signed Microcode Safe Bypass (`微码开关工具.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding Automatic Repair loops caused by deleting or renaming the file directly.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-XD3/
├─ XD3ZH_8M.bin                      # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ XD3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ XD3ZH.ROM                         # 16MB full image (factory IFD/ME + modded BIOS region)
├─ XD3ZH_DEF.ROM                     # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat         # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
└─ 原厂底包/
   └─ X9XD3003_ZH_16M.bin            # Original localized base image backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD3ZH_8M.bin`** | 8,388,608 | `54f7e529c329718a01f8a46276c66190` | `d0bea56633e5582f9f04e18d1fef7727a2b31dafe39147ed8bfa40258369d2b5` |
| **`XD3ZH_DEF_8M.bin`** | 8,388,608 | `e7da2fec907d19d9d53bfc9e3b2bd388` | `b99bb79d7cb9f1a8c7392c0973d999f2c46eaeadbf393b6336ec401a6f703a8e` |
| **`XD3ZH.ROM`** | 16,777,216 | `da07645f1a01fad6df6ef8371ce226e2` | `4862e62a2b4bf97a138ba616cbc8c8c3b8f8130b9fa560b61a19f18a96908f6f` |
| **`XD3ZH_DEF.ROM`** | 16,777,216 | `8dfa874b06f4ff4fc3122e637fc1274c` | `bac45aa79c24719a6e04a02a18fed429d507ec3b5cc4b0fda415035f1c0dae06` |
| [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) | 16,777,216 | `3eae0638019b24f40311fcc36a4629c3` | `db1ed70886abff3ef781e964ddb2d4af69406cedefc78393a744fccbfbf3a0d5` |

</details>
