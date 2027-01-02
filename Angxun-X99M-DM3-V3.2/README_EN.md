# Angxun ANGXUN X99M-DM3 V3.2 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `AXDM3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `AXDM3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Angxun ANGXUN X99M-DM3 V3.2 (LGA2011-3 DDR3, 16MB SPI chip, `$FID = X9DM3008`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from `X9DM3008.bin` inside Angxun's official `X99M-DM3 V3.2` package `X99M_DM3V3.2_008_2024-7-19.rar` (`$FID = X9DM3008`, SMBIOS `INTEL / X99-DM3 / V3.2`, 2024-07-19), completely preserving the factory IFD/ME, hardware drivers, and factory board model strings. Built for **external-tool-free, out-of-the-box** operation: once flashed, you can directly tune IA/CLR/SA 3-rail negative voltage offsets and all-core turbo unlock inside the BIOS Chinese–English reference & annotation menus, with native Resizable BAR support enabled out of the box.

---

## ✨ What Does This Flash Bring?

* **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting**: No external EFI driver needed — built-in `A134C001` v5.6 engine (retaining unmodified stock `PpmInitialize` for H81 chipset boot/reboot stability, paired with `A134S3Pei` S3 resume restoration) lets you adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) plus power limits and multipliers directly in BIOS, starting safely at `0 mV` by default. E5 v4 CPUs also work as drop-in replacements.
* **Factory Native ReBAR Out-of-the-Box (No External Tools)**: Retains the factory native `PciBus` ReBAR engine with `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) enabled and `CSM` disabled by default. Takes effect immediately after clearing CMOS — **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) (alongside `内存时序与电压手动调节` / `Memory Timings & Voltage Override`). Pre-tunes C-States (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing the risk of idle freezes and GPU dropouts while undervolting.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 10/11.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Untested Notice**: This firmware is **⚠️ not yet hardware-tested** (all FV/FFS checksums, LZMA stream round-trips, bitmap font checks, 4-store default sync, byte-for-byte factory IFD/ME verification, and `audit-ffs` DXE audit have passed; real-hardware feedback is pending). Always keep a backup on your first flash, and having an SPI programmer ready is recommended.
> 2. **Pick the Right Variant**: Follow the **Variant Selection** table above; **MBR OS drives and non-ReBAR legacy GPUs MUST use `AXDM3ZH_DEF_8M.bin`**.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\AXDM3\`) and preferentially run **`一键刷写BIOS.bat`** to flash only the upper 8MB BIOS region without touching the factory IFD/ME — lowest risk and includes automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Firmware Flash

1. Extract the directory to a **short ASCII-only path** (such as `C:\AXDM3\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load Optimized Defaults, then **`F4`** to save and reboot).
2. Sweet-spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`** (`*_DEF` keeps `0 mV` stock). Navigate to **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** and adjust as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock and voltage offset |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap manually to lower temps/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` step, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting too aggressively with high-capacity RAM to prevent WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore Voltage Offset`) | `0` ~ `30` / **`[-]`** | Automatically probes `0x80000310` before applying; safely skips if masked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **Check before tuning voltage: `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative sign, pre-set in this firmware)!** Never switch it to `[+]` (the engine safely skips positive offsets); `A134C001` v5.6 enforces an OC Mailbox guard of `<= 1000 mV` (locked E5-26xx v3 applies `[-]` only; unlocked XE / 16xx v3 supports `[+]` and Fixed Override).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build includes native `PciBus` ReBAR — **no need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`AXDM3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`AXDM3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`AXDM3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if the screen stays black after flashing, POST hangs, or an older GPU shows no display?**  
A: If the machine is black-screen / unable to boot into Windows, **do NOT** retry flashing from Windows — use an **SPI programmer** directly as follows:
1. If you use an older GPU or mining card without UEFI GOP, flash the full 16MB **[`AXDM3ZH_DEF.ROM`](AXDM3ZH_DEF.ROM)** (Stock-Defaults edition with CSM enabled and stock unmodified `PpmInitialize` aligned with H81 `X99-QD4`) using an SPI programmer, then **unplug power and clear CMOS (remove coin cell)** before powering on — or restore your original pre-flash backup to verify hardware health;
2. If the latest `AXDM3ZH_DEF.ROM` still fails to POST after clearing CMOS, flash the single-variable diagnostic image **[`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM)** (identical to `AXDM3ZH_DEF.ROM` except **`A134S3Pei` is removed from `FV[2]`**) via SPI programmer, and share the pre-flash `本机备份/<run>-BIOS备份.bin` so we can check for board-revision (`$FID` / Super-I/O) or `A134S3Pei` differences.

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows. How do I troubleshoot?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are enabled and `CSM` is disabled in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the official factory base image? (Only when the system still boots)**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore factory 16MB base image**: Copy [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) to the current directory and run `fptw64.exe -f X9DM3008.bin` as Administrator.
* **Restore stock Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from `X9DM3008.bin` inside Angxun's official `X99M-DM3 V3.2` package `X99M_DM3V3.2_008_2024-7-19.rar` (`$FID = X9DM3008`, SMBIOS `INTEL / X99-DM3 / V3.2`, 2024-07-19) — all FV/FFS checksums, LZMA stream round-trips, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, `audit-ffs`, and byte-for-byte factory IFD/ME verification completed:

1. **Factory Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME `9.1.30.1008`) of `AXDM3ZH.ROM` and `AXDM3ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin);
   * `AMITSE.efi` header/footer strings updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with PE `CheckSum` recalculated), keeping the factory boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-AXDM311-v5.5` / `12/13/2026`), Type 1, Type 2 Version (`V3.2 / SnowMod-v5.1`), and the first Type 11 OEM string at `ReadyToBoot`, **preserving the factory Type 2 board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language package byte-for-byte intact; right-pane help pins `[Original English Name]` on line 1 and appends `[本固件]` practical behavior notes;
   * Built a **912-glyph** (`103` narrow + `809` wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5.6 Full-Dynamic Turbo Unlock + IA/CLR/SA Independent Undervolt + `A134S3Pei` (Stock `PpmInitialize` Retained)**
   * Injected `A134C001` v5.6 targeting this board's `IntelSetup` layout (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`), supporting full-dynamic turbo unlock, IFR PL1/PL2 & `PL1 Tau` readback, CPU fused-TDP `Auto` policy, and 3-rail IA / CLR / SA `[-]` negative voltage offsets (`5–110 mV`, `5 mV` steps) — all audited via `audit_dxe_driver.py audit-ffs`;
   * **Stock `PpmInitialize (3FFCAE95)` retained unmodified**: Following hardware lessons from the fellow H81 + `ME 9.1.30.1008` platform (`X99-QD4`) and `Koenao-X99D4M4`, this board is included in `ORIG_PPM_BOARDS` and keeps the byte-identical stock `PpmInitialize` from [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) (including outer `0x13 DXE_DEPEX`) to avoid reboot black-screen / multiplier lock issues;
   * Injected 32-bit XIP PEIM `A134S3Pei` (`A134C001-0002`, `ImageBase = 0xFFEAED98`) into `FV[2]` free `PAD` (`0xEAED40`, preserving microcode/FIT/VTF offsets); also includes the single-variable diagnostic build `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM` with only `A134S3Pei` removed.
4. **Hidden Overclocking Menu Unlocks (Memory Timings Already Open in Stock)**
   * Removed `SUPPRESS_IF` restrictions for Xeon E5 CPUs on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively accessible on this board, so **no 15-byte `EFI_IFR_REF` was inserted** and `$SPF (FE612B72)` only synchronizes default values without pointer shifting.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D`, compacting and preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact.
6. **Factory Native `PciBus` Resizable BAR Out-of-the-Box (Path A)**
   * Stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine (`cmp word ptr [rsp + 0x34], 0x15`), reading `Above 4G Decoding` and `Re-Size BAR Support` respectively;
   * All 4 default stores are synchronized to enable `Above 4G` + `Re-Size BAR` and disable `CSM` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), taking effect after clearing CMOS with no `ReBarState.exe` required.
7. **4-Store Default Synchronization + `_DEF` Stock-Defaults Companion Edition**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including trailing `DefaultId=0/1` entries where `ndef > 0`), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` on `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0047=1`), `Re-Size BAR Support = Enabled` (`0x0048=1`), `CSM Support = Disabled` (`0x0074=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007A/0x007B/0x007C=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13DC=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`AXDM3ZH_DEF_8M.bin` / `AXDM3ZH_DEF.ROM`**: Retains all modded features and localization/bitmap font while restoring all 4 default stores to stock factory settings.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99M-DM3-V3.2/
├─ AXDM3ZH_8M.bin                       # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ AXDM3ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ AXDM3ZH.ROM                          # 16MB full image (factory IFD/ME + modded BIOS region)
├─ AXDM3ZH_DEF.ROM                      # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
├─ diag/
│  ├─ AXDM3ZH_DIAG_NOS3PEI_DEF.ROM      # Single-variable diag 16MB image (A134S3Pei removed; for SPI programmer)
│  └─ AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin   # Single-variable diag 8MB BIOS region (A134S3Pei removed)
└─ 原厂底包/
   └─ X9DM3008.bin                      # Factory 16MB base dump ($FID = X9DM3008)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AXDM3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `d23fdbda29922db9369f86104bc58aea` | `17c8af1106b4de7cbf7fffe56d0c9370ca32d1f290dd3dfc7b3d2df7cde8755d` |
| **`AXDM3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `949951369913da08cb06f8146172baa9` | `2849e2cbc97513bf339cf27037a1595f96412706a460868fc51841cfc53a942a` |
| **`AXDM3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `ae05d4bb0927ab285aaf6dfd14dd4747` | `796eb375089d1b31e43903281d534e800432d56c61a6b8333fcfc7f84dd84cd4` |
| **`AXDM3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `b7754b70805b3b7086376121ca1bea66` | `47503a7066d21932b1f87d79619e95edc0719108cbbd1bc6755d191576b3ea47` |
| [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin) | `8,388,608` | Single-variable diag 8MB image (`_DEF` with only `A134S3Pei` removed) | `b4704bb14fd1068d84546e1eb90a4f0e` | `97e160096df2e048da9270157e4e5cf827d1119edfc8d427e59fa7b3db8f5580` |
| [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) | `16,777,216` | Single-variable diag 16MB image (`_DEF` with only `A134S3Pei` removed; SPI programmer) | `5e5559607255e8b352d2e6eaa0027c80` | `1cb90c2009c3a8050c15d4a30dcbfb8bf1b99106b21e1762703779f37af4540a` |
| [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) | `16,777,216` | Factory 16MB base dump (`X9DM3008`, 2024-07-19) | `88ead35f85ee9054fc23866c6522b6f4` | `75debd9bf304d2df75f48cf555c2c0c365a444ecad11d8bba2f8f504109204e8` |

</details>
