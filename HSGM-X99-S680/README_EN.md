# HSGM X99-S680 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `HSS680ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `HSS680ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HSGM X99-S680 (Single-Socket LGA2011-3 DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, 16MB SPI Flash, `$FID = FLX99011`, `2022-05-07`, `NCT5532D`) ｜ **Verification Status**: ✅ Community-tested ([website Waline #45](https://snow930.github.io/boards/hsgm-x99-s680/#checkin): `SnowMod-HSS680-v5.5` tuned variant `HSS680ZH_8M.bin` successfully flashed and booted into the OS, `E5-2698B v3` + 4 GB DDR3 + Radeon HD 7700 Series; the diagnostic report shows `ReBAR_ACTIVE`, while actual all-core frequency and other functions remain unverified)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSS680/HSGM-X99-S680-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`原厂底包/x99s680.rom`](原厂底包/x99s680.rom) inside the GitHub Discussion #56 upload package `x99s680.zip` (`$FID = FLX99011`, `2022-05-07`, 16MB), preserving the stock first 8MB IFD/ME (`ME 9.1.37.1002`), factory graphical Splash Logo, hardware drivers, and factory board model. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR via the ported stock `PciBus` ReBAR engine from `Huananzhi-X99-TF-V3.0` and full S3 resume restoration via `A134S3Pei`.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font (`891` glyphs: `103` narrow + `788` wide) with `missing_glyphs=0` across the entire firmware, 100% preserved format specifiers, and 0 dirty-mistranslation blacklist hits.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting + S3 Resume (`SnowMod v5.6`)**: No external EFI driver required — built-in `A134C001` v5.6 engine (diagnostic variable `Sm17CBA134D`, tailored to this board's `IntelSetup` total length `0x17CB`) plus the 32-bit XIP `A134S3Pei` S3 resume driver lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Ported Native ReBAR Out of the Box (No Tool Needed)**: Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0` (relocated `Setup=0x72`, bound to `Above 4G Decoding @ Setup[0x3A]`), with `Above 4G Decoding` and `Resizable BAR Support` enabled and `CSM` disabled by default on the Sweet-Spot build — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + NVRAM Cleanup + Out-of-the-Box Stability**: Unlocks hidden overclocking/memory menus; this board's `0x0081` memory timings & voltage manual override is already natively exposed, so no 15-byte `EFI_IFR_REF` insertion is needed; the Sweet-Spot build enables `ACPI Sleep State = S3` by default; dirty NVRAM from live dumps has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
* **Win10/11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `微码开关工具.bat`, fully compatible with Win10/11.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Chipset (Never Cross-Flash)**: This firmware is **strictly for HSGM X99-S680 (DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, `$FID = FLX99011`, `2022-05-07`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto other brands or other X99 models!** Always back up your stock ROM first. If a board fails to POST or hangs on a code, use an SPI programmer to write the full 16MB `.ROM` or your original backup (never flash an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`HSS680ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** and `ACPI Sleep State = S3` enabled by default.
>    * Choose **`[2]` Stock-Defaults Variant** (`HSS680ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled and the stock sleep setting (stock S3 disabled) by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\HSS680\`) and prefer running **`一键刷写BIOS.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\HSS680\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. Sweet-spot builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`** (`*_DEF` keeps `0 mV` stock). Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.6 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Safe Bypass & Verify

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. This build uses the ported native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`HSS680ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`HSS680ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`HSS680ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`HSS680ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Resizable BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
* **Restore original Win10/11 microcode**: Run **`微码开关工具.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `x99s680.rom` inside the GitHub Discussion #56 upload package `x99s680.zip` (`$FID = FLX99011`, `2022-05-07`) (verified for all FV/FFS checksums, LZMA streams & inner section alignment, SimSun 16px zero-missing-glyph bitmap font, dirty NVRAM cleanup, and byte-for-byte stock non-target region parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + `ME 9.1.37.1002`) of both `HSS680ZH.ROM` and `HSS680ZH_DEF.ROM` is byte-for-byte identical to [`原厂底包/x99s680.rom`](原厂底包/x99s680.rom);
   * Fully preserves the stock graphical Splash Logo and display mode (`640×480` mode untouched);
   * Branding updated to `SnowMod-HSS680-v5.5`, system product name `X99-S680 (SnowMod-X99BIOS)`, board version `V1.0 / SnowMod-v5.4`;
   * Dirty NVRAM from the live dump has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized menus while keeping `x-UEFI-AMI` byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and `[Above 4G Decoding]` anti-garble warning;
   * Built an **891-glyph** (`103` narrow + `788` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified with `missing_glyphs=0`, 100% format-specifier parity, and 0 dirty-mistranslation blacklist hits.
3. **`A134C001` v5.6 + `A134S3Pei` S3 Resume**
   * Injected `A134C001` v5.6 (`Sm17CBA134D`) tailored to this board's `IntelSetup` (total length **`0x17CB`** bytes), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` for seamless full-state restoration after S3 resume;
   * This board's `ACPI Sleep State` natively offers S3: the Sweet-Spot build enables `S3 (Suspend to RAM)` by default, while `_DEF` keeps the stock disabled setting.
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Unlocks hidden overclocking/memory tuning menus;
   * This board's `0x0081` memory timings & voltage manual override is already natively exposed, so no 15-byte `EFI_IFR_REF` insertion or pointer shifting is needed (`need_form81=false`).
5. **Microcode Set (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In)**
   * Microcodes in the firmware: `0x0406F1 (rev=0xB000040)`, `0x0406F0 (rev=0x14)`, `0x0306F1 (rev=0x14)`.
6. **Ported Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0`, relocated to `Setup=0x72` (`pcie_shift = 28`), bound to `Above 4G Decoding @ Setup[0x3A]`, with `policy_map` synced (`14→14`, `49→77`, `64→92`, `30→58`, `32→58`, `31→59`);
   * Default storages sync `Above 4G Decoding` and `Resizable BAR Support` to `Enabled` and `CSM` to `Disabled`, so no `ReBarState.exe` is needed after clearing CMOS.
7. **Default Store Sync + `_DEF` Stock-Defaults Companion**
   * Sweet-Spot defaults: `Above 4G Decoding = Enabled`, `Resizable BAR Support = Enabled`, `CSM Support = Disabled`, `ACPI Sleep State = S3`;
   * **`HSS680ZH_DEF_8M.bin` / `HSS680ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock factory defaults (keeping stock CSM enabled and the stock sleep setting disabled).

**Localization & integrity verification results (`localize_verify`)**:

```text
[PASS] Modified FV[1] (0x890000..0xd60000): 217 FFS checksums & 204 LZMA streams OK
[PASS] All non-target regions (FD/ME/NVRAM/Microcode/Untouched FVs) are byte-identical to stock
[PASS] PE .text/.data/.reloc & x-UEFI-AMI integrity verified across all modified modules
[PASS] Format specifiers 100% preserved across all modules
[PASS] SimpleFont coverage: 891 glyphs (103 narrow + 788 wide), missing_glyphs=0
[PASS] Dirty mistranslation blacklist hits: 0
ALL VERIFICATION CHECKS PASSED!
```

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
HSGM-X99-S680/
├─ HSS680ZH_8M.bin                      # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ HSS680ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ HSS680ZH.ROM                         # 16MB full image (stock IFD/ME + modded BIOS region)
├─ HSS680ZH_DEF.ROM                     # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ README.md / README_EN.md             # Chinese & English documentation
└─ 原厂底包/
   └─ x99s680.rom                       # Stock 16MB base image ($FID = FLX99011, 2022-05-07)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`HSS680ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `5d3c2b0c9e92518c81a7e6e18b8212a0` | `95034d3edc00ed1dc5854b1f93e19da6e89d2009cc1bc5cc5dd7b640178aa1ad` |
| **`HSS680ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `b954be173b5944f00f81512badbc2ab1` | `5ed60fdfa325d2abcdd91ad895ad91f720d4ea4f4a8527ce6aa2b77b0cc2b59d` |
| **`HSS680ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `2cf438e5298f974b11dea94b3147bb49` | `c5cecbe8d60f14b0c15d3e56b243f0db3836dc8180c1c0fb8c75ff0b4816674e` |
| **`HSS680ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `7a5b6f99cb47c491eb11076a8faff1f0` | `23db66c8401fcdb685a6593d17a2f7b7f268bc8b033eaee43c9cc3dc6b443601` |
| [`原厂底包/x99s680.rom`](原厂底包/x99s680.rom) | `16,777,216` | Stock 16MB base image (`$FID = FLX99011`, 2022-05-07) | `DB1AE0B3E316265C76AC2903E3D34F93` | `A0340F882E8BC75F23E74AE8DCBF0424C5399153CA19B1B40B147D23B3FC8CF4` |

</details>
