# JGINYUE X99M-PLUS D3 V4.1/V4.2 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99MD3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99MD3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99M-PLUS D3 V4.1 / V4.2 (`$FID = X9MP2009`, 2024-07-03 package / SMBIOS `04/25/2023` batch, Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash; note: if your stock `JGINYUE_X99M.bin` is the **`2022-06-15` batch / MD5 `1F7E630B4FFB5C9D8C18561857261495`**, it is **100% byte-identical** to [`Jingyue-X99M-PLUS-D4-V4.1/`](../Jingyue-X99M-PLUS-D4-V4.1/README_EN.md) — use that folder instead)
>
> **Verification Status**: `✅ Community-tested` (community V4.2 hardware feedback confirmed one-click native ReBAR works normally; all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, `$SPF` offset relocation, 4-store defaults sync, native `PciBus` relocation, and byte-for-byte stock IFD/ME checks also passed)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-PLUS-D3-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **2024-07-03 `X99M PLUS D3(V4.1)` package non-turbo-unlocked stock base image** [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Supports directly tuning Core & Cache negative voltage offsets, ratios, and memory timings in the Chinese menu, and transplants native Resizable BAR (single-toggle linked to `大于 4G 地址解码` / `Above 4G Decoding`, no OS tool needed).

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent IA / CLR Undervolt**: Replaces the official fixed, non-tunable `Ser8989_DXETurboHack` with the `A134C001` dynamic engine, allowing independent `20–110 mV` negative voltage offsets (starting safely at `0 mV`) for **IA (CPU Core)** and **CLR (Ring/Cache)** right in the menu while automatically relaxing power limits; automatically skips ratio unlocking while retaining undervolting support when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font (0 missing glyphs, 0 blank glyphs).
- **Transplanted Native Resizable BAR, Out-of-the-Box Single Toggle (No `ReBarState.exe`)**: Transplants the sibling `X9MP2014` native `PciBus` ReBAR engine linked to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default with `CSM` disabled)—takes effect directly after clearing CMOS, **having no standalone ReBAR option in BIOS is by design**.
- **Hidden OC & Memory Timings Menus Unlocked + Stability Tuning**: Unlocks hidden `超频功能总开关` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`), and exposes **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`)** directly inside Memory Configuration; enables Package `C2` state and disables `C3/C6` and redundant PCIe power saving by default to reduce light-load idle freezes under deep undervolting.
- **Stock Low-Level Base Preserved + Win10/11 Microcode Bypass Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official base image, preserving the stock backup NVRAM partition, SmartFan control, and onboard LAN/Wi-Fi/audio drivers; includes `微码开关工具.bat` to safely bypass OS microcode updates.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Hardware Revision (V4.1/V4.2 vs V3.1/V4.0)**: This kit ONLY supports **JGINYUE X99M-PLUS D3 V4.1 / V4.2 (`$FID = X9MP2009`, `2024-07-03` package)**; if your board is the earlier **V3.1 / V4.0 (`$FID = X9MP2004`, `2022-02-23`)**, please go to [`Jingyue-X99M-PLUS-D3-V4.0/`](../Jingyue-X99M-PLUS-D3-V4.0/README.md). Even though this build has community V4.2 verification feedback, always back up your stock BIOS or keep an SPI programmer ready before flashing.
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`一键刷写BIOS.bat`](一键刷写BIOS.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with hardware pre-checks, auto-backup, and read-back verification; extract to a **short ASCII-only path** (e.g. `D:\X99MD3\`) and run as Administrator, and never cut power during flashing.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\X99MD3\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script runs hardware pre-checks, backs up `本机备份/<run>-BIOS备份.bin`, flashes `X99MD3ZH_8M.bin`, and performs read-back verification—press `Y` when FPT prompts.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS Method**: Copy to a FreeDOS bootable USB drive, boot into DOS, run [`X_DOS.bat`](X_DOS.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, reboot and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, OverClocking Feature, native Resizable BAR (enabled with `大于 4G 地址解码`), pure UEFI, Package C2 limit, and ASPM optimizations are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps, range `20–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `20–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective—always verify the prefix is `[-]` when tuning Core or CLR voltage offsets.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Bypass & Verify ReBAR
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build transplants native `PciBus` Resizable BAR bound to **`大于 4G 地址解码` (`Above 4G Decoding`, enabled by default)**—**no need to run `ReBarState.exe`**. Open **GPU-Z** in Windows and confirm `Resizable BAR` shows **`Enabled`**.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`X99MD3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`X99MD3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`X99MD3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Why is there no separate `ReBAR / Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**
  - **ReBAR is NOT missing—it is single-toggle linked to `大于 4G 地址解码` (`Above 4G Decoding`)**: The stock JGINYUE X99M-PLUS D3 base image (`JGINYUE_X99M.bin`, `X9MP2009`) has no standalone `Re-Size BAR Support` control in its menu or `$SPF` table, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), **`大于 4G 地址解码` is immediately followed by `SR-IOV 虚拟化支持` (`SR-IOV Support`)—this is normal**.
  - This firmware sets `大于 4G 地址解码` to **`启用` (`Enabled`)** by default (with **`CSM 兼容支持` (`CSM Support`)** set to **`禁用` (`Disabled`)**), enabling native ReBAR automatically after clearing CMOS; if a particular older GPU/device requires disabling ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`) in BIOS.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm `大于 4G 地址解码` (`Above 4G Decoding`) is `启用` (`Enabled`) and `CSM 兼容支持` (`CSM Support`) is `禁用` (`Disabled`) in BIOS, Windows boots in pure UEFI mode on a GPT partition, and your GPU supports ReBAR with the latest driver installed.

- **Q: Black screen / legacy GPU shows no display after flashing?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and swap in a modern GPU to enable `CSM 兼容支持` (`CSM Support`), or re-run the flash script and choose **`[2]` Stock Default (`X99MD3ZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official stock base image**: Copy [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win10/11 stock microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) again and press `R` for lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - Source: <https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/69>, folder `x99 plus d3 v4.2` inside the package, non-turbo-unlocked stock base `JGINYUE_X99M.bin`, `$FID = X9MP2009`, SMBIOS `JGINYUE / X99M-PLUS D3 / V4.2 / MB-2023042532023`.
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `X99MD3ZH.ROM` is byte-for-byte identical to the official `JGINYUE_X99M.bin`, preserving the stock backup NVRAM partition `FV[1]` (`0x840000–0x87FFFF`);
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99M-PLUS D3 / V4.2 / MB-2023042532023`), boot Logo, NCT5532D SmartFan control, NVMe protocol stack, TPM 1.2/2.0, and stock onboard LAN / Wi-Fi / audio drivers, bundled with official `fptw64.exe` and `fparts.txt` from JGINYUE's 2024-07-03 package.
2. **Chinese–English Reference & Annotation Menu + Same-Origin SimSun 16px Bitmap Font**
   - Fully localized all three interactive modules: `AMITSE` (`B1DA0ADF`, 167 strings), `Setup` (`899407D7`, 991 strings), and `Platform` (`abbce13d`, 5,722 strings), keeping the `x-UEFI-AMI` language pack byte-for-byte intact, pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G/ReBAR, CSM, and ASPM options;
   - Embedded the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `821` wide, `924` glyphs total covering `916` deduplicated code points) while keeping stock `AMITSE` executable code untouched, verified with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` Dynamic Menu-Linked Turbo Unlock + Independent IA / CLR Undervolt Engine (Replacing Official Fixed Static `Ser8989_DXETurboHack`)**
   - Injected the `A134C001-0001-4C34-9A00-000000000001` dynamic DXE driver matched to this board's `Platform` `IntelSetup` struct (total length **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644 / Prefix = 0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F / Prefix = 0x1681`, `CLR Min Ratio = 0x17A7`);
   - **Master Switch & Independent Voltage Tuning**: `超频功能总开关` (`0x161E`) is enabled by default (set to Disabled to skip in one click); writes independent negative voltage offsets for IA Core and CLR Ring via `MSR 0x150` Plane 0 / Plane 2 (`20–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + Power Limit Relaxation**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips ratio unlock when an E5 v4 is installed), relaxes default power limits to `PL1 = 220 W / PL2 = 250 W` when unlocked, and finally sets `MSR 0x194[20]` (`OC_LOCK`).
4. **All Hidden OC & Memory Timings Menus Unlocked (`Platform` IFR)**
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 CPUs for **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**, **`页面策略` (`Page Policy`, `0x007D`)**, **`内存训练` (`Memory Training`, `0x007E`)**, and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**;
   - Directly inserted the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** entry inside `内存配置` (`0x0004`) to allow manual tuning of Command Rate (`1N/2N/3N`), primary timings (`tCL/tRCD/tRP/tRAS`), secondary timings, and DRAM voltage, while shifting all `2,110` displaced `Platform` IFR offsets inside `$SPF` (`fe612b72`) by `+15` bytes.
   - **`SnowMod-X99MD3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7AB98` (`207019 → 207034`, `+15`), synced active NVRAM tails, and aligned `FV_MAIN` `17088572` to 16 bytes.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   - Removed Haswell-EP **`0x000306F2 rev 0x3D`** (`0x8400` B) from `FV[3]` microcode region `17088572` (`0xE8DCC8`), shifted `0x000406F0` and **`0x000406F1 rev 0x0B000038` (Broadwell-EP E5 v4 production microcode)** upward and updated `FIT[2..4]` (`0xD90000`), **fully preserving the trailing `MPDT` structure (`0xEADCE0`)** and `0x000306F1` microcode.
6. **Transplanted Official Native `PciBus` Resizable BAR Engine (Single-Toggle Linked to `大于 4G 地址解码` / `Above 4G Decoding`, No `ReBarDxe` or `ReBarState.exe`)**
   - Diff verification showed stock `X9MP2009`'s `PciBus` (`3C1DE39F`) did not yet integrate ReBAR; this firmware transplants the sibling JGINYUE `X9MP2014` (`Jingyue-X99M-PLUS-D4-V5.X`) native ReBAR `PciBus` driver and completes instruction-level relocation for this board's `Setup` struct (`0x7E → 0x7D`, all `32` `Setup[>= 0x49]` offsets shifted by `-1`);
   - Because stock `X9MP2009` reserves no standalone `Re-Size BAR Support` option slot in its menu structure, this firmware binds `Re-Size BAR Support` directly to **`大于 4G 地址解码` (`Setup[0x47]`)**—**no separate ReBAR option will appear below "大于 4G 地址解码" in BIOS (followed immediately by `SR-IOV 虚拟化支持`), do not mistake this for missing integration**;
   - `Above 4G Decoding` is now enabled and `CSM` is disabled by default—**native Resizable BAR works out of the box after clearing CMOS (GPU-Z shows `Resizable BAR: Enabled`), with no need to run `ReBarState.exe`** (to disable ReBAR, set `大于 4G 地址解码` to `禁用` / `Disabled`).
7. **Full 4-Store Defaults Sync (`FV_NVRAM StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`0x0047 = 1`, linked to native ReBAR), `CSM Support = Disabled` (`0x0073 = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1` (`0x006C = 0`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `ACPI Sleep State = Disabled` (`0x002A = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D3-V4.1/
├─ X99MD3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ X99MD3ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ X99MD3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ X99MD3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ 微码开关工具.bat             # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # Chinese documentation
└─ 原厂底包/
   └─ JGINYUE_X99M.bin                   # Official JGINYUE 2024-07-03 package non-turbo-unlocked 16MB stock base backup
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99MD3ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `2bec0c8b88b71b9717d74690c92d3fa1` | `c2cf39371bfb7671e49acc677ccf7ed9a39920e2d3cf699ec1a0a09e4096df36` |
| **`X99MD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `ad504079bd6a8ef1fcdb34495160d972` | `bea894a4a13ff6dcf7cc2158f37d52e9b55bb2dd6e7bf7eff7880c16c15c0273` |
| **`X99MD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `9ad958ee7e73184f23f965ddd012748b` | `46f799975f416472069ae2792f39f1c8849897973c724493e1a94bd4c5514a97` |
| **`X99MD3ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `408b1d97ecc29465e0de596ad9d29f1f` | `4bca403bfdaa1a110bb796afe4c2bc8d8437eafb0a7e8b9a6c9e5192e6d70392` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | `16,777,216` | Official stock 16MB base image (`X9MP2009`, 2024-07-03 package) | `a3be99fb46aaf7d32822b8fc7b7e89c8` | `f2608a749e1efbf34f296f34278513f3a8044e56f12b453eaa4bef34915d66d4` |

</details>
