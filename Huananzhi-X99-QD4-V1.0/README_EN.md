# HUANANZHI X99-QD4 V1.0 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `QD4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `QD4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI **X99-QD4 V1.0** (Single-Socket LGA2011-3, 16MB SPI Flash, `$FID = H81X9903`) ｜ **Verification Status**: ✅ Community-tested ([Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5): `E5-2660 v3` microcode `0x0`, full-load all-core `3.27 GHz`, GPU-Z native `Resizable BAR = Enabled`, `BAR1 = 8192 MB`)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-QD4 V1.0** 16MB firmware [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin) (2022-10-10), with stock IFD/ME, SMBIOS/DMI, and hardware drivers fully preserved. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR support included.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR Undervolting**: No external EFI driver required — integrates the hardware-proven classic `A134C001` engine (paired with the untouched stock `PpmInitialize`) to adjust Core (IA) and Ring/Cache (CLR) negative voltage offsets and multipliers directly in BIOS, starting safely at `0 mV`; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (No Tool Needed)**: Transplanted homologous native `PciBus` bound to `大于 4G 地址解码` (`Above 4G Decoding`) — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Out-of-the-Box Stability Tuning**: Pre-tuned C-State defaults (C2 Package limit, C3/C6 disabled), PCIe ASPM/L1 power-saving disabled, and fast boot with MemTest disabled to reduce idle freezes and GPU drop-out risks when undervolting.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Notes**: Strictly for **HUANANZHI X99-QD4 V1.0** (16MB SPI Flash, DDR4) — NEVER cross-flash across models; **in particular, [`X99-QD3`](../Huananzhi-X99-QD3/README_EN.md) (DDR3) shares `$FID = H81X9903` — NEVER cross-flash between DDR3 and DDR4 boards (will not POST)!** Verified on real hardware by a community member (`E5-2660 v3` turbo unlock + native ReBAR both working normally); still keep a backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`QD4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`QD4ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Using `一键刷写BIOS.bat` is safest — it leaves your stock ME and LAN MAC untouched and automatically creates `本机备份/<run>-BIOS备份.bin` before flashing.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)
1. Download and extract the flash kit to a **short ASCII-only path** (e.g., `D:\QD4\`, not on the Desktop or in folders with non-ASCII characters).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed
1. After rebooting from the flash, enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot) (or power off and clear CMOS) so native ReBAR and the new defaults take effect.
2. By default, the OC master switch and native ReBAR are enabled and voltage offsets are `0 mV`. To lower temperatures or power draw, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below:

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Explanation |
| :--- | :--- | :--- |
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Set to `Disabled` to skip all turbo unlock and undervolting in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, max `110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` (leave default) | Classic stable `A134C001` tunes only IA and CLR rails; leave at `0` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **The offset prefix MUST be `[-]` (negative undervolt)!** Setting `[+]` positive values has no effect (the engine only processes negative offsets; positive values are ignored).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Optional Win10/11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)
1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
   > **NEVER manually delete** `System32\mcupdate_GenuineIntel.dll` — Win10/11 will enter an automatic repair BSOD loop!
2. **Reboot your PC** and open **GPU-Z / CPU-Z / HWiNFO** to verify all-core turbo, IA/CLR undervolting, and Resizable BAR are active (**no need to run `ReBarState.exe`**).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`QD4ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`QD4ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`QD4ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

* **Q: What if I get a black screen or cannot boot into OS after flashing?**
  * Usually this is because an older GPU/mining card does not support CSM disabled, or the OS disk uses Legacy MBR boot. Power off and clear CMOS first; if it stays black, swap in a UEFI-capable GPU to boot and either flash the **`_DEF` Stock-Defaults variant** or re-enable `CSM 支持` (`CSM Support`) in BIOS.
* **Q: Why is there no separate ReBAR toggle under "Above 4G Decoding" in BIOS?**
  * **This is by design**. This board's native `PciBus` binds ReBAR directly to `大于 4G 地址解码 (Above 4G Decoding)` (enabled by default), so no separate sub-toggle is required.
* **Q: What if GPU-Z shows Resizable BAR as Disabled?**
  * Click the `Resizable BAR` button in GPU-Z to see which item says `No`. Common causes: ① the GPU itself does not support it (e.g., RTX 20-series or older NVIDIA cards, mining cards); ② CSM was manually enabled; ③ the OS uses MBR instead of pure GPT UEFI boot.
* **Q: How do I roll back to my pre-flash BIOS or the official stock BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  * **Method 2 (Restore stock HUANANZHI factory BIOS)**: Place the archived stock image [`QD4V10.bin`](原厂底包/QD4V10.bin) in the flash directory and run `fptw64.exe -f QD4V10.bin` as Administrator for a full-chip restore.
  * **Restore official Win10/11 microcode**: Run `微码开关工具.bat` again and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details (SnowMod-QD4-v5.6 / Native PciBus / Defaults Sync)</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   * Source: Official `X99-QD4V1.022-10-10.rar` → <https://www.huananzhi.com/attach/Drive/X99-QDDrive/X99-QD4V1.022-10-10.rar> (`$FID = H81X9903`, BIOS version `5.11` / date `2022-10-10`).
   * The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `QD4ZH.ROM` is byte-for-byte identical to [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin);
   * Fully preserves stock `DAF4BF89` SMBIOS static table Type 0 (`American Megatrends Inc.` / `5.11` / `10/10/2022`) and Type 2 vendor/model (`HUANANZHI / X99-QD4`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-X99BIOS (AMI)` / `SnowMod-QD4-v5.6` / `01/01/2027`), Type 1 Product Name (`X99-QD4 (SnowMod-X99BIOS)`), Type 2 Version (`V1.0 / SnowMod-v5.5`), and the first Type 11 OEM string at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Concise Chinese in the left pane, `[Original English]` pinned on the first line of the right-pane help; localized `Setup` (547 labels / 127 help), `Platform` (4310 labels / 862 help), and `AMITSE` (152 strings);
   * Injected a **918-glyph** (103 narrow + 815 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **Classic `A134C001` Fully Dynamic Turbo Unlock + Independent IA/CLR Undervolt + Untouched Stock `PpmInitialize`**
   * Injected the hardware-proven classic `A134C001` driver for this board's `IntelSetup` (total size **`0x17CB`**) (dynamic all-core turbo unlock and 2-rail IA / CLR `[-]` independent undervolting);
   * **Preserves untouched stock `PpmInitialize (3FFCAE95)`**: [Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5) hardware troubleshooting confirmed that patches skipping `PpmInitialize` RAPL flow trigger a `12x (1.2 GHz)` clock lock on `X99-QD4`, so `SnowMod-QD4-v5.5` release restores the stock `PpmInitialize` + classic `A134C001` pairing (verified on `E5-2660 v3` at full all-core `3.27 GHz`).
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Removed hiding restrictions on `OverClocking Feature (0x03F0)` (`EqIdVal(0x13D7,0x00)` → `0xFF`), `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)` (`SUPPRESS TRUE → FALSE`);
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively reachable on this board, so **no 15-byte `EFI_IFR_REF` was inserted** and `$SPF (FE612B72)` only syncs 15 default items without pointer shifting.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Preserves `MPDT`)**
   * Removed `0x000306F2 rev 0x0000003D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`** (2019-06-18);
   * Microcode region compacted forward (`0xFF` after `0x17C00`), `MPDT` preserved in place, and `FIT` updated to `0xFFE7BBA0 / 0xFFE843A0 / 0xFFE8BFA0` + 1 empty slot (all `0xFF`); stock `FIT[0]` `C_V=0` convention left unchanged.
6. **Native `PciBus` Resizable BAR Enabled Out of the Box (Path B: Homologous Port)**
   * Disassembly confirmed this board's stock `PciBus (3C1DE39F)` is **byte-for-byte identical** to HUANANZHI `TF V3.0` / `PF7` and **contains no PCIe ExtCap `0x15` branch (i.e., no native ReBAR)**, so the proven homologous native `PciBus` from `TF V3.0` was transplanted (replacing external `ReBarDxe`);
   * The transplanted module directly reads this board's `Setup (0x53)` and `IntelSetup (0x17CB)`, **binding the ReBAR policy byte to `Above 4G Decoding = 0x1E`**: `Setup`/`Platform` IFR variable mappings match `TF V3.0` 1-to-1 (`Setup 70/70`, `Platform 4742/4742`, 0 differences).
7. **Full 4-Store Default Sync**
   * `FV_NVRAM StdDefaults` + `9221315B` template + `$SPF` + `Setup/Platform IFR` synced to sweet-spot defaults: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled` (inverted logic `RAW=1`), `Above 4G = Enabled`, `CSM = Disabled`, `ACPI Sleep State = Suspend Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `PCIe Root Port 1~8 L1 Substates = Disabled`, `MemTest = Disabled`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Enabled`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-QD4-V1.0/
├─ QD4ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ QD4ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ QD4ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ QD4ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat      # DOS: full 16MB flash scripts
├─ 微码开关工具.bat           # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ 原厂底包/
   └─ QD4V10.bin                       # Stock 16MB base image ($FID = H81X9903)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `3b60728250c3b49e86ef6504aef8a9e4` | `21a23c4f63c838e197205591215b3281fe730a461d565f10af37f2b29f299d41` |
| **`QD4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `b91921ccf83c96f3343eb0e1a1f9c8e1` | `3c0c5f9bddb03936027ab2132fdfc2ecb0a26e40765ed32005f99c23b18facf5` |
| **`QD4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `23097031defcbb48fb4d95fbd4a4af9f` | `a767c1277470589ec07eab503fd78cc7fae8fc3e01d853e045fedbca04ffb54d` |
| **`QD4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `f040bcafcaa8ff1db65bedca42ebde2f` | `6262a3fe4be8c01737c186a94954bc996ed6f66f56526b181c1e1cfbb148a3b9` |
| [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin) | `16,777,216` | Stock 16MB base image (`H81X9903`, 2022-10-10) | `1b8da14b7968af4f76f35c1204ccd7e5` | `67fb351308197c5a4fa4dd9343b0470ed99a682e7e6e4f18ee060337ea2447c0` |

</details>
