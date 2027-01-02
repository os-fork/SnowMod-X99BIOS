# HUANANZHI X99-T8 GAMING V6.0 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `T8ZH_V60_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `T8ZH_V60_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-T8 GAMING V6.0 (8 DDR3 Slots, Intel C612, 16 MB SPI Flash)  
> **Verification Status**: ✅ Community-tested (confirmed flashed successfully via kit by Bilibili user [z栎樗z](https://www.bilibili.com/video/BV1mQCqz5ExC); all features working except onboard POST code/debug LED stays off)  
> **Quick Entry**: [📦 Download Release Flash Kit (X99-T8-V60-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the latest official HUANANZHI **X99-T8 GAMING V6.0** BIOS `T8V60.bin` (2026-04-17, `$FID = HN368001`). Retains all V6.0 stock hardware features and native ReBAR while adding Chinese–English reference & annotation menus, dynamic E5 v3 all-core turbo unlock, 3-rail IA/CLR/SA undervolting (`A134C001` v5.6), and hidden overclocking/memory menu unlocks.

---

## ✨ What You Get After Flashing

- **E5 v3 Dynamic All-Core Turbo Unlock + E5 v4 Drop-In Support**: Precisely cleans `0x306F2` microcode while retaining E5 v4 microcode, automatically unlocks all-core turbo at boot (`0` = auto full turbo by default, or manually cap in the menu) and relaxes power limits, while automatically skipping turbo-multiplier unlocking on E5 v4 CPUs.
- **3-Rail Independent Undervolting + Hidden Menu Unlocks**: Built-in `A134C001` v5.6 engine (paired with the 3-site `PpmInitialize` safety patch) supports independent Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) undervolting (`-5 ~ -110 mV`, `5 mV` steps, starting at `0 mV`), and unlocks the hidden Xeon E5 `超频功能总开关` (`OverClocking Feature`), `页面策略/内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus.
- **V6.0 Official Native Resizable BAR (No Tool Needed)**: Enables V6.0's official `PciBus` native ReBAR engine with `Above 4G` and `Re-Size BAR 显存智取` (`Re-Size BAR Support`) enabled and CSM disabled by default — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; fully covers V6.0's updated shortcut hints (`F3 / F4 / <K> / <M>`) and help text with a built-in `SimSun 16px` bitmap font (0 missing glyphs).
- **Retains V6.0 Stock Features + Win10/11 Bypass Script**: Preserves TPM 1.2/2.0/TCM, SmartFan IV fan control, S5 RTC scheduled power-on, and the NVMe info page, plus includes the Microsoft-signed Win10/11 microcode bypass script `微码开关工具.bat`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Community Feedback**: Strictly for **HUANANZHI X99-T8 GAMING V6.0** (8 DDR3 slots, Intel C612, 16 MB SPI Flash). Now **✅ Community-tested** (Bilibili user [z栎樗z](https://www.bilibili.com/video/BV1mQCqz5ExC) reported all features working except the onboard debug LED stays off); still verify your exact board revision and SPI chip match and make a backup before flashing.
> 2. **Choose Carefully Between `[1]` Sweet-Spot Default and `[2]` Stock-Defaults (`_DEF`) When Flashing**:
>    - **`[1]` Sweet-Spot Default** (`T8ZH_V60_8M.bin` / `T8ZH_V60.ROM`, best for most users): Enables the OC master switch, C2 Package limit (C3/C6 disabled), pure UEFI (CSM off), and native ReBAR by default — ideal for mainstream GPUs with UEFI GOP support from the last decade.
>    - **`[2]` Stock-Defaults Variant** (`T8ZH_V60_DEF_8M.bin` / `T8ZH_V60_DEF.ROM`, for legacy/non-GOP display cards): Retains 100% of modded features while restoring stock default settings (**CSM enabled, Above 4G/ReBAR disabled by default**), preventing black screens on older GPUs.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Back Up & Flash Firmware

1. **Windows Method (8MB BIOS-only recommended)**: Place `Huananzhi-X99-T8-V6.0` in a **short ASCII-only path** (e.g., `D:\T8_V60\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as administrator**, choose `[1]` (Sweet-Spot Default) or `[2]` (Stock-Defaults), and press `Y` when FPT prompts for confirmation.
   - The script automatically backs up the current 8MB BIOS as `本机备份/<run>-BIOS备份.bin` and flashes `T8ZH_V60_8M.bin` (or `_DEF_8M.bin`).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Parameters as Needed

1. After flashing, power off, unplug power, and clear CMOS, or enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot) (note that V6.0 shortcuts are `F3 / F4`).
2. The OC switch, `Above 4G`, `Re-Size BAR`, `CSM Off`, and `C2` Package limit are now active by default (voltage offsets start safely at `0 mV`). To undervolt and reduce temps further, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and refer to the table below (especially start conservatively when populating 8 DDR3 DIMMs / large RAM):

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Setting | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dynamic turbo unlock and voltage tuning; disable to restore stock behavior in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` and step down gradually |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0`=30) | Stepping down 1–2 bins under heavy 8-DIMM DDR3 loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | With multiple DDR3 DIMMs, leave extra headroom to avoid WHEA errors |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`-5 ~ -110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` (`CPU C State Control → Package C State limit / CPU C6 report`) | `C2 状态` / `禁用` (`C2` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Check the offset sign carefully: `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative undervolt)!**  
> This `A134C001` v5.6 engine supports `-5 ~ -110 mV` (`5 mV` steps); if `偏移符号` is left at `[+]`, that voltage offset has no effect.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses official V6.0 native ReBAR, so **no need to run `ReBarState.exe`**. Reboot and verify all-core turbo, independent negative offsets, and Resizable BAR in HWiNFO / CPU-Z / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`T8ZH_V60_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`T8ZH_V60_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`T8ZH_V60_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen, cannot enter BIOS, or get no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy display card without UEFI GOP support, choose `[2]` Stock-Defaults (`T8ZH_V60_DEF_8M.bin`) in the flash script, or swap in a UEFI-capable GPU to enter BIOS and enable CSM.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) in BIOS after flashing;
2. Whether `Above 4G Decoding` and `Re-Size BAR Support` (`Re-Size BAR 显存智取`) are both `Enabled` and `CSM` is `Disabled` in BIOS;
3. Whether your OS boots from a GPT partition in UEFI mode, and whether your GPU hardware and driver support ReBAR. This build requires no `ReBarState.exe`.

**Q: How do I roll back to my pre-flash BIOS or the stock factory image?**  
A:
- **Roll back to pre-flash BIOS**: Open an elevated terminal in the kit directory and run the following command to restore the auto-generated 8MB backup:
  ```bat
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  ```
- **Roll back to stock factory image**: Copy the official stock 16MB image [`原厂底包/T8V60.bin`](原厂底包/T8V60.bin) in this directory to the current directory and run:
  ```bat
  fptw64.exe -f T8V60.bin
  ```
- **Restore original Windows microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) and press `R` to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized following the [X99-TF V3.0 Mod](../Huananzhi-X99-TF-V3.0/README.md) architecture based on the official HUANANZHI **X99-T8 GAMING V6.0** BIOS `T8V60.bin` (2026-04-17, `$FID = HN368001`, source: <https://www.huananzhi.com/list_6/648.html>):

1. **Stock Base + Full Preservation of `X99-T8` Hardware & DMI Identifiers**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME) of `T8ZH_V60.ROM` is byte-for-byte identical to official stock `T8V60.bin` (fully preserving V6.0 PCH Straps and Winbond `EF 40 18` / EON `1C 71 18` SPI VSCC tables);
   - The latter 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`HUANANZHI / X99-T8 / V6.0 / HNZ-202604172026`), and the kit bundles the official T8 V6.0 updated `fparts.txt` (supporting `W25Q128`, `EN25QX128A`, `FM25W128`, `XM25QH128D`, `GD25Q128E`, and other 16 MB SPI chips).
2. **`A134C001` v5.6 Fully Dynamic Menu-Linked Turbo Unlock & 3-Rail Independent Undervolt Engine**:
   - Fully relocated for V6.0's `IntelSetup` struct (`DataSize = 0x17A4`, `OverClocking Feature = 0x15F8`, `PL1/PL2 = 0x138F/0x1396`, `Core Max OC Ratio = 0x161A`, `Core Voltage Offset = 0x161E/0x1620`, `CLR Max OC Ratio = 0x1655`, `CLR Voltage Offset = 0x1659/0x165B`, `SA Voltage Offset = 0x165E/0x1660`, `CLR Min Ratio = 0x1780`; 3-site unlock patch applied to `PpmInitialize` with PE CheckSum recalculated);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, default `启用`/`Enabled`); set to `禁用` (`Disabled`) to skip all voltage and turbo modifications in one click;
   - **3-Rail Independent Undervolt (IA / CLR / SA)**: Dynamically reads Core / Ring / SA offset settings and writes independently to `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probes `0x80000310` before writing `0x80000311`, supporting `-5 ~ -110 mV`, `5 mV` steps, safe `0 mV` default);
   - **SDM-Standard Hardware Check**: Strictly follows `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on E5 v4 or microcode-loaded CPUs;
   - **IFR PL1/PL2 & PCU CSR Power Limit Sync (`MSR 0x610` + `0x0A0040E8/EC`)**: Reads IFR-configured PL1/PL2 (`0`/disabled falls back to `205W / 230W`, clamped at `300W / 350W`) and writes in sync to `MSR 0x610` and PCU CSR `0x0A0040E8/EC`.
3. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In)**:
   - Cleanly removes only `0x306F2` (Haswell-EP production microcode) from `FV_BB` and the FIT table, fully retaining `0x306F1`, `0x406F0`, and **`0x406F1` rev `0x0B00002E` (Broadwell-EP E5 v4 production)**.
4. **Official Native Resizable BAR (No `ReBarState.exe`)**:
   - Enables V6.0 `PciBus`'s built-in PCIe Extended Capability `0x15` native ReBAR engine, defaulting `Re-Size BAR 显存智取` (`Re-Size BAR Support`) and `Above 4G Decoding` to `Enabled` and `CSM Support` to `Disabled` out of the box after clearing CMOS.
5. **Chinese–English Reference & Annotation Menus + Homologous 16px Bitmap Font**:
   - Fully localized `Setup`, `PlatformSetup`, and `AMITSE` (including V6.0's updated `F3 / F4 / <K> / <M>` shortcut hints), with `[Original English Name]` pinned on the first line of the right-pane Help plus `[本固件]` effective behavior notes;
   - Embeds the homologous `SimSun 16px` 1bpp bitmap font (`103` narrow + `807` wide) with **0 missing glyphs** across the entire firmware.
6. **Full 4-Store Out-of-the-Box Default Sync** (`FV_NVRAM`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `OverClocking Feature = Enabled`, `Overclocking Lock = Disable`
   - `CPU C State = Enable`, `Package C State limit = C2 state`, `CPU C3/C6 report = Disable`
   - `Above 4G Decoding = Enabled`, `Re-Size BAR Support = Enabled`, `CSM Support = Disabled`
   - `ACPI Sleep State (S3) = Disabled`
   - Retains all new V6.0 stock features: TPM 1.2 / 2.0 / TCM, SmartFan IV fan control, S5 RTC scheduled power-on, HDD Security, NVMe info page, `PCH DMI ASPM = Disabled`, and `PCIe L1 Substates = Disabled`.
7. **Hidden OC & Memory Menu Unlocks (`Platform` IFR)**:
   - Removes `SUPPRESS_IF` hiding restriction under non-K Xeon E5 CPUs for **`超频功能总开关` (`OverClocking Feature`, Form `0x03F0`)** (`OverclockingSupport == 0 → 0xFF`), ensuring Xeon CPUs can directly access Core/Ring multiplier and voltage menus under `Intel 平台设置`;
   - Also removes hiding restrictions for **`页面策略 / 内存训练` (`Page Policy / Memory Training`, Form `0x007D`)** and **`XE 倍频限制` (`XE Ratio Limit`, Form `0x0381`)**.
8. **Windows 10/11 Microsoft-Signed Microcode Safe Bypass (`微码开关工具.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding the automatic repair loop caused by deleting or renaming directly.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-T8-V6.0/
├─ T8ZH_V60_8M.bin                 # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ T8ZH_V60_DEF_8M.bin             # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ T8ZH_V60.ROM                    # 16MB full image (official T8V60 IFD/ME + modded BIOS region)
├─ T8ZH_V60_DEF.ROM                # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat       # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                       # Chinese documentation
└─ 原厂底包/
   └─ T8V60.bin                    # Official stock X99-T8 V6.0 (2026-04-17) default BIOS backup
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`T8ZH_V60_8M.bin`** | 8,388,608 | `8d94df0f293dfa14c9d5f5ac03cbae70` | `0a2973414d82a7fe6ad314fa22a9f3bd2c276d5425a59873807684e12b0f7a03` |
| **`T8ZH_V60_DEF_8M.bin`** | 8,388,608 | `396b96939ff8a2330aeb37bef35af514` | `80d966d5151d9f2812529d56dda36e7c9b0086749cf28b2e23153d3ba488fadf` |
| **`T8ZH_V60.ROM`** | 16,777,216 | `1541b5dfb955de0c01b8d1d4f39ba7c1` | `32b5f1d0a1bcf994ef77cbdb438a12ce552418a6eed919898744d9dd0758aed5` |
| **`T8ZH_V60_DEF.ROM`** | 16,777,216 | `d7c4282ca9523983b77c629e8d446ea6` | `243c1a83647c8d903b82143d963683d38d94ca2e97bce654e7b936506e1e780e` |
| `原厂底包/T8V60.bin` | 16,777,216 | `dc530df83a95d1a9346904db04e81ebe` | `756653ac9fecd13ac7c627966faaf79f7d618e14bad381532f0a5070deabad79` |

</details>
