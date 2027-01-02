# JGINYUE X99M-PLUS D3 ARGB (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `JYMPD3AZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `JYMPD3AZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99M-PLUS D3 ARGB (Single-Socket LGA2011-3 Quad-Channel DDR3, non-C612 8-series desktop chipset with Intel ME `9.1.30.1008`, 16MB SPI Flash, `$FID = X9MP2016`, `2024-03-22` / official release `2024-04-13`, `NCT5532D`, 6×5V 3-pin ARGB; this board has no stock S3 sleep module, so S3 sleep stays disabled) ｜ **Verification Status**: ✅ Community-tested ([Discussion #84](https://github.com/snow930/SnowMod-X99BIOS/discussions/84): E5-2696 v3 / four DDR3 DIMMs / BC160; sweet-spot defaults booted and ReBAR was reported enabled. Exact image hash, flashing method and stability details unverified.)  
> **Quick Entry**: [中文说明](README.md)

Deeply customized based on the official [JGINYUE X99M-PLUS D3 ARGB support page](https://jginyue.com.cn/index/Article/show/cat_id/48/id/87) download package (stock file `JGINYUE_X99M.bin`, archived as [`原厂底包/X9MP2016_D3A.bin`](原厂底包/X9MP2016_D3A.bin), `$FID = X9MP2016`, SMBIOS `JGINYUE / X99M PLUS D3/ARGB / V5.31 / MB-202403222024`), preserving the stock first 8MB IFD/ME (Intel ME `9.1.30.1008`), hardware drivers, and factory board model, packed with strict zero-shift in-place `PAD (0xF0)` in `FV_MAIN` plus the crisp `SnowModGopLogoDxe` (`5A90D302`) GOP boot splash. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR; this board has no stock S3 sleep module, so `ACPI Sleep State` remains at the stock `Disabled` setting and S3 sleep is not enabled.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items (including NCT5532D Smart Fan, Resizable BAR, NVMe, TPM, and AMITSE hotkeys); includes a built-in `SimSun 16px` bitmap font (`900` glyphs) with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting (`SnowMod v5.6`)**: No external EFI driver required — built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` anti-overwrite patch) lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in; this board has no stock S3 sleep module, so `ACPI Sleep State` stays disabled and S3 resume is not enabled.
* **Stock Native ReBAR Out of the Box (No Tool Needed)**: Retains the stock native `PciBus` ReBAR engine (byte-identical to `X99M-PLUS D3 V5.1`, reading `Setup[0x47]` / `Setup[0x48]`), with `Above 4G Decoding` and `Re-Size BAR Support` enabled and `CSM` disabled by default on the Sweet-Spot build — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), and `CPU C 状态控制` (`CPU C State`), and tunes C-State (C2 Package limit, C6 disabled) and PCH DMI ASPM / PCIe RP1~8 L1 Substates disabled.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Chipset (Never Cross-Flash)**: This firmware is **strictly for JGINYUE X99M-PLUS D3 ARGB (DDR3, non-C612 8-series desktop chipset Intel ME `9.1.30.1008`, `$FID = X9MP2016`, `V5.31`, `2024-03-22`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto `X99M-PLUS D3 V5.1` (`X9MP2014`), DDR4 `X99M-PLUS D4`, earlier `X99M-PLUS D3 V4.x` (`X9MP2004` / `X9MP2009`), or C612 `X99M-PLUS V1.0` (`X9MPS002`)!** Always back up your stock ROM first. If a board fails to POST or hangs on a code, use an SPI programmer to write the full 16MB `.ROM` or original backup (never flash an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`JYMPD3AZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`JYMPD3AZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\JYMPD3A\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\JYMPD3A\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. Sweet-spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`** (`*_DEF` keeps `0 mV` stock). Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C6 报告` (`CPU C State Control → Package C State limit / C6 report`) | `C2 状态` / `禁用` (`C2` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z (or run `运行态诊断.bat` to generate a read-only check-in diagnostic report).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`JYMPD3AZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`JYMPD3AZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`JYMPD3AZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`JYMPD3AZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB image**: Copy [`原厂底包/X9MP2016_D3A.bin`](原厂底包/X9MP2016_D3A.bin) to the current directory and run `fptw64.exe -f X9MP2016_D3A.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the official JGINYUE `X99M-PLUS D3 ARGB` package (`JGINYUE_X99M.bin`, `$FID = X9MP2016`, SMBIOS `JGINYUE / X99M PLUS D3/ARGB / V5.31 / MB-202403222024`) (verified for all FV/FFS checksums, LZMA headers & inner 4-byte section alignment, `UEFIExtract` 0 warnings, SimSun 16px zero-missing-glyph bitmap font, default storage sync, `audit-ffs`, zero-shift `FV_MAIN` packing, and byte-for-byte stock IFD/ME parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS / GOP Logo)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME `9.1.30.1008`) of both `JYMPD3AZH.ROM` and `JYMPD3AZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/X9MP2016_D3A.bin`](原厂底包/X9MP2016_D3A.bin);
   * `FV[1]` (`FV_MAIN`) uses strict **zero-shift in-place `PAD (0xF0)` packing**, preserving every outer `0x13 DXE_DEPEX`; replaces stock `Logo (7BB28B99)` in-place with an exact-size `PAD` and injects `SnowModGopLogoDxe` (`5A90D302`) high-resolution GOP boot splash;
   * `AMITSE.efi` hardcoded top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` and recalculating PE CheckSum);
   * `SnowModBrandDxe` (`5A90D301`, `4,096 B`) updates Type 0 (`SnowMod-JYMPD3A-v5.5` / `12/20/2026`), Type 1, Type 2 Version (`V5.31 / SnowMod-v5.1`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model (`JGINYUE / X99M PLUS D3/ARGB`)**.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` while keeping `x-UEFI-AMI` language packages byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and `[Above 4G Decoding]` anti-garble warning;
   * Built a **900-glyph** (`103` narrow + `797` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5.6 + 3-Site `PpmInitialize` Patch (No S3 on This Board)**
   * Injected `A134C001` v5.6 (`Sm17CBA134D`) tailored to `IntelSetup` (`0x17CB` bytes: `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `PL1 Tau = 0x13B8`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) = 0x1684/0x1686`, `SVID = 0x168D/0x168E`, `CLR Min Ratio = 0x17A7`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Applied the 3-site anti-overwrite patch to `PpmInitialize (3FFCAE95)` (`15,040 B`) with recalculated PE `CheckSum`;
   * This board has no stock S3 sleep module; `ACPI Sleep State` remains at the stock `Disabled` setting (`0x002A=0`) and S3 resume is not enabled.
4. **Hidden OC Menu Unlock**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)`, and `CPU C State` (`Form 0x0081` Memory Timings is already open in stock).
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked Trailing `MPDT`)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from microcode region `17088572`, compacting forward to keep `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, keeping `MPDT` strictly locked at `ffs_end - 0x10` (`0xEAEC30`) and updating `FIT` (vacated slot cleared to `0xFF`, all non-microcode entries preserved).
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Stock `PciBus (3C1DE39F)` is byte-identical to `X99M-PLUS D3 V5.1` and natively reads `Setup[0x47]` (`Above 4G Decoding`) and `Setup[0x48]` (`Re-Size BAR Support`); enabled by default with `CSM` disabled on Sweet-Spot, so no `ReBarState.exe` is needed after clearing CMOS.
7. **Default Storage Sync + `_DEF` Stock-Defaults Companion**
   * Synced `FV[0] StdDefaults`, `9221315B`, and `Setup/Platform IFR`: `Above 4G Decoding = Enabled` (`0x0047=1`), `Re-Size BAR Support = Enabled` (`0x0048=1`), `CSM Support = Disabled` (`0x0074=0`), `Storage/Video OpROM = UEFI` (`0x007A/0x007B=1`), `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (`0x13DC=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C6 = Disable` (`0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `IA/VCCU/CLR/SA Offset Prefix = [-]` (`0x1646/0x17B3/0x1681/0x1686=1`);
   * **`JYMPD3AZH_DEF_8M.bin` / `JYMPD3AZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default settings above back to stock factory defaults.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Jingyue-X99M-PLUS-D3-ARGB/
├─ JYMPD3AZH_8M.bin                         # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ JYMPD3AZH_DEF_8M.bin                     # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ JYMPD3AZH.ROM                            # 16MB full image (stock IFD/ME + modded BIOS region)
├─ JYMPD3AZH_DEF.ROM                        # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ 微码开关工具.bat             # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md                 # Chinese & English documentation
└─ 原厂底包/
   └─ X9MP2016_D3A.bin                      # Stock 16MB base image ($FID = X9MP2016, 2024-03-22)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JYMPD3AZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `de49df21aa2a89c1c0df676a035d4a34` | `d93b9332f404c017e1902b3855e1b3b189be49975450a40bf51127946c329f65` |
| **`JYMPD3AZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `310aaf7ce6cf1248a3be92365953ee1c` | `8583d19abc5f5f9b56c43c235e5c6e10ecf205c86b9cb1b487b435efa4172657` |
| **`JYMPD3AZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `fd8ccb4b8ee68cc6b2de1af9e7cb5892` | `5f1216c297fab7f6a8ca6c5377c36fcf0d2cc6966e01b09691f24e2cd62d6c30` |
| **`JYMPD3AZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `21fe8b65e0cb34ce649b284cc8e392bf` | `5b76d60d9d86c5a546d2ada3f9007c4e9c9d28a232477d9c033ea2a10511d5a1` |
| [`原厂底包/X9MP2016_D3A.bin`](原厂底包/X9MP2016_D3A.bin) | `16,777,216` | Stock 16MB base image (`X9MP2016`, 2024-03-22) | `e1b9d40030427cedcaf7728ea2b321b6` | `e4e5b051bcad6ca6a7427c161795be1ee8383395a71e45618271ce8b4c964f21` |

</details>
