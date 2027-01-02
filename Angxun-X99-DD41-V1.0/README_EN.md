# Angxun X99-DD41 V1.0 Dual-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `DD41ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `DD41ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Angxun X99-DD41 V1.0 Dual-Socket (16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from Angxun's official **X99-DD41 V1.0** factory package [`原厂底包/X9D41005.bin`](原厂底包/X9D41005.bin) (`2024-06-02`). Completely preserves factory IFD/ME, SMBIOS/DMI hardware identifiers, TPM 1.2/2.0 stack, and factory memory/PCIe tuning parameters, delivering a Chinese–English reference & annotation UI, dual-socket full-dynamic turbo unlock, 3-rail undervolting, power-limit decoupling, and single-switch native ReBAR.

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds the same-lineage `SimSun 16px` bitmap font (`917` glyphs) with 0 missing glyphs and 0 blank bitmaps.
- **Dual-Socket Full-Dynamic E5 v3 Turbo Unlock + IA/CLR/SA 3-Rail Undervolt & Power-Limit Decoupling**: Built-in `A134C001` v5.6 main engine and `Dd41MpAll` dual-socket sync driver, supporting 3-rail `5–110 mV` independent negative offsets on Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` overwrites so menu PL1/PL2 (default fallback `205W/230W`, ceiling `300W/350W`) take effect; automatically skips multiplier unlock on E5 v4 CPUs while keeping dynamic voltage tuning.
- **Single-Switch Native Resizable BAR**: Transplants the same-lineage `X99-DD31` native `PciBus` ReBAR engine bound to `Above 4G Decoding` (no standalone ReBAR item in the menu is expected by design), enabled out of the box with `CSM` disabled — no need to run `ReBarState.exe`.
- **Out-of-the-Box Stability Tuning**: Master OC switch enabled and sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV` (`*_DEF` keeps `0 mV`) for mild sweet-spot defaults (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `Tau=56s`, `1.2x/1.4x TDP`; `*_DEF` stays stock `0 mV`); Package C-State limited to `C2` with `C3/C6` disabled; ASPM/L1/MemTest disabled and hidden OC & memory menus unlocked. Includes a Stock-Defaults edition image for legacy GPUs without GOP.
- **Win10/11 Microcode Safe Bypass**: Bundled with `微码开关工具.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status**: Confirm your board is **Angxun X99-DD41 V1.0 (16 MB SPI Flash)** before flashing. This release is completely rebuilt under SnowMod v5 following hardware-verified architecture with all container/PE/IFR/font checks passing, but **it has not yet been tested on real X99-DD41 V1.0 hardware** — always back up your current BIOS before proceeding.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**: The flash script prompts for one of two editions — for mainstream UEFI GOP-capable GPUs + GPT OS drives, select **`[1]` Sweet-Spot Default Edition** (`DD41ZH_8M.bin`, CSM disabled, native ReBAR enabled out of the box); if you use a legacy GPU, mining card, non-GOP GPU, or are unsure about compatibility, select **`[2]` Stock-Defaults Edition** (`DD41ZH_DEF_8M.bin`, keeps all modded features while keeping CSM enabled at factory defaults for safe display output).
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`一键刷写BIOS.bat`** (automatic hardware pre-check, backs up original BIOS to `本机备份/<run>-BIOS备份.bin`, 8MB size guard, and automatic `fc /b` read-back verification after flashing), leaving factory IFD/ME and NIC MAC untouched for lower risk.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-DD41-V1.0` folder in a **short ASCII-only path** (e.g., `D:\DD41\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, power off, disconnect AC power, and clear CMOS once — or reboot into BIOS, **Load Optimized Defaults**, and save & reboot.
2. At this point, `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `CSM` disabled, `Package C2 limit / C3 disabled / C6 disabled`, `PCH DMI ASPM` disabled, `PCIe RP1~8 L1` disabled, and `MemTest` disabled are already active, starting safely at `0 mV` default voltage offset.
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust as needed (on a dual-socket platform you only configure it once in the menu; [`Dd41MpAll`](src/README.md) automatically syncs to both CPUs):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting; setting to Disabled skips all `A134C001` and `Dd41MpAll` writes |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or `36` | `0` automatically unlocks max all-core turbo; set a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5–110 mV` range, `5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = auto ceiling) | Stepping down 1–2 bins significantly improves cache and IMC stability under heavy loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting cache too deeply to prevent WHEA errors (`5–110 mV` range, `5 mV` steps) |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` (`Uncore Voltage Offset / Offset Prefix`) | `0` ~ `30` / **`[-]`** | Safely skipped by the driver if retail Xeon does not support Domain 3; will not affect boot |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |
| `CPU C 状态控制 → 双路温控降频 (PROCHOT#)` (`Bi-directional PROCHOT#`) | `Bidirectional (normal input response)` (default) | Preserves normal bi-directional PROCHOT response |
| `功耗限制 → 长时/短时功耗限制` (`Long/Short Dur Pwr Limit`) | `220` / `250` (or up to `300` / `350` if cooling allows) | Driver falls back to `205 W / 230 W` when disabled or `0`; automatically clamps and enforces `PL2 ≥ PL1` |

> [!WARNING]
> **For all three voltage offset rails, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** The driver only handles negative offsets; `[+]` positive offsets are ignored (no overvoltage is applied).

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Optional Win10/11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using **E5 v4 processors**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify dual-socket all-core turbo, 3-rail negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`DD41ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`DD41ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`DD41ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`DD41ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: There is no standalone Resizable BAR switch below "Above 4G Decoding" in BIOS, and GPU-Z shows Disabled?**
  - The stock `Setup` layout on this board has no separate ReBAR field, so this build uses a **single-switch native ReBAR design**: ReBAR is bound directly to `大于 4G 地址解码` (`Above 4G Decoding`). Having no standalone ReBAR option in the menu **is expected by design**!
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) is `启用` (`Enabled`), `CSM` is `禁用` (`Disabled`), your OS drive is GPT-partitioned, and your GPU/driver supports ReBAR (no need to run `ReBarState.exe`).
- **Q: How do I roll back to my pre-flash backup or the official factory BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official factory BIOS**: Copy [`原厂底包/X9D41005.bin`](原厂底包/X9D41005.bin) to the kit root directory and run `fptw64.exe -f X9D41005.bin`.
  - **Restore stock Win10/11 Intel microcode**: Run **`微码开关工具.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from Angxun's official **X99-DD41 V1.0** package (`X99DD41V1.0_005_2024-6-2`, `EFI\ROM\X9D41005.bin`, `$FID = X9D41005`, SMBIOS `INTEL / X99-DD41 / V1.0 / MB-202406022024`, BIOS date `06/02/2024`), completely preserving factory IFD/ME, SMBIOS/DMI, TPM 1.2/2.0 stack, and factory memory/PCIe tuning parameters.

### 1. Core Architecture & Modded Features

1. **Factory Base + Full Preservation of IFD/ME/DMI/SMBIOS Static Tables**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME) of `DD41ZH.ROM` is byte-for-byte identical to the official `X9D41005.bin`;
   - The upper 8 MB BIOS region completely preserves factory `DAF4BF89` static SMBIOS data (`INTEL / X99-DD41 / V1.0 / MB-202406022024`, untouched byte-for-byte) and all stock UEFI drivers, bundled with the official `fparts.txt` (9,290 bytes).
2. **Chinese–English Reference & Annotation Menus + Same-Lineage 16px Bitmap Font**:
   - Fully localized from stock English `AMITSE` (169 entries), `Setup` (975 entries), and `Platform` (5,721 entries); right-pane help pins `[Original English Name]` on line 1 and appends **`[本固件]`** effective behavior notes on key OC, voltage, C-State, Above 4G, ReBAR, CSM, and ASPM items;
   - Preserves stock `AMITSE` executable code while embedding the same-lineage `SimSun 16px` 1bpp bitmap font (`103` narrow + `814` wide, `917` glyphs total), verified across all strings in all 3 modules with **0 missing glyphs**, 0 blank bitmaps, and 0 machine-translation blacklist hits.
3. **`A134C001` v5.6 + `Dd41MpAll` Dual-Socket Full-Dynamic Menu-Linked Turbo Unlock & 3-Rail Undervolt Engine**:
   - Precisely matches the X99-DD41 `IntelSetup` struct (**`DataSize = 0x17EC`**, measured offsets in table below); main engine injected into `FV_MAIN` (GUID `A134C001-0001-4C34-9A00-000000000001`, 8M image offset `0x3C5E10`, i.e., relative `0x334E10` inside `FV_MAIN`), plus dual-socket sync companion driver `Dd41MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`, 8M `0x3C8A70`, immediately following), both containing `0x13 DXE_DEPEX`, exact tail-pad-free `FFS.Size`, and low-base relocatable `PE32`;
   - Both drivers share the **`VariableWriteArch AND CpuCsrAccess`** dependency (`02 f63f5e66cc46d4119a380090273fc14d 02 5f836700509a3a438cbb852078197814 03 08`), guaranteeing `Dd41MpAll` dispatches strictly after `A134C001` and before `ExitPmAuth` lock;
   - **IA / CLR / SA 3-Rail `[-]` Undervolt**: Dynamically reads `Core / CLR / Uncore Voltage Offset` and `Offset Prefix`, writing `MSR 0x150` Plane 0 / Plane 2 / Plane 3 independently (Domain 3 probes `0x80000310` first and writes `0x80000311` only when `DL == 0`); accepts only negative offsets in `5–110 mV`, polling `bit 63 RUN_BUSY` before/after every access;
   - **SDM Standard Microcode Gating**: `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing all-core turbo unlock only when `CPUID == 0x000306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on E5 v4 while keeping dynamic voltage tuning;
   - **PL1/PL2 "IFR Priority + Safe Fallback"**: Reads `Long Pwr Limit Ovrd`/`Long Dur Pwr Limit` and `Short Dur Pwr Limit En`/`Short Dur Pwr Limit`, falling back to `205 W / 230 W` when `0`/disabled, clamping `PL1 ≤ 300 W`, `PL2 ≤ 350 W`, and enforcing `PL2 ≥ PL1`; performs RMW on `MSR 0x610` (preserving `Tau/Clamp`, **never setting `bit 63 Lock`**); syncs Socket 0 PCU CSR `0x0A0040E8` / `0x0A0040EC` via RMW (**never setting `0x0A0040EC[31]`**);
   - **`PpmInitialize` (`3FFCAE95`) 3-Site Patch Decoupling** (identical 5 bytes to the `Angxun-X99-P8D3` / `Jingsha-X99-8D3` release builds):
     * `+0x1FA0`: `jb` → `jmp`, preventing `PpmInitialize` from ever setting PCU `0x0A0040EC[31]` lock;
     * `+0x3003`: `jae` → `nop; jmp`, skipping PL1/PL2 reprogramming on `MSR 0x610` (no longer gated by `MSR 0xCE[29]`);
     * `+0x32D2`: `jae` → `nop; jmp`, skipping reprogramming of PCU CSR `0x0A0040E8/EC`;
     Ensures DXE-stage power limits written by `A134C001`/`Dd41MpAll` are never overwritten during BDS;
   - **Dual-Socket Sync Timing**: `Dd41MpAll` immediately attempts `EFI_MP_SERVICES_PROTOCOL` in `EfiDriverEntry`; if `CpuDxe` has not yet installed it, registers **`RegisterProtocolNotify` on both GUIDs** `…3D08` (AMI, 16 occurrences in this firmware) and `…3C08` (EDK2, 0 occurrences) to complete Socket 1 `MSR 0x150` / `0x1AD..0x1AF` / `0x620` / `0x610` / `0x194` sync prior to `ExitPmAuth`, with a `ReadyToBoot` fallback and final-state telemetry; skips directly on single-socket systems when `Package == 1`;
   - **Diagnostic Variables**: `Dd41Dig` (1 byte) and `Dd41Log` (hardware MSR before/after telemetry); `Dd41Dig = 0x11` indicates both sockets synced successfully (see [`src/README.md`](src/README.md)).
4. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**:
   - Removes **only `0x000306F2` rev `0x0000003D`** (Haswell-EP production microcode, `0x8400` bytes) from the `FV_BB` microcode container (`17088572`, `FV[2]` @ `0xE93888`); remaining `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), and **`0x000406F1` rev `0x0B000038` (Broadwell-EP E5 v4 production)** are shifted forward on 2 KB boundaries with the trailing `MPDT` table preserved in place;
   - Updates the 3 **`Type == 0x01`** microcode pointers in `FIT` (`0xD90000`: `0xFFE938A0` / `0xFFE9C0A0` / `0xFFEA3CA0`), filling slot 4 with `0x7F` empty; **untouched** `Type 0x02 / 0x07 / 0x08 / 0x0A` non-microcode entries; since factory `FIT[0].C_V == 0`, FIT header metadata is preserved per factory convention;
   - The second `17088572` container in `FV[1]` (`0xB20EC8`) is an all-`0xFF` empty placeholder (with `MPDT`), containing no `0x306F2` to remove, and is kept untouched.
5. **Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**:
   - **Important Note**: Disassembly comparison confirms stock `PciBus` (`3C1DE39F`, stock PE `68,832` bytes) **does not contain** PCIe ExtCap `0x15` Resizable BAR enumeration/programming logic (compared to same-lineage `X99-DD31` `PciBus`, it lacks one `0x1A8`-byte ReBAR function and a `0x45`-byte hook), and `Setup` **has no standalone `Re-Size BAR Support` field**;
   - Therefore, following the "Same-Lineage Porting" path, transplanted the native ReBAR `PciBus` (PE `69,376` bytes) from **same-vendor same-lineage** `Angxun-X99-DD31` with **instruction-level relocation** on `GetPolicy`: `Setup` struct size `0x7E → 0x7D`, `33` `[rsi+offset]` field reads shifted `-1` ("DD41 = DD31 minus the 1-byte `0x49`"), and `Re-Size BAR Support` read bound directly to **`Setup[0x0048] Above 4G Decoding`**;
   - Result: Having **no standalone ReBAR option** below "Above 4G Decoding" in BIOS is expected by design; `Above 4G Decoding = Enabled` (default) automatically enables Resizable BAR, survives CMOS clears without running `ReBarState.exe`, and can be verified in Windows with GPU-Z / HWiNFO.
6. **Hidden Overclocking & Memory Menu Unlocks (`Platform` IFR)**:
   - `OverClocking Feature` (Form `0x03F0`): `EQ(qid 0x13FF, 0x0000)` → `0x00FF` (never true) inside the preceding `SUPPRESS_IF`, allowing non-K Xeon CPUs to access full core/ring multiplier and voltage menus;
   - `Page Policy` (`0x007D`) and `Memory Training` (`0x007E`): shared `SUPPRESS_IF TRUE (0x46 02)` → `FALSE (0x47 02)`;
   - `XE Ratio Limit` (`0x0381`): `SUPPRESS_IF TRUE` → `FALSE`;
   - `Memory Timings & Voltage Override` (`0x0081`): already **directly reachable in stock `Memory Configuration` (`0x0004`, `SUPPRESS_IF` is NONE)**, so **no `EFI_IFR_REF` was inserted** and IFR offset pointers inside `$SPF` (`FE612B72`) remain at factory values with no shifting needed.
7. **4-Store Out-of-the-Box Default Synchronization** (`FV_NVRAM StdDefaults` + `9221315B` + `FE612B72 ($SPF)` + `Setup`/`Platform` IFR):
   - `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (**inverted logic `0x13FD = 1`**)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1` (`0x006C = 0`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `Above 4G Decoding = Enabled` (`Setup 0x0048 = 1`), `CSM Support = Disabled` (`Setup 0x0074 = 0`), `ACPI Sleep State (S3) = Suspend Disabled` (`Setup 0x002A = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281..0x0288 = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`), `Bi-directional PROCHOT# = Bidirectional (normal input response)` (`0x13C8 = 2`)
8. **Stock-Defaults Edition (`DD41ZH_DEF_8M.bin` / `DD41ZH_DEF.ROM`)**:
   - Preserves all modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/dual-socket undervolt, microcode cleanup, native ReBAR, hidden menu unlocks, and branding) while **restoring all 4 default stores to factory defaults** (CSM enabled, Above 4G/ReBAR disabled, etc.) for out-of-the-box compatibility with **legacy / non-GOP GPUs that fail to display when CSM is off**.
9. **`SnowMod-X99BIOS` Three-Layer Branding**:
   - **Setup UI**: Two hardcoded UTF-16LE constant strings in `AMITSE.efi` PE `.text` overwritten in-place to `SnowMod-X99BIOS | Aptio Setup Utility (C) %04x AMI` / `SnowMod-X99BIOS | Aptio V %x.%02x.%04x (C) %04x AMI` (preserving `%04x`, `%x.%02x.%04x` placeholders, zero-padded with `0x00`) with PE `CheckSum` recalculated; `AMITSE #23` boot prompt updated to `SnowMod-X99BIOS | 按 <DEL> 进入 BIOS，按 <F7> 进入启动菜单`; `Setup Main` `BIOS Version` displays `SnowMod-DD41-V1.0` from SMBIOS Type 0 at runtime;
   - **In-OS SMBIOS**: Injected `SnowModBrandDxe` (`5A90D301-99B1-4C53-A100-536E6F774D6F`, DEPEX on `EFI_SMBIOS_PROTOCOL`), updating Type 0 Str 1/2/3, Type 1 Str 2/3, **Type 2 Str 3 only** (preserving factory `INTEL / X99-DD41` manufacturer and product), and first Type 11 via `GetNext + UpdateString` at `ReadyToBoot`; `DAF4BF89` static table untouched byte-for-byte;
   - **Boot Splash Logo** (`7BB28B99`): Factory is `568×151`, `4bpp` BMP (`43,002` bytes); verified against `Angxun-X99-P8D3` to be **byte-for-byte identical** (MD5 `72dfdd793d0eed3ca1aeb5fd42dae2f6`), so the same-resolution/same-palette SnowMod Logo from `P8D3ZH.ROM` (MD5 `7f8ba5f632b3c1f0a262b213ae31eea5`) was reused in-place with zero pixel-format risk; FFS size `3,536 → 3,856` bytes after LZMA repack.
10. **Windows 10/11 Microsoft-Signed Microcode Safe Bypass (`微码开关工具.bat`)**:
    - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding Win10/11 signature check Automatic Repair loops.

### 2. Verified `IntelSetup` Offsets (`DataSize = 0x17EC`)

Parsed item-by-item from the `Platform` (`ABBCE13D`) IFR package and shared by `A134C001` / `Dd41MpAll`:

| Variable / IFR Prompt | `VarOffset` | Width | Description |
| :--- | ---: | ---: | :--- |
| `OverClocking Feature` (`超频功能总开关`) | `0x163F` | 1 | Must be `1 = Enabled` to execute any MSR writes |
| `Overclocking Lock` (`超频锁定`) | `0x13FD` | 1 | **Inverted logic**: `1 = Disable` (unlocked) |
| `Core Max OC Ratio` (`核心最大超频倍频`) | `0x1661` | 1 | `0` = auto-read fused max turbo |
| `Core Voltage Offset` (`核心电压偏移`) | `0x1665` | 2 | mV, accepts negative offsets `5–110` only |
| `Offset Prefix` (`核心偏移符号`) | `0x1667` | 1 | `0 = [+]`, `1 = [-]` |
| `CLR Max OC Ratio` (`环形总线最大倍频`) | `0x169C` | 1 | `0` = Auto |
| `CLR Voltage Offset` (`环形总线电压偏移`) | `0x16A0` | 2 | mV, accepts negative offsets `5–110` only |
| `Offset Prefix` (`CLR 偏移符号`) | `0x16A2` | 1 | `1 = [-]` |
| `Uncore Voltage Offset` (`非核心/系统代理偏移`) | `0x16A5` | 2 | mV, accepts negative offsets `5–110` only (Domain 3) |
| `Offset Prefix` (`SA 偏移符号`) | `0x16A7` | 1 | `1 = [-]` |
| `CLR Min Ratio` (`环形总线最小倍频`) | `0x17C8` | 1 | `0x0C` = Auto |
| `Long Pwr Limit Ovrd` (`长时功耗限制手动指定`) | `0x13D8` | 1 | `1 = Enable` |
| `Long Dur Pwr Limit` (`长时功耗限制 PL1`) | `0x13D6` | 2 | Watts, `0` = factory fused value |
| `Short Dur Pwr Limit En` (`短时功耗限制启用`) | `0x13DC` | 1 | `1 = Enable` |
| `Short Dur Pwr Limit` (`短时功耗限制 PL2`) | `0x13DD` | 2 | Watts |

Key `Setup` (`DataSize = 0x7D`) items: `ACPI Sleep State = 0x002A` (2 bytes), `Above 4G Decoding = 0x0048`, `CSM Support = 0x0074`.

Other key `Platform` items: `CPU C State = 0x0069`, `Package C State limit = 0x006C`, `CPU C3 report = 0x006D`, `CPU C6 report = 0x006E`, `PCH DMI ASPM = 0x01B5`, `PCIe RP1~8 L1 Substates = 0x0281..0x0288`, `MemTest = 0x11EF`, `Command Timing = 0x1245`, `Bi-directional PROCHOT# = 0x13C8`.

### 3. Dual-Socket Diagnostic Variables

Run in UEFI Shell after flashing:

```text
dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E
```

| `Dd41Dig` | Meaning |
|---|---|
| `0x01` | Both MP Services GUIDs (`…3D08` / `…3C08`) failed to locate |
| `0x02` | Single-socket platform / only 1 Package (skipped by design) |
| `0x03` | `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` failed |
| `0x04` | `IntelSetup` unreadable or `OverClocking Feature` disabled |
| `0x05` | No sync needed (non-unlocked-microcode CPU and all 3 voltage offsets are `0 mV`) |
| `0x10 + n` | **Normal**: writes completed on `n` remote Packages (should be `0x11` on dual-socket) |

`Dd41Log` records execution stage, whether skipped due to `OC_LOCK`, BSP and Socket 1 `0x1AD`/`0x610`/`0x194` before/after writes, `ReadyToBoot` final readings, and Socket 1 PCU CSR `0x0A0040EC`/`0x0A0040E8` plus mirror write results.

### 4. Known Risks & Engineering Notes

1. **Not Yet Hardware-Tested**: `A134C001` / `Dd41MpAll` `IntelSetup` offsets, `PpmInitialize` patch offsets, and `PciBus` `GetPolicy` relocations are all derived from byte-level inspection of this base image and pass all container/PE/FFS/FV checks, but no real-hardware `Dd41Dig` feedback has been received yet.
2. **`PciBus` Is a Same-Lineage Port**: Replaced with the native ReBAR build from `Angxun-X99-DD31` (same vendor, same code tree). If PCIe enumeration anomalies or POST code `9A` occur after flashing, it indicates porting incompatibility; you can restore stock [`原厂底包/X9D41005.bin`](原厂底包/X9D41005.bin) and keep only the remaining 8 MB mods (ReBAR would be unavailable in that case).
3. **`PpmInitialize` Patch Is Identical to `Angxun-X99-P8D3` / `Jingsha-X99-8D3`**: The two `jae → nop; jmp` patches stop `PpmInitialize` from reprogramming power limits, so when `A134C001`/`Dd41MpAll` does not run (e.g., `OverClocking Feature = Disabled`), power limits stay at factory power-on defaults, which is expected behavior.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-DD41-V1.0/
├─ DD41ZH_8M.bin                       # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ DD41ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ DD41ZH.ROM                          # 16MB full image (factory IFD/ME + modded BIOS region)
├─ DD41ZH_DEF.ROM                      # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS/FreeDOS: full 16MB flash scripts
├─ 微码开关工具.bat           # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
├─ src/                                # A134C001 / Dd41MpAll / SnowModBrandDxe source & .efi
└─ 原厂底包/
   └─ X9D41005.bin                     # Official factory Angxun X99-DD41 V1.0 (2024-06-02) base backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`DD41ZH_8M.bin`** | 8,388,608 | `10255b44c954a6aa130beef5b6a57c3b` | `3346c9f4d1daf4984735eb527abb2323d7ab1305f786d51c4e2109458ed6deaf` |
| **`DD41ZH_DEF_8M.bin`** | 8,388,608 | `122bacc69c3cd89730d8098bece3d1bb` | `ef38717f6e5eb8c86d3c38040e88ba294b208955d97e9fe62e35266905656e51` |
| **`DD41ZH.ROM`** | 16,777,216 | `b1f32ded70306e58c253e702273444be` | `8cc8e1032ec8850fa3ca55e7b9b8d61a843a3df6fa8e79f6e642e1daffe2983d` |
| **`DD41ZH_DEF.ROM`** | 16,777,216 | `c9ba82a31eef7d29ef409675501e8652` | `3f0c3db8ab829dbcbbb9e25a7218368ed85e5a3d13a7a598593da882abaeb3e7` |
| [`原厂底包/X9D41005.bin`](原厂底包/X9D41005.bin) | 16,777,216 | `cb34f9dc34092d180e87054992324e1a` | `2d85edcbde64d7b8e9b0371b725b41ca1b87895052b6fcc14a459ba289b281d9` |
| `src/A134C001.efi` | 18,944 | `4c16793f971338f6e5f4bed375aa9ba4` | `4a9ed80040310ff3623871a45e32bd67b686b9b14cbe7715bb4b1c8fc105afd0` |
| `src/Dd41MpAll.efi` | 9,728 | `b9946ee1cd2674b8b044d05bd5ecbc4a` | `1b67eec13416d8d6709f6cd941e8176bc4fb19d363ca92f4027a2745afa2868a` |
| `src/SnowModBrandDxe.efi` | 4,096 | `76453608289b68839dbc397c48743cac` | `4cf2f001dd64174008e37d0a0165743c379a2ceb9c415c38b329f0474c4ad724` |
| `fparts.txt` | 10,025 | `b316ac839117feb6f46c9573f73f1f24` | `27182b76b42a296d9f927c4c7361f55de43d9401911cc8b6c648a50b7033c99d` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

Key internal placement offsets (**8 MB image relative offsets**, i.e., `ROM offset - 0x800000`): `A134C001` FFS `0x3C5E10`, `Dd41MpAll` FFS `0x3C8A70`, `SnowModBrandDxe` FFS `0x3CA8D0` (each 8-byte aligned, exact `FFS.Size` with zero tail padding).

</details>
