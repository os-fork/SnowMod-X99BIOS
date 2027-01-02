# JINGSHA X99-D8I+ / X99-D8I (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D8IZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `D8IZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JINGSHA X99-D8I+ / X99-D8I (Single-Socket LGA2011-3, `$FID = X99-D007`, `Ver: X99-D8I 007` / `10/17/2020`, 16 MB SPI Flash — both share the exact same stock base with identical IFD/ME/drivers and use this firmware directly; no separate X99-D8I request needed; strictly excludes dual-socket companion drivers)  
> **Verification Status**: ✅ Community-tested (official site check-in: E5-2698 v3 booted cleanly with ReBAR enabled; 2026-12-31 QQ group member **2698v3-劲鲨d8i** confirmed seamless operation on an **X99-D8I** board with `E5-2698 v3` after flashing stock BIOS via SPI programmer and then flashing the latest `v5.5` 8 MB image; builds on `v5.3` POST `79` fix and `v5.4` FV1 NVRAM tail default sync, upgraded to `v5.5`; all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph font, 4-store default sync, byte-for-byte stock IFD/ME parity, and `UEFIExtract` 0-warning checks passed)  
> **Quick Entry**: [📦 Download Integrated Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip) · [📄 Official Stock BIOS Backup](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) ｜ [中文说明](README.md)

This custom BIOS is deeply built on the stock JINGSHA **X99-D8I+** 16 MB firmware [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) (`$FID = X99-D007`, `Ver: X99-D8I 007` / date `10/17/2020`), delivering **Chinese–English reference & annotation menus, E5 v3 all-core turbo unlock with 3-rail independent undervolting, native Resizable BAR enabled out of the box, and hidden memory timing unlocks**, while fully preserving stock IFD/ME and hardware drivers.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs and no garbled text.
- **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting**: Injects the `A134C001` v5.6 driver to automatically unlock max all-core turbo at boot and lets you directly tune Core / Ring / SA negative voltage offsets and multiplier caps in BIOS (no repeated re-flashing needed).
- **Native Resizable BAR Out of the Box (No `ReBarState.exe`)**: Transplanted homologous native `PciBus` ReBAR driver linked via a single switch to `Above 4G Decoding` (`大于 4G 地址解码`), with pure UEFI and ReBAR enabled by default on the Sweet-Spot build to unlock modern discrete GPU performance.
- **Hidden OC & `0x0081` Memory Timings Fully Unlocked**: Exposes stock-hidden OC menus and the `Memory Timings & Voltage Override` entry so you can fine-tune memory timings and voltages directly in BIOS.
- **Precision Microcode Cleanup & Stability Defaults**: Cleans `0x306F2` microcode while retaining E5 v4 `0x406F1` support and `MPDT`, and enables C0/C1 Package limit and stability power defaults out of the box to balance temperature and undervolt stability.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **JINGSHA X99-D8I+ / X99-D8I (`$FID = X99-D007`, `Ver: X99-D8I 007` / `10/17/2020`, 8-series chipset `ME 9.1.40.1000` / `PCHSTRP0 = 0x0020D783`, shared stock base; Single-Socket LGA2011-3, 16 MB SPI Flash, strictly excludes dual-socket companion drivers)**. This firmware has been updated to **`SnowMod-JSD8I-v5.5`** (both v5.3 and latest v5.5 8MB builds ✅ verified on real hardware) — still ensure stable power and keep a backup before flashing.
> 2. **Choose `[1]` Sweet-Spot Default or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script prompts interactively — **for modern UEFI GOP-capable GPUs, choose `[1]` Sweet-Spot Default** (CSM off, Above 4G/ReBAR and stability presets enabled by default); **for older GPUs / non-GOP display cards, choose `[2]` Stock-Defaults (`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent black screens while preserving 100% of modded features (Chinese–English reference & annotation UI, turbo/undervolt, microcode cleanup, native ReBAR, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: Under Windows, strongly prefer running **`一键刷写BIOS.bat`**, which flashes only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions completely untouched for maximum safety.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended Method (8 MB BIOS-Only)**: Place the extracted `Jingsha-X99-D8I-PLUS` folder in a **short ASCII-only path** (e.g., `D:\D8I\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**. The script automatically performs hardware pre-checks, backs up the current BIOS region as **`本机备份/<run>-BIOS备份.bin`**, writes the image per your choice (`[1]` or `[2]`), and runs `fc /b` read-back verification (press **`Y`** when FPT prompts).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Reboot.
2. The OC master switch, native ReBAR (`Above 4G`), pure UEFI, and C0/C1 Package limit are now active by default on the Sweet-Spot build (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56 s`, `1.2x/1.4x TDP`, `C0/C1`; `_DEF` keeps stock `0 mV` defaults).
3. To undervolt, lower temps, or manually cap multipliers, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Explanation |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dynamic turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; manually cap for cooler sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | Avoids WHEA errors from excessive cache undervolting (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` first; safely skipped automatically if retail stepping fuses off Domain 3 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Setting `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Safe Bypass
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build uses native `PciBus` Resizable BAR, so **no need to run `ReBarState.exe`** — check `Resizable BAR` status directly in GPU-Z once in Windows.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`D8IZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`D8IZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`D8IZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: What if I get a black screen on boot, cannot enter OS, or get no display on an older GPU?**
  - The Sweet-Spot Default build disables `CSM` and enables `Above 4G Decoding` by default; some older GPUs or cards without UEFI GOP firmware cannot display in pure UEFI mode.
  - Clear CMOS first or temporarily swap in a UEFI-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`); alternatively, re-flash and select **`[2]` Stock-Defaults (`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`)**.
- **Q: What if GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you are using the Sweet-Spot Default build (or have ensured **`大于 4G 地址解码 (Above 4G Decoding)` = `启用` (`Enabled`)** and **`CSM 兼容支持` (`CSM Support`) = `禁用` (`Disabled`)** in BIOS).
  - Note: This board links native ReBAR directly to **`大于 4G 地址解码` (`Setup+0x1E`) via a single switch**, so having no separate `Re-Size BAR` option in the BIOS menu is normal — there is no need to look for another switch or run `ReBarState.exe`; also verify that your GPU/driver supports it and that your OS uses GPT pure UEFI boot.
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Roll back to stock factory image**: Copy [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) to the same directory and run `fptw64.exe -f Jingsha_X99-D8I-PLUS_orig.rom` (or flash with a programmer).
  - **Restore original Windows Intel microcode**: Run **`微码开关工具.bat`** again as Administrator and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `D8IZH.ROM` is byte-for-byte identical to [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) (original filename `劲鲨 X99-d8i+2020原bios.rom`, `$FID = X99-D007`, platform string `Ver: X99-D8I 007` / date `10/17/2020`);
   - Fully preserves stock `DAF4BF89` SMBIOS Type 2 manufacturer/model (`JINGSHA / X99-D8I`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-JSD8I-v5.6`) and Type 2 Version at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting a **906-glyph** (103 narrow + 803 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` v5.6 Fully Dynamic Turbo Unlock + 3-Rail Undervolt + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   - Injected single-socket `A134C001` v5.6 (`DEPEX = VariableWriteArch AND CpuCsrAccess`) for this board's `IntelSetup` (total size **`0x17A4`**, `OverClocking Feature = 0x15F8`, `Core Max OC Ratio = 0x161A`, `Core Voltage Offset = 0x161E`, `CLR Max OC Ratio = 0x1655`, `CLR Voltage Offset = 0x1659`);
   - Supports independent `[-]` undervolting across IA / CLR / SA (`5–110 mV`, `5 mV` steps), synchronized RMW writes to `MSR 0x610` and PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (without setting Lock), and 3-site anti-overwrite/anti-lock patches on `PpmInitialize (3FFCAE95)` (retail CPUs with `MSR 0xCE[29] == 0` such as `E5-2696 v3` remain bound by their 145W fused long-term TDP ceiling).
4. **Homologous Native `PciBus` Resizable BAR Port (Linked via Single Switch to `大于 4G 地址解码 / Above 4G Decoding`)**
   - Stock `PciBus` lacked the ExtCap `0x15` ReBAR branch, so native `PciBus (3C1DE39F)` was transplanted from homologous `Koenao-X99D4M4` and instruction-level relocated to this board's `Setup(0x55)` / `IntelSetup(0x17A4)` / `Above 4G (0x1E)`; `Above 4G Decoding` defaults to `Enabled` and `CSM` to `Disabled`, enabling native ReBAR out of the box (no `ReBarDxe` or `ReBarState.exe`).
5. **All Hidden OC & `0x0081` Memory Timings Unlocked + `$SPF` Offset Sync**
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`, inserted a 15 B `REF` to expose **`Memory Timings & Voltage Override (0x0081)`**, and verified exact `+15` shifting of **2,028** pointers in `$SPF (FE612B72)`.
   - **`SnowMod-JSD8I-v5.4` Fix Note (FV1 NVRAM default tail sync, retained in `v5.5`)**: v5.3 only synced the FV0 Setup/IntelSetup chain tails and both StdDefaults copies, leaving the FV1 Setup (5 B)/IntelSetup (25 B) tails at stock values (CSM=Enabled, Above4G=Disabled, Video=Legacy) — causing boot options to reappear after Restore Defaults but vanish after saving a setting. v5.4 (`12/15/2026`) synced both FV1 tails to their StdDefaults (`_DEF` = stock defaults), and the board was subsequently upgraded to `SnowMod-JSD8I-v5.5` (`12/23/2026`).
   - **`SnowMod-JSD8I-v5.3` Fix Note (Resolved POST `79` Hang)**: Rebuilt on stock base using **zero-compaction `FV[2]` in-place `PAD (0xF0)` slots** (never shifting untouched stock modules), strictly preserved `MPDT` at the stock microcode FFS tail `0xeaa260` (`end - 0x10`), and aligned `AMITSE` `DataDirectory[2].Size` (`0x2258 → 0xA609`); real-hardware verified with full native `PciBus` ReBAR and `A134C001`.
6. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed 2 copies of `0x000306F2` microcode and compacted forward, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000021`** (2017-03-01), and `MPDT`, with `FIT` updated in sync.
7. **Full 4-Store Default Sync**
   - Sweet-Spot Default config: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C0/C1`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
   - Stock-Defaults variant (`D8IZH_DEF_*`): Restores all 4 default storages back to factory stock defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while keeping 100% of all modded features above.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

> **`原厂底包/` Folder Note**: [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) in this directory is the stock 16 MB base BIOS image used for this mod, provided for first-8 MB IFD/ME parity verification and factory rollback.

```text
Jingsha-X99-D8I-PLUS/
├─ D8IZH_8M.bin                          # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ D8IZH_DEF_8M.bin                      # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ D8IZH.ROM                             # 16MB full image (stock IFD/ME + modded BIOS region)
├─ D8IZH_DEF.ROM                         # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat        # DOS: full 16MB flash scripts
├─ 微码开关工具.bat             # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # Chinese documentation
└─ 原厂底包/
   └─ Jingsha_X99-D8I-PLUS_orig.rom      # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D8IZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `6e2b97d17c62888315619418f5047c14` | `8c51edc6701e55e9d4b539ca59672bc241028f0d9a54b6053555a24d2debea3e` |
| **`D8IZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `1c951580bcd756d4949a5f7789a10c43` | `b0d9c01e3cbdcee2c3ba623db853d60628db8ad4e418d6f7a06b34bd1ed12e7f` |
| **`D8IZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `226bf454c8b6dcbed53f5225c3dc8d5b` | `99a671654721eaf21aacda57c44fe26268ecc3e75b9176a66758a3e6411c4aff` |
| **`D8IZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `33185a5ff5358a39090c302cc8a1a2fd` | `9a190686a9cf2f10969bf4ab66d26dead34458afb11a7e4e18b749726a099e74` |
| [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) | `16,777,216` | Stock 16MB base image | `8fbd40849bc15feeccd3418a71c4ccd9` | `a2cefde0e7007df9dd4f9400b68fcb1d023e629aa3af6221e00c1ecf27fb4fa2` |

</details>
