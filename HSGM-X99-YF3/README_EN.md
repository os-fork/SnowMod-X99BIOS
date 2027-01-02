# HSGM X99-YF3 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `YF3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `YF3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HSGM **X99-YF3** (Single-Socket LGA2011-3, 16MB SPI Flash, `$FID = G3X99911`, `2021-06-28`) ｜ **Verification Status**: ✅ Community-tested (Thanks to QQ group member **小手不要抖**: verified `E5-2696 v3` 12C/24T all-core `3.7 GHz` turbo, `1N` Command Timing working, and discovered that enabling the Windows microcode bypass increases memory latency from ~71 ns to ~83 ns)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HSGM **X99-YF3** English 16MB firmware [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin), with stock IFD/ME and hardware drivers fully preserved. Once flashed, you immediately get **Chinese–English reference & annotation menus, E5 v3 dynamic all-core turbo unlock + 3-rail independent undervolting + S3 resume persistence, transplanted native ReBAR, and out-of-the-box stability tuning**, without any external EFI driver.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font (`900` glyphs) with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting + S3 Resume**: No external driver required — built-in `A134C001` v5.6 engine + `A134S3Pei` lets you directly adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`) and multipliers in BIOS, starting safely at `0 mV`; E5 v4 CPUs also work drop-in with dynamic voltage tuning supported.
* **Built-In Native ReBAR (No Tool Needed)**: Transplanted native `PciBus` from homologous `G3X99911` (`HSGM-X99-PF7 NATIVE`) and bound to `大于 4G 地址解码` (`Above 4G Decoding`) — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden OC & Memory Menus Unlocked**: Exposes `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and restores the `Memory Timings & Voltage Override` (`Form 0x0081`) entry inside `Memory Configuration` with full `$SPF` cache synchronization; pre-tunes C-State (C2 Package limit, C3/C6 disabled), PCH DMI ASPM disabled, and MemTest disabled.
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Bundles a Microsoft-signed microcode bypass script, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Revision**: Strictly for **HSGM X99-YF3** (16MB SPI Flash, `$FID = G3X99911`, `2021-06-28`, SMBIOS `HSGM / X99`). Although it shares the same `G3X99911` underlying driver architecture with `HSGM-X99-PF7`, always confirm your board is **X99-YF3** — NEVER cross-flash onto other brands or different `$FID` batches. All containers, bitmap font, defaults, and disassembly audits have passed, and the build is **community-verified on real hardware** by QQ group member **小手不要抖** (`E5-2696 v3` turbo unlock and `1N` Command Timing confirmed working); always keep a stock backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`YF3ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`YF3ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Using `一键刷写BIOS.bat` is safest — it leaves your stock ME and LAN MAC untouched and automatically creates `本机备份/<run>-BIOS备份.bin` before flashing. If the board is already stuck on a POST code or black screen, use an **SPI programmer** to write a full 16MB `.ROM` (`YF3ZH.ROM` for modern UEFI GPUs, `YF3ZH_DEF.ROM` for non-GOP legacy GPUs) and clear CMOS — NEVER flash an `_8M.bin` image across the entire 16MB chip.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)
1. Download and extract the flash kit to a **short ASCII-only path** (e.g., `D:\YF3\`, not on the Desktop or in folders with non-ASCII characters).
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
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `50` / **`[-]`** | Start stress-testing from `-40 ~ -50 mV` (`5 mV` steps, max `110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Start from `-35 mV` to avoid WHEA errors from excessive cache undervolting |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Optional; safely skipped automatically if retail CPU does not support Domain 3 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **The offset prefix MUST be `[-]` (negative undervolt)!** Setting `[+]` positive values has no effect (the engine only processes negative offsets; positive values are ignored).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Optional Win10/11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)
1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
   > **NEVER manually delete** `System32\mcupdate_GenuineIntel.dll` — Win10/11 will enter an automatic repair BSOD loop!
2. **Reboot your PC** and open **GPU-Z / CPU-Z / HWiNFO** to verify all-core turbo, 3-rail undervolting, and Resizable BAR are active (**no need to run `ReBarState.exe`**).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`YF3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`YF3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`YF3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

* **Q: What if I get a black screen or cannot boot into OS after flashing?**
  * Usually this is because an older GPU/mining card does not support CSM disabled, or the OS disk uses Legacy MBR boot. Power off and clear CMOS first; if it stays black, swap in a UEFI-capable GPU to boot and either flash the **`_DEF` Stock-Defaults variant** or re-enable `CSM 支持` (`CSM Support`) in BIOS.
* **Q: Why is there no separate ReBAR toggle under "Above 4G Decoding" in BIOS?**
  * **This is by design**. This board's native `PciBus` binds ReBAR directly to `大于 4G 地址解码 (Above 4G Decoding)` (enabled by default), so no separate sub-toggle is required.
* **Q: What if GPU-Z shows Resizable BAR as Disabled?**
  * Click the `Resizable BAR` button in GPU-Z to see which item says `No`. Common causes: ① the GPU itself does not support it (e.g., RTX 20-series or older NVIDIA cards, mining cards); ② CSM was manually enabled; ③ the OS uses MBR instead of pure GPT UEFI boot.
* **Q: How do I roll back to my pre-flash BIOS or the official stock BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  * **Method 2 (Restore stock HSGM factory BIOS)**: Place the archived stock image [`X99YF3.bin`](原厂底包/X99YF3.bin) in the flash directory and run `fptw64.exe -f X99YF3.bin` as Administrator for a full-chip restore.
  * **Restore official Win10/11 microcode**: Run `微码开关工具.bat` again and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details (SnowMod v5.6 / Native PciBus / $SPF Form 0x0081 / Defaults Sync)</summary>

1. **Stock Base & Branding (IFD / ME / SMBIOS)**
   * The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `YF3ZH.ROM` is byte-for-byte identical to [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin) (`[:0x800000]` SHA-256 = `33616cfa071a9ab75c1903f45a21ee5fb8b4294f427129f858985599a5b360ea`);
   * Cleaned 698/660 live-dumped dirty NVRAM entries in stock `FV[0]/FV[1]`, rebuilding `FV[0]` as clean `StdDefaults`-only and erasing `FV[1]` to `0xFF`;
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (PE CheckSum recalculated, preserving `%04x` / `%x.%02x.%04x`); stock boot Logo (`7BB28B99`) preserved;
   * `SnowModBrandDxe` (`5A90D301`) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-YF3-v5.6` / `12/22/2026`), Type 1 (`X99-YF3 (SnowMod-X99BIOS)`), Type 2 Version (`YF3 / SnowMod-YF3-v5.6`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 vendor/model (`HSGM / X99`)**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Concise Chinese in the left pane, `[Original English]` pinned on the first line of the right-pane help; localized `Setup` (`478` labels / `118` help), `Platform` (`4310` labels / `862` help), and `AMITSE` (`155` strings);
   * Built a **900-glyph** (103 narrow + 797 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5.5 Fully Dynamic Turbo Unlock + 3-Rail Undervolt + S3 Resume + `PpmInitialize` Decoupling (2026-12-22 Upgrade)**
   * Adds **direct `MSR 0x601` (PP0 ICC current limit) control**, **removes the `-110 mV` undervolt cap**, and adds **`XE OC bypass`**; `PL1/PL2` remain `Auto` by default (manual up to `300W / 350W`).
   * Injected single-socket `A134C001` v5.6 (`DEPEX = 665E3FF6... AND 0067835F...`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`, `Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`, `PL1 = 0x13B5`, `PL2 = 0x13BC`);
   * Injected 32-bit XIP `A134S3Pei` (`A134C001-0002-...`, `ImageBase = 0xFFE9BB78`) into `FV[2]` for full S3 sleep/resume state restoration;
   * `PpmInitialize (3FFCAE95)` patched at 3 `sigA` sites to prevent `MSR 0xCE[29]` overwrites and `ExitPmAuth` lockouts (PE CheckSum recalculated, outer `0x13 DXE_DEPEX` preserved).
4. **Hidden OC Menu Unlock + Form `0x0081` & `$SPF` Synchronization**
   * Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Inserted the 15-byte `EFI_IFR_REF` (`Target = Form 0x0081`, `QID = 0x2852`, preserving outer `0x13 DXE_DEPEX`) inside `Memory Configuration (Form 0x0004)` in `Platform` IFR, shifted 2,112 `ControlPtr` offsets in `$SPF (FE612B72)`, updated `IfrInfo` (`207024 -> 207039`), appended `Form 0x0081` `CONTROL_INFO` (`[77/96]`), and updated `PageParentID` to `0x0004`.
   * **Factory `UncoreInitPeim` Command Timing `3N` Lock Fix (2026-12-22, Plan B)**: Following hardware feedback that `1N / 2N` in BIOS still booted as `3N`, disassembly confirmed stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N`, while manual `1N / 2N / 3N` genuinely takes effect**.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4, Preserves `MPDT`)**
   * Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, with `MPDT` fully preserved and `FIT` updated in sync.
6. **Native `PciBus` Resizable BAR Enabled Out of the Box (Homologous Transplant)**
   * Transplanted native ReBAR `PciBus (3C1DE39F)` from homologous `G3X99911` (`HSGM-X99-PF7 NATIVE`, inner sections strictly 4-byte aligned), binding ReBAR directly to `Above 4G Decoding (Setup+0x1E)`, enabled by default with `CSM` disabled — no `ReBarState.exe` needed.
7. **Full 4-Store Default Sync (Including `_DEF` Companion)**
   * `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR` (including explicit `CSM` / `OpROM` `EFI_IFR_DEFAULT`) synced to sweet-spot defaults: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `Storage/Video OpROM = UEFI`, `ACPI Sleep State = S3 (2)`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `MemTest = Disabled`; `*_DEF` reverts all 4 stores to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
HSGM-X99-YF3/
├─ YF3ZH_8M.bin                      # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ YF3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ YF3ZH.ROM                         # 16MB full image (stock IFD/ME + modded BIOS region)
├─ YF3ZH_DEF.ROM                     # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat         # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
├─ README_EN.md                      # English documentation
└─ 原厂底包/
   └─ X99YF3.bin                     # Stock 16MB base image ($FID = G3X99911)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YF3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `95c0d326cc393b864ede3fee808006d2` | `d23c3ea0904c467775407712932dbe0b8302d1e6b0c41c12e92042785ac99979` |
| **`YF3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `80570c199e9409d7ce3d216ddb77b0b4` | `2f74bc0a3ec1e3d2c59671de9449b4a2325634c2e783ac7f8ba4ee3cdc1222c3` |
| **`YF3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `7e88b0ab0bcc5919b8a5dae580a000b0` | `cd38001d3e600866f4f31b6cfcb847a3cdbdccb28aa143fa51f79f37dea60078` |
| **`YF3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `97024c64285679a64525d3495d7b6809` | `d8979ce396aa275bd4dd402b02f5fd07f9eb2deee2f848f415a4bcbc29a00e04` |
| [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin) | `16,777,216` | Stock 16MB base image (`G3X99911`, `2021-06-28`) | `dfe48c0ae50056f9c78f54b1bc80eced` | `21f3e9ffcf88e8701661c49f6b756dd5264760427e79c8cf86c3bd5870da8a57` |

</details>
