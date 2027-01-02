# JGINYUE X99M-PLUS D4 V4.1 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

> **Supported Motherboard**: JGINYUE X99M-PLUS D4 V4.1 (Single-Socket LGA2011-3 DDR4, 16MB SPI chip, `$FID = X9MP2009`; **also compatible with JGINYUE `X99M PRO D3` and the `2022-06-15` batch `X99M-PLUS D3 V4.1/V4.2`**: per [Discussion #59](https://github.com/snow930/SnowMod-X99BIOS/discussions/59) and byte-level deduplication of `X99M PLUS D3(V4.1)主板BIOS文件(1).rar`, official stock `JGINYUE_X99M.bin` MD5 `1F7E630B4FFB5C9D8C18561857261495` is **100% byte-identical**; if your board ships with the `2023-04-25` D3 batch, use [`Jingyue-X99M-PLUS-D3-V4.1/`](../Jingyue-X99M-PLUS-D3-V4.1/README_EN.md)) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip) ｜ [中文说明](README.md)

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MD4V41ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MD4V41ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

Deeply customized based on the non-turbo-unlocked stock base image `JGINYUE_X99M.bin` inside the official JGINYUE `X99M PLUS D4 (V4.1)` package [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) (`$FID = X9MP2009`, SMBIOS `JGINYUE / X99M / 06/15/2022`), fully preserving the stock IFD/ME, hardware drivers, and original motherboard model strings. Designed to be **tool-free and ready out of the box**: once flashed, you can directly tune independent IA/CLR/SA 3-rail undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menu, with native Resizable BAR support included.

---

## ✨ What This Mod Brings

* **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane for reference, and `[本固件]` practical effect notes added to key options; embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolt**: No external EFI driver needed—built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` safety patch preventing power limit and ratio lockouts). Tune Core (IA), Cache/Ring (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/ratios directly in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (Single-Toggle Linked, Tool-Free)**: Transplants the sibling `X9MP2009` native ReBAR `PciBus` and links it to **`大于 4G 地址解码` (`Above 4G Decoding`)**, active out of the box after clearing CMOS—**no need to run `ReBarState.exe`** (having no standalone ReBAR option in the BIOS menu is by design).
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), (and `内存时序与电压手动调节` / `Memory Timings & Voltage Override`); tunes C-States by default (Package C0/C1 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing undervolt idle freezes and GPU drop-outs.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 10/11.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice**: This firmware is **strictly for JGINYUE X99M-PLUS D4 V4.1 (`$FID = X9MP2009`)**; for the later **V5.X (`$FID = X9MP2014`)**, please use [`Jingyue-X99M-PLUS-D4-V5.X/`](../Jingyue-X99M-PLUS-D4-V5.X/README.md)—never cross-flash! This firmware is **⚠️ untested on real hardware** (all FV/FFS checksums, LZMA round-trips, bitmap font checks, 4-store defaults sync, byte-for-byte stock IFD/ME verification, and DXE audits have passed, awaiting real-hardware feedback). Always keep a backup and have an SPI programmer ready before your first flash.
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default (`甜点默认版`)** (`MD4V41ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, pick this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock Default (`原版默认版`)** (`MD4V41ZH_DEF_8M.bin`): **For legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM Enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g. `C:\MD4V41\`), and prefer running **`一键刷写BIOS.bat`** to flash only the upper 8MB without touching the stock IFD/ME—lowest risk and includes automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (e.g. `C:\MD4V41\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then press **`F4`** to Save & Exit).
2. By default, voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock and voltage control |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a ratio manually to cap temp/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting too aggressively with large RAM to prevent WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state / Disabled / Disabled`, default) | Prevents voltage droop freezes during light-to-heavy load transitions under heavy undervolting |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative, pre-set in this firmware)!** Never change it to `[+]` (the engine safely skips positive offsets); valid undervolt range for `A134C001` v5.6 is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build includes native `PciBus` ReBAR—**no need to run `ReBarState.exe`**. After rebooting, check CPU-Z / HWiNFO / GPU-Z to confirm all-core turbo unlock, undervolt, and `Resizable BAR = Enabled`.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`MD4V41ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`MD4V41ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`MD4V41ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if the screen stays black after flashing or an older GPU shows no display?**  
A: The Sweet-Spot Default variant disables CSM (pure UEFI) by default. If you use an older/mining GPU without UEFI GOP support, re-flash **`[2]` Stock Default (`MD4V41ZH_DEF_8M.bin`)**, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: Why is there no separate `Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**  
A: This is **by design**, not an omission! The stock `JGINYUE_X99M.bin` (`X9MP2009`) menu structure reserves no standalone ReBAR control, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), `大于 4G 地址解码` is immediately followed by `SR-IOV 虚拟化支持` (`SR-IOV Support`). This firmware binds native ReBAR directly to **`大于 4G 地址解码`** (enabled by default, noted in the right-pane help text): leaving it Enabled automatically enables ReBAR; to disable ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`).

**Q: How to troubleshoot if GPU-Z still shows `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` to Load Optimized Defaults and `F4` to Save after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is Enabled and `CSM` is Disabled in BIOS (no `ReBarState.exe` needed on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base BIOS?**  
A:
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
* **Restore stock 16MB base image**: Copy [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` as Administrator.
* **Restore Win10/11 stock microcode**: Run **`微码开关工具.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

Deeply customized from the non-turbo-unlocked stock base image `JGINYUE_X99M.bin` inside the official JGINYUE `X99M PLUS D4 (V4.1)` package [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) (`$FID = X9MP2009`, SMBIOS `JGINYUE / X99M / 06/15/2022`) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The lower 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `MD4V41ZH.ROM` and `MD4V41ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with recalculated PE CheckSum), preserving the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-MD4V41-V11` / `12/11/2026`), Type 1, Type 2 Version (`V4.1 / SnowMod-V11`), and the first Type 11 OEM string at `ReadyToBoot`, **strictly preserving Type 2 stock board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menu + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` with `[本固件]` practical notes;
   * Built a **923-glyph** (103 narrow + 820 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier match**.
3. **`A134C001` v5.6 Dynamic Turbo Unlock + Independent IA/CLR/SA Undervolt + `PpmInitialize` 3-Site Patch**
   * Injected the `A134C001` v5.6 driver (`19,968 B` PE) tailored to this board's `IntelSetup` (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`), supporting dynamic turbo unlock, IFR PL1/PL2 readback + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`, `5 mV` steps);
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden OC & Memory Timings Menu Unlock (`$SPF` `+15` Exact Shift)**
   * Removed `SUPPRESS_IF` restrictions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Inserted a 15-byte `EFI_IFR_REF` (`0x0081 Memory Timings & Voltage Override`) entry inside `Memory Configuration (0x0004)` and shifted all **`2,110`** `Platform` IFR offsets (`>= 0x22214`) inside `$SPF (FE612B72)` by exactly `+15` bytes.
   * **`SnowMod-MD4V41-V11` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7AB98` (`207019 → 207034`, `+15`), fixed `A134C001` little-endian `DEPEX`, normalized PAD GUIDs, and aligned `FV_MAIN` `17088572` to 16 bytes.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from `FV[2]` `17088572`, compacted upward preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact (preserving the stock convention `FIT[0].C_V = 0`).
6. **Transplanted Sibling Native `PciBus` Resizable BAR Engine (Path B: Linked to `大于 4G 地址解码` / `Above 4G Decoding`)**
   * The stock `PciBus (3C1DE39F)` lacks the PCIe ExtCap `0x15` branch; transplanted the verified relocated native ReBAR `PciBus` from the sibling `X9MP2009` (`Jingyue-X99M-PLUS-D3-V4.1`) (`GetPolicy` relocated for `Setup` size `0x7D`, binding the ReBAR policy byte directly to `Setup[0x47] Above 4G Decoding`);
   * Enables `Above 4G` and disables `CSM` out of the box after clearing CMOS, enabling native ReBAR in OS without running `ReBarState.exe`.
7. **Full 4-Store Defaults Sync + `_DEF` Stock-Defaults Variant**
   * Synchronized `FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0047=1`, linked to native ReBAR), `CSM Support = Disabled` (`0x0073=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x0079/0x007A/0x007B=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13DC=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C0/C1` (`0x006C=0`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`MD4V41ZH_DEF_8M.bin` / `MD4V41ZH_DEF.ROM`**: Retains all modded features and localized font, restoring only the 4-store defaults above back to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D4-V4.1/
├─ MD4V41ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MD4V41ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MD4V41ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MD4V41ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ 原厂底包/
   └─ JGINYUE_X99M.bin                 # Stock 16MB base image ($FID = X9MP2009)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MD4V41ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `96b74bc80a374e36a4b5d73ed093a5f6` | `79019fa234c4e3820655422872f4d942039558e50d5b7c84a3c95c972677bd7f` |
| **`MD4V41ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `00e59734a1ad9399f02e5d77c960e3bf` | `559e4923e07a380b28b0d6f1d3ed6b0f78aedbd04569b288746aaa8ddf0f481e` |
| **`MD4V41ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `1f0841fef0ac2ee14ec84ac6ef3c26d7` | `38454beef621453c03e4c4edbdd19b1995b33f8c02205c47f8a2ffec985fb6ae` |
| **`MD4V41ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `8eac6047e8bed9284dc7377c349b3976` | `859b1b2d25e26aaef13ae6340da5daa9208a53d9cf2abb85bcda9f5f6f4f859d` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | `16,777,216` | Stock 16MB base image (`X9MP2009`, 2022-06-15) | `1f7e630b4ffb5c9d8c18561857261495` | `30c2072cd3be9c2aa9fd2fad1d81d6f3c8c6f6620e157731a52d4d5ce08950f9` |

</details>
