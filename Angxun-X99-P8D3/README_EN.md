# Angxun X99-P8D3 V2.2 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `P8D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `P8D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Angxun X99-P8D3 V2.2 (Single-Socket LGA2011-3, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested (POST only)<br>
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from Angxun's **X99-P8D3 V2.2** factory 16 MB firmware [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) (`12/30/2025`), completely preserving factory IFD/ME, Type 2 board identifiers, and hardware drivers, and providing Chinese–English reference & annotation menus, E5 v3 full-dynamic turbo unlock, 3-rail independent undervolting, PCU CSR RAPL sync, and native ReBAR.

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds a `919`-glyph `SimSun 16px` bitmap font, verified with 0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits.
- **E5 v3 All-Core Turbo Unlock + IA/CLR/SA 3-Rail Undervolt + Power-Limit Decoupling**: Built-in `A134C001` v5.6 full-dynamic engine supporting 3-rail `5–110 mV` independent negative offsets on Core (IA), Ring/Cache (CLR), and System Agent (SA), plus PCU CSR sync and `PpmInitialize` decoupling (default fallback `205W/230W`, ceiling `300W/350W`); automatically keeps voltage tuning while skipping multiplier unlock on E5 v4 CPUs.
- **Factory Native Resizable BAR**: Stock `PciBus` already supports ReBAR natively and has been relocated/adapted; `Above 4G` and `Re-Size BAR Support` are enabled and `CSM` is disabled by default — no need to run `ReBarState.exe` or `ReBarDxe`.
- **Out-of-the-Box Stability Tuning**: Master OC switch enabled and sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV` (`*_DEF` keeps `0 mV`) for mild sweet-spot defaults (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `Tau=56s`, `1.2x/1.4x TDP`; `*_DEF` stays stock `0 mV`); Package C-State limited to `C2` with `C3/C6` disabled to prevent low-load droop freezes; hidden OC menus unlocked (memory timings already open in stock). Includes a Stock-Defaults edition image for legacy GPUs without GOP.
- **Win10/11 Microcode Safe Bypass**: Bundled with `微码开关工具.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status**: Confirm your board is **Angxun ANGXUN X99-P8D3 V2.2 (Single-Socket LGA2011-3, 16 MB SPI Flash)** before flashing. All container checks, bitmap checks, and disassembly audits have passed. A QQ group member confirmed POST after flashing an X99-P8D3 but did not specify the PCB revision, image or hardware configuration. All-core turbo, ReBAR and stability remain unverified. Check `XP8D3005` and back up your BIOS before flashing.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**: The flash script prompts for one of two editions — for mainstream UEFI GOP-capable GPUs + GPT OS drives, select **`[1]` Sweet-Spot Default Edition** (`P8D3ZH_8M.bin`, CSM disabled, native ReBAR enabled out of the box); if you use a legacy GPU, mining card, non-GOP GPU, or are unsure about compatibility, select **`[2]` Stock-Defaults Edition** (`P8D3ZH_DEF_8M.bin`, keeps all modded features while keeping CSM enabled at factory defaults for safe display output).
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`一键刷写BIOS.bat`** (automatic hardware pre-check, backs up original BIOS to `本机备份/<run>-BIOS备份.bin`, and runs `fc /b` read-back verification after writing), leaving factory IFD/ME and NIC MAC untouched for lower risk.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-P8D3` folder in a **short ASCII-only path** (e.g., `D:\P8D3\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, reboot and clear CMOS once — or enter BIOS, press **`F3`** to load Optimized Defaults, and press **`F4`** to save and reboot.
2. At this point, master OC switch, native Resizable BAR (`Above 4G`), pure UEFI, and `C2` package limit are already active, starting safely at `0 mV` default voltage offset.
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust undervolting and multipliers as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or manual cap | `0` automatically unlocks max all-core turbo; set a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5–110 mV` range, `5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting cache too deeply to prevent WHEA errors (`5–110 mV` range, `5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before running; automatically and safely skips if Domain 3 is masked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **When adjusting voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** Entering `[+]` does nothing (the driver only handles negative offsets; positive offsets are ignored).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Optional Win10/11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using an **E5 v4 processor**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify all-core turbo, 3-rail negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`P8D3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`P8D3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`P8D3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`P8D3ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: GPU-Z still shows Resizable BAR as `Disabled` in Windows?**
  - Confirm your GPU and driver support ReBAR (e.g., RTX 30/40, RX 6000/7000, Intel Arc, etc.) and that Windows boots in pure UEFI mode (`CSM` disabled, GPT OS drive).
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are both `启用` (`Enabled`) in BIOS. This build uses native ReBAR — do not run `ReBarState.exe`.
- **Q: How do I roll back to my pre-flash backup or the official factory BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official factory BIOS**: Copy [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) to the kit root directory and run `fptw64.exe -f XP8D3005.bin`.
  - **Restore stock Win10/11 Intel microcode**: Run **`微码开关工具.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from Angxun's **X99-P8D3 V2.2** factory 16 MB firmware [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) (`$FID = XP8D3005`, BIOS version `5.11` / date `12/30/2025`, SMBIOS Type 2 preserves factory `INTEL / X99-P8D3`), with all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, byte-for-byte factory IFD/ME verification, and `capstone` disassembly audit completed.

1. **Full Preservation of Factory Base (IFD / ME / SMBIOS / Hardware Drivers)**:
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `P8D3ZH.ROM` is byte-for-byte identical to [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin);
   - Preserves factory `DAF4BF89` SMBIOS Type 2 manufacturer/product (`INTEL / X99-P8D3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-XP8D3-005`) and Type 2 Version at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**:
   - Fully localized core interactive menus of `AMITSE`, `Setup`, and `Platform`, injecting a **919-glyph** (`103` narrow + `816` wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` v5.6 Full-Dynamic Turbo Unlock + 3-Rail Undervolt + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**:
   - Injected `A134C001` v5.6 (`DEPEX = VariableWriteArch AND CpuCsrAccess`) matching this board's `IntelSetup` layout (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - Supports 3-rail independent `[-]` negative voltage offsets (`5–110 mV`, `5 mV` steps; `+` positive offsets blocked; with `RUN_BUSY` polling and `DL == 0` check) on IA (`0x80000011`), CLR (`0x80000211`), and SA (`0x80000310` probe followed by `0x80000311`);
   - `MSR 0x610` uses `IFR user-priority + 205W/230W fallback + 300W/350W clamp` (never setting `bit 63` Lock) and syncs RMW writes to Uncore PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (never setting `bit 31` Lock), paired with 3-site byte patches in `PpmInitialize (3FFCAE95)` to eliminate `MSR 0xCE[29]` overwrites and unconditional `0x0A0040EC[31]` lock at `ExitPmAuth` (note: CPUs with `MSR 0xCE[29] == 0` such as retail `E5-2696 v3` remain constrained by the chip's internal 145W fused sustained power ceiling).
4. **Hidden Overclocking Menu Unlocks (Memory Timings Already Open in Stock)**:
   - Removed hidden restrictions on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`; `Memory Timings & Voltage Override (0x0081)` is already directly open in stock and remains natively accessible (`$SPF` only syncs 16 default items without pointer shifting).
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**:
   - Removed `0x000306F2` from the `17088572` microcode region, preserving `0x000306F1`, `0x000406F0`, and **Broadwell-EP E5 v4 `0x000406F1 rev 0x0B000038`** (`2019-06-18`), while maintaining `FIT` and `MPDT`.
6. **Factory Native `PciBus` Resizable BAR Out-of-the-Box (Path A)**:
   - Stock `PciBus (3C1DE39F)` already natively supports PCIe ExtCap `0x15` and is relocated to this board's `Setup (0x7E)` / `IntelSetup (0x17CB)` with no porting or `ReBarDxe` needed; 4-store defaults enable `Above 4G` / `Re-Size BAR Support` and disable `CSM`.
7. **4-Store Default Synchronization**:
   - Default config: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
8. **Stock-Defaults Edition (`P8D3ZH_DEF_8M.bin` / `P8D3ZH_DEF.ROM`)**:
   - Preserves all modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/3-rail undervolt, microcode cleanup, native ReBAR, hidden menu unlocks, and branding) while **restoring all 4 default stores to factory defaults** (CSM enabled, Above 4G/ReBAR disabled, etc.) for out-of-the-box compatibility with **legacy / non-GOP GPUs that fail to display when CSM is off**.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

> **`原厂底包/` Folder Note**: [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) in this directory is the exact factory 16 MB BIOS image used as the base for this mod, kept for first-8 MB IFD/ME consistency comparison and factory rollback.

```text
Angxun-X99-P8D3/
├─ P8D3ZH_8M.bin                        # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ P8D3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ P8D3ZH.ROM                           # 16MB full image (factory IFD/ME + modded BIOS region)
├─ P8D3ZH_DEF.ROM                       # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ 原厂底包/
   └─ XP8D3005.bin                      # Factory 16MB base dump
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`P8D3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `66c6275014b49ef5ec58f61c919e8ee5` | `1c320e9fae3f87b0e8452c557b592294332fd83a696204eeaef8f688548ec190` |
| **`P8D3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `23b12b13f0904fb18572713109f66dc8` | `1043f45541f701f2ce3637e2c136718d6e3c2ad294f07ee94041ca1a57061f19` |
| **`P8D3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `afcf512aa1c9f5dd524b4ee4df658ee6` | `235bfc3abee63441a58349140063f2413bbe14e7e083b77586cd6b7cd1e626f3` |
| **`P8D3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `5a226a467415b80b05e1f31d213e0831` | `1ee0d635d07452008d2a519a750e3246ba4bec571980afd7c76de7d9072e313d` |
| [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) | `16,777,216` | Factory 16MB base dump | `f666507631f119714137c350bc4424aa` | `7c9a455b1d6bfa08dc1916165cc41c512c2bf8dc9ad144f584f3bdf751fe978f` |

</details>
