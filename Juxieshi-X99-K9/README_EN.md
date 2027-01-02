# MACHINIST X99-K9 (D4) (Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `K9D4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `K9D4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: MACHINIST X99-K9 (D4) V5.2 (LGA2011-3 DDR4, C612 PCH / SPS 3.1.3.72, 16MB SPI Flash, `$FID = X9XK9008`) | **Verification Status**: ⚠️ BIOS setup reached, features unverified ([Discussion #67](https://github.com/snow930/SnowMod-X99BIOS/discussions/67) confirmed POST into BIOS only; full validation pending)<br>
> **Compatibility Note**: Per [Discussion #62](https://github.com/snow930/SnowMod-X99BIOS/discussions/62), this kit uses support-provided `X9XK9008` (V5.2, `2025-05-05`). If your `X99-K9 D4` ships with official `X9XK9007` (V5.1, `2023-12-25`) or encounters issues on `X9XK9008`, use [`Juxieshi-X99-K9-D3`](../Juxieshi-X99-K9-D3/README_EN.md) instead (309/310 FFS modules byte-identical; only `DAF4BF89` SMBIOS model string differs, identical first 8MB IFD/SPS).  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the MACHINIST `X99-K9 D4` stock image `X99K9D450.bin` (`$FID = X9XK9008`, SMBIOS `MACHINST / X99-K9 / V5.2 / MB-202505052025`, 2025-05-05), with stock IFD/ME, hardware drivers, and factory board vendor/model completely preserved. Built for **out-of-the-box use without external EFI tools**: after flashing, you can directly adjust IA/CLR/SA three-rail undervolting and all-core turbo unlock right inside the BIOS Chinese–English reference-and-annotation menus, with native Resizable BAR enabled out of the box.

---

## ✨ What Do You Get After Flashing?

* **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes added to key items; built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting**: No external EFI drivers required—built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` safety patch to prevent locking power limits and multipliers) lets you directly adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) plus power limits and multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs are also plug-and-play.
* **Stock Native ReBAR Out of the Box (No External Tool Needed)**: Keeps the stock native `PciBus` ReBAR engine, enables `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) and disables `CSM` by default, taking effect immediately after clearing CMOS—**no need to run `ReBarState.exe`**.
* **Hidden Menu Unlocks + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) (as well as `内存时序与电压手动调节` / `Memory Timings & Voltage Override`), with default C-State tuning (Package C2 limit, C3/C6 disabled), PCIe ASPM/L1 power saving disabled, and MemTest disabled for faster boot—reducing idle freeze and GPU-drop risks under undervolting.
* **Companion Win10/11 Anti-BSOD Microcode Toggle**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Revision / Chipset & Test Scope**: Only BIOS setup has been verified. This firmware is **ONLY for C612 server PCH (SPS 3.1.3.72) + V5.2 (2025-05-05 / `$FID = X9XK9008` / 16MB SPI / `NCT5532D`)**; **do NOT cross-flash onto B85/H81/Q87 desktop-PCH or V1/V2 revisions of X99-K9**! Always keep a backup before your first flash and have a hardware SPI programmer ready.
> 2. **Pick the Right Variant Before Flashing (The script prompts you to choose)**:
>    * Choose **`[1]` Sweet-Spot Defaults Edition** (`K9D4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Edition** (`K9D4ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM-enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS later as needed.
> 3. **Prefer Flashing Only the 8MB BIOS Region (Programmer Clip MUST Use 16MB `.ROM`)**: Extract to a **short ASCII-only path** (e.g., `C:\K9D4\`), and under Windows preferentially run **`一键刷写BIOS.bat`** to flash only the upper 8MB without touching stock IFD/ME—lowest risk with automatic read-back verification. **If using an external SPI programmer clip, you MUST write the full 16MB `.ROM` (`K9D4ZH.ROM` or no-black-screen `K9D4ZH_DEF.ROM`) and clear CMOS after powering off; NEVER write an 8MB `_8M.bin` slice onto a 16MB chip with a programmer** (doing so overwrites the lower 8MB IFD/ME and causes zero POST / no response).
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (such as `C:\K9D4\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Adjust Undervolting as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load optimized defaults, then **`F4`** to save and reboot).
2. By default, voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) to tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Function |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & voltage offsets |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | `0` automatically unlocks max all-core turbo; enter a manual multiplier cap to lower temps/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Do not push too low with large RAM to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before running; safely skipped if fused/masked on retail steppings |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load transitions under heavy undervolting |

> [!WARNING]
> **Read Before Undervolting: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative, preset by default in this firmware)!** Never change it to `[+]` (the engine safely skips positive offsets); `A134C001` v5.6 valid undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build includes native `PciBus` ReBAR—**no need to run `ReBarState.exe`**. After rebooting, confirm all-core turbo unlock, voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`K9D4ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`K9D4ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`K9D4ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: Black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot edition disables CSM by default (pure UEFI). If you are using an older GPU or mining card without UEFI GOP, flash **`[2]` Stock-Defaults Edition (`K9D4ZH_DEF_8M.bin`)** instead, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows—how to troubleshoot?**  
A: Check in order:
1. Whether you cleared CMOS or pressed `F3` (load optimized defaults) + `F4` (save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are enabled and `CSM` is disabled in BIOS (this build does not need `ReBarState.exe`);
3. Whether the OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB image**: Copy [`原厂底包/X99K9D450.bin`](原厂底包/X99K9D450.bin) to the current directory and run `fptw64.exe -f X99K9D450.bin` in an Administrator terminal.
* **Restore stock Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to revert cleanly in one click.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

Deeply customized from the MACHINIST `X99-K9 D4` stock image `X99K9D450.bin` (`$FID = X9XK9008`, SMBIOS `MACHINST / X99-K9 / V5.2 / MB-202505052025`, 2025-05-05) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, `audit-ffs`, and byte-identical stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `K9D4ZH.ROM` and `K9D4ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/X99K9D450.bin`](原厂底包/X99K9D450.bin);
   * `AMITSE.efi` header/footer bars updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers and recalculating PE CheckSum), while keeping the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-K9D4-10` / `12/08/2026`), Type 1, Type 2 Version (`V5.2 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **completely preserving the stock Type 2 motherboard manufacturer and product model**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules, keeping the `x-UEFI-AMI` language package byte-identical; the right-hand help pane keeps `[Original English Name]` on the first line and appends `[本固件]` practical notes;
   * Built from scratch a **911-glyph** (103 half-width + 808 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format specifier match**.
3. **`A134C001` v5.6 Full Dynamic Turbo + IA/CLR/SA Independent Undervolting + 3-Site `PpmInitialize` Patch**
   * Injected `A134C001` v5.6 driver targeting this board's `IntelSetup` (total length **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`), supporting full dynamic turbo unlock, IFR PL1/PL2 readback, and independent `[-]` undervolting for IA / CLR / SA (`5–110 mV`, `5 mV` steps)—all audited via `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** and recalculated PE OptionalHeader `CheckSum`, preventing `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden Overclocking Menu Unlocks (Stock Already Exposed Memory Timings)**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively exposed on this board, so **no 15-byte `EFI_IFR_REF` was inserted**; `$SPF (FE612B72)` only synchronizes default values without pointer shifting.
5. **Precision Microcode Cleanup (Compatible with E5 v3 Turbo & Plug-and-Play E5 v4, Preserving `MPDT`)**
   * Stock base already omits `0x000306F2`; keeps `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, **E5 v4 `0x0406F1 rev 0x0B000038`**, and trailing `MPDT`, and **fixed a `0x110`-byte misalignment in the stock `FIT` Type 0x01 pointer offset**.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine (`cmp word ptr [rsp + 0x34], 0x15`), reading `Above 4G Decoding` and `Re-Size BAR Support` respectively;
   * All 4 default stores are synced to enable `Above 4G` + `Re-Size BAR` and disable `CSM` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), requiring no `ReBarState.exe` after clearing CMOS.
7. **Full 4-Store Default Synchronization + `_DEF` Stock-Defaults Companion Edition**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`K9D4ZH_DEF_8M.bin` / `K9D4ZH_DEF.ROM`**: Preserves all modded features and the localized bitmap font intact, restoring only the 4 default stores above to stock factory defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Juxieshi-X99-K9/
├─ K9D4ZH_8M.bin                       # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ K9D4ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ K9D4ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ K9D4ZH_DEF.ROM                      # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ 原厂底包/
   └─ X99K9D450.bin                 # Stock 16MB base image ($FID = X9XK9008)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`K9D4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `9b882f31b3e5c97387cdab0f26666a62` | `fb61b6c330e268d560d8f393de42b749ccbe8962c7924fc1abdb84dd8f5b26f8` |
| **`K9D4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `0c5abe63b099301d048bb7fa6fd5a8d4` | `597ece12f8793d91599c88b426b49afab686c4bfe01ae1d7213ea320fa3e3e95` |
| **`K9D4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `9553b41e588d3c55606a762878a22a74` | `e426c0a9fc7be63072344a68ec9fd9c6526266256c2ea9d83f28e244f4d1bf6b` |
| **`K9D4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `935d78db90bf6e0cf5a7a3a7714c2ce9` | `e1d08cb19f6a36f5e5b508ed51cd1c53c2f5f1dfda5dcbee853bd3fab7a8f710` |
| [`原厂底包/X99K9D450.bin`](原厂底包/X99K9D450.bin) | `16,777,216` | Stock 16MB base image (`X9XK9008`, 2025-05-05) | `d0002b68b7d0823fc06983bdde20fbb8` | `743e3b15a83282961127db3ad8aba03579d335095144e2f553e7221eace717d8` |

</details>
