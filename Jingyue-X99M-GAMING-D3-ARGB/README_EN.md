# JGINYUE X99M GAMING D3/ARGB (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MGD3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MGD3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99M GAMING D3/ARGB (`$FID = X9MPS007`, 2026-03-18, Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Verification Status**: `✅ Community-tested` (confirmed flashed successfully on real hardware by Bilibili user [肆肆幺零](https://space.bilibili.com/393610056) with `E5-2696 v3` at `IA -70 / CLR -50`, stable at `3.5 GHz` all-core under AIDA64 stress test; `FM25W128` 16MB SPI flash definition has also been added to `fparts.txt`; all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, and byte-for-byte stock IFD/ME verification passed)
>
> [Discussion #52](https://github.com/snow930/SnowMod-X99BIOS/discussions/52) — YohaTam reported a successful boot and 3.3 GHz all-core on an E5-2698B v3, 4×8 GB DDR3-1866 and an RX 5700 XT.
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-GAMING-D3-ARGB-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **`X9MPS007` non-turbo-unlocked stock base image** [`原厂底包/X9MPS007.bin`](原厂底包/X9MPS007.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Unlike the official fixed-parameter turbo-unlock build, this build lets you tune 3-rail Core, Cache, and SA negative voltage offsets, ratios, and memory timings directly in the Chinese menu, with native Resizable BAR enabled by default.

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Injects the `A134C001` v5.6 dynamic engine to replace the official fixed, non-tunable `Ser8989_DXETurboHack` (keeping stock `PpmInitialize` untouched), allowing independent negative voltage offsets (`5–110 mV`, starting safely at `0 mV`) for **IA (CPU Core)**, **CLR (Ring/Cache)**, and **SA (Uncore/System Agent)** right inside the menu while synchronizing IFR PL1/PL2 and PCU CSR power limits; automatically skips ratio unlocking while preserving undervolt control when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font (0 missing glyphs, 0 blank glyphs).
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively includes a Resizable BAR engine. This build enables `Above 4G Decoding` and `Re-Size BAR Support` and disables `CSM` by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
- **Hidden OC Menus Unlocked + Stability Defaults Tuned**: Unlocks hidden `超频功能总开关` (`OverClocking Feature`) and `至尊版 (XE) 倍频限制` (`XE Ratio Limit`) menus (while keeping the stock already-exposed memory timings menu); enables Package `C2` state and disables `C3/C6` and redundant PCIe power saving by default to reduce light-load voltage-droop freezes under heavy undervolting.
- **Stock Low-Level Base Preserved + Win10/11 Microcode Bypass**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official base image, preserving stock NVRAM, SmartFan control, and onboard LAN / ARGB / audio drivers; includes `微码开关工具.bat` for one-click OS microcode hot-update bypass.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify board model & community verification**: This release is **`✅ Community-tested`** (confirmed flashed on real hardware by Bilibili user [肆肆幺零](https://space.bilibili.com/393610056)). Still double-check that your board is **JGINYUE X99M GAMING D3/ARGB** (Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash) before flashing; never cross-flash across models, and keep a stock backup or SPI programmer ready.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus turbo efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `MGD3ZH_DEF_8M.bin` / `MGD3ZH_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`一键刷写BIOS.bat`](一键刷写BIOS.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with hardware pre-checks, auto-backup, and read-back verification; extract to a **short ASCII-only path** (e.g. `D:\MGD3\`), run as Administrator, and never cut power during flashing.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\MGD3\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script runs hardware pre-checks, backs up `本机备份/<run>-BIOS备份.bin`, flashes `MGD3ZH_8M.bin`, and performs read-back verification—press `Y` when FPT prompts.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS Method**: Copy to a FreeDOS bootable USB drive, boot into DOS, run [`X_DOS.bat`](X_DOS.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, reboot and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, OverClocking Feature, native Resizable BAR (`Above 4G` + `Re-Size BAR Support`), pure UEFI, Package C2 limit, and ASPM optimizations are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective—always verify the prefix is `[-]`.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Bypass & Verify ReBAR
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. Confirm `Resizable BAR` shows `Enabled` in GPU-Z under Windows.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`MGD3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`MGD3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`MGD3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Windows `fptw64` fails on the first run, or reports `Error 103` (unrecognized SPI flash chip)?**
  - **Driver / security block on first run**: Open **Windows Security → Device security → Core isolation**, turn off the Core isolation toggles (such as Memory integrity), **reboot Windows**, and run the flash script as Administrator again.
  - **`Error 103` (unknown flash part)**: This kit now includes **`FM25W128`** (`FM25W128,    0xA12818, 0x8000000,  0x1000, 0x20, 64, 0`) and other common 16MB SPI chip entries at the end of `fparts.txt`. If your board revision uses another unlisted chip, inspect the chip model/JEDEC ID via `AFUWINGUI` and append its entry to `fparts.txt` before re-running.

- **Q: Black screen / unable to enter OS after flashing, or older GPU shows no display?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and use a modern GPU to enable `CSM Support` in BIOS, or re-run the flash script and choose **`[2]` Stock Default (`MGD3ZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `Above 4G Decoding` and `Re-Size BAR Support` are `启用` (`Enabled`), and `CSM Support` is `禁用` (`Disabled`).
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with the latest driver installed.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official stock base image**: Copy [`原厂底包/X9MPS007.bin`](原厂底包/X9MPS007.bin) to the directory and run `fptw64.exe -f X9MPS007.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win10/11 stock microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) again and press `R` for lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - Source: <https://www.jginyue.com.cn/public/upload/0f/aa2669f2a5699785579ea50132c4b5.rar>, non-turbo-unlocked stock base `原版BIOS\EFI\BOOT\X9MPS007.bin` inside the kit, `$FID = X9MPS007`, SMBIOS `JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026` / `5.11` / `03/18/2026`.
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `MGD3ZH.ROM` is byte-for-byte identical to the official `X9MPS007.bin`, strictly preserving the stock NVRAM partition `FV[0]` (`0x800000–0x83FFFF`);
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026`), boot Logo, NCT5532D SmartFan control, NVMe protocol stack, TPM 2.0, and stock onboard LAN / ARGB / audio drivers.
2. **Chinese–English Reference & Annotation Menu + Same-Origin SimSun 16px Bitmap Font**
   - Fully localized all three interactive modules: `AMITSE` (`B1DA0ADF`, 165 strings), `Setup` (`899407D7`, 679 left-pane + 155 help strings), and `Platform` (`abbce13d`, 4,310 left-pane + 868 help strings), keeping the `x-UEFI-AMI` language pack byte-for-byte intact, pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G, ReBAR, CSM, S3, and ASPM options;
   - Embedded the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `811` wide, `914` glyphs total) while keeping stock `AMITSE` executable code untouched, verified with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` v5.6 Dynamic Menu-Linked Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt Engine (Replacing Official Fixed `Ser8989_DXETurboHack`)**
   - The "turbo BIOS" bundled inside the official archive uses the fixed, non-tunable `Ser8989_DXETurboHack`, which cannot adjust ratios or independent offsets from the BIOS menu. Built on the non-turbo stock `X9MPS007.bin`, this firmware injects the `A134C001-0001-4C34-9A00-000000000001` v5 dynamic DXE driver matched to this board's `Platform` `IntelSetup` struct (total length **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset = 0x1665 / Prefix = 0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset = 0x16A0 / Prefix = 0x16A2`, `SA Voltage Offset = 0x16A5 / Prefix = 0x16A7`, `CLR Min Ratio = 0x17C8`), keeping stock `PpmInitialize` untouched;
   - **Master Switch & 3-Rail Independent Undervolt**: `超频功能总开关` (`0x163F`) is enabled by default (set to Disabled to skip in one click); writes independent negative voltage offsets for IA Core, CLR Ring, and SA via `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probed via `0x80000310` before writing `0x80000311`, `5–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + IFR PL1/PL2 & PCU CSR Power-Limit Sync**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips ratio unlock when an E5 v4 is installed), reads IFR PL1/PL2 (falling back to `205 W / 230 W` when `0`/disabled) and syncs both `MSR 0x610` and PCU CSR `0x0A0040E8/EC`, finally setting `MSR 0x194[20]` (`OC_LOCK`).
4. **Hidden OC Menus Unlocked (Stock Memory Timings Already Exposed)**
   - The stock `Platform` IFR already natively exposes `页面策略` (`Page Policy`, `0x007D`), `内存训练` (`Memory Training`, `0x007E`), and `内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`), so the stock layout is left intact (zero `$SPF` offset shift needed);
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 non-K CPUs for **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)** (`EQ(Q=0x13FD, 0x00) → 0xFF`) and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** (`TRUE → FALSE`).
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   - Matches the clean microcode layout of the official turbo package: removed Haswell-EP **`0x000306F2 rev 0x3D`** (`0x8400` B) from `FV[2]` microcode region `17088572` (`0xE93978`), shifted `0x000406F0` and **`0x000406F1 rev 0x0B000038` (Broadwell-EP E5 v4 production microcode)** upward and updated `FIT[1..3]` (`0xD90000`), **fully preserving the trailing `MPDT` structure (`0xEB3994`)** and `0x000306F1` microcode.
6. **Official Native `PciBus` Resizable BAR Enabled Out of the Box (No `ReBarDxe` or `ReBarState.exe`)**
   - Verified that stock `PciBus` (`3C1DE39F`) natively includes the PCIe ExtCap `0x15` Resizable BAR engine (byte-for-byte identical to `Angxun-X99-XD3`), directly bound to `Setup[0x0048]` (`Above 4G Decoding`) and `Setup[0x0049]` (`Re-Size BAR Support`);
   - `Above 4G Decoding` and `Re-Size BAR Support` are now enabled and `CSM` is disabled by default—**native Resizable BAR works out of the box after clearing CMOS with no need to run `ReBarState.exe`**.
7. **Full 4-Store Defaults Sync (`FV_NVRAM StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`0x0048 = 1`), `Re-Size BAR Support = Enabled` (`0x0049 = 1`), `CSM Support = Disabled` (`0x0075 = 0`)
   - `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (`0x13FD = 1`, stock inverted definition)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1` (`0x006C = 0`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `ACPI Sleep State = Disabled` (`0x002A = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

> **`原厂底包/` Folder Note**: [`X9MPS007.bin`](原厂底包/X9MPS007.bin) inside `原厂底包/` is the official stock BIOS file for **JGINYUE X99M GAMING D3/ARGB** used as the base for this mod (full 16 MB stock image, also used for lower-8 MB comparison and stock rollback).

```text
Jingyue-X99M-GAMING-D3-ARGB/
├─ MGD3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MGD3ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MGD3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MGD3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat           # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ 原厂底包/
   └─ X9MPS007.bin                     # Stock base BIOS for this board (X99M GAMING D3/ARGB, 2026-03-18, 16MB)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MGD3ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `ea182ba16f79ef52e4620bbafd339682` | `086dcf83635d62ec2ae5521fb718be5ac0516e7a1143b019da0a9165d3c7166c` |
| **`MGD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `eba96369e70d9013143c4e0d28b5f49f` | `523a9c3edb458e99f1b5555880ca78cbf633f4bee5fa2e9e7e4ee70cf0c27120` |
| **`MGD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `04bed15ae6c0b2f7edacc8ccf4eb4abb` | `92f3c3e28beba191cd337cb3996bb53c5a6d7d31447e05acdc403506b9f412d9` |
| **`MGD3ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `fada73bd6c302eec8a716b86ebd5b6ca` | `829f2b3cc52c7b47f09428b43bc8599f8597d6a9ae2ed8254e3f3ede143d59f2` |
| [`原厂底包/X9MPS007.bin`](原厂底包/X9MPS007.bin) | `16,777,216` | Official stock 16MB base image (`X9MPS007`, 2026-03-18) | `b62f01a279a195a18cd700e56e66a5ba` | `9d52305975bcf093741eb7f0c39bfa95cabd12c3d3ab3f82f8ae7ab9b68713fd` |

</details>
