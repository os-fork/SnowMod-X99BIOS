# JINGSHA X99-8D3 (PCB `X99 V1.0Y`, Single-Socket 8-DIMM DDR3) (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `JS8D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `JS8D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`v5.6`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JINGSHA X99-8D3 (烈焰战神, **Single-Socket 8-DIMM DDR3**, PCB bottom silkscreen **`X99 V1.0Y`**, older `$FID = KLX99017`, `2019-09-10`, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Untested on real hardware (all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph font, 4-store default sync, byte-for-byte stock IFD/ME parity, and `UEFIExtract` 0-warning audit have passed; awaiting real-hardware power-on feedback)  
> **Quick Entry**: [📦 Download Integrated Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip) · [📄 Official Stock BIOS Backup](原厂底包/X99-8D3.rom) ｜ [中文说明](README.md)

This custom BIOS is deeply built on the stock JINGSHA **X99-8D3 (Single-Socket 8-DIMM DDR3 / PCB `X99 V1.0Y`)** 16 MB firmware [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) (`$FID = KLX99017`, date `09/10/2019`, `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D783`, `NCT5532D`, SMBIOS `X99-D3`; byte-identical outside runtime NVRAM to the community dump `劲鲨X99-8D3烈焰战神YBIOS.rom`), delivering **Chinese–English reference & annotation menus, dynamic all-core turbo unlock (`v5.6`), 3-rail independent undervolting, S3 sleep resume restore, native Resizable BAR, and full memory timing unlocks** out of the box while fully preserving stock IFD/ME and hardware drivers.

> [!NOTE]
> **Correction Notice (2026-12-31)**: Early catalog records mislabeled this board as "dual-socket" and bundled the `Js8d3MpAll` companion driver. Verified against actual PCB photos (single LGA2011-3 socket + 4+4 DDR3 DIMM slots, silkscreen `X99 V1.0Y`), this board is a **single-socket 8-DIMM DDR3** ATX motherboard. This release corrects metadata to `sockets: 1`, removes the redundant `Js8d3MpAll` module in-place via a zero-move `PAD (0xF0)` and removes the obsolete `src/` directory, and upgrades the stack to **`v5.6`** (`A134C001 v5.6` + `A134S3Pei v5.6`).

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs and crisp, garble-free rendering.
- **E5 v3 All-Core Turbo Unlock + 3-Rail Undervolt + S3 Resume (`v5.6`)**: Through `A134C001` v5.6 (supporting unlocked `ocBins == 7` XE/16xx v3 CPUs and exporting `SmPerfSnap` / `SmOcSnap` / `SmPwrSnap` runtime snapshots) and 32-bit XIP `A134S3Pei` v5.6, max all-core turbo, ring ratios, voltage offsets, and power limits are restored at boot and S3 wake, and Core / Ring / SA negative voltage offsets can be tuned directly in BIOS.
- **Native Resizable BAR Out of the Box (No `ReBarState.exe`)**: Transplanted homologous native `PciBus` ReBAR driver linked via a single switch to `Above 4G Decoding` (`大于 4G 地址解码`), with pure UEFI and ReBAR enabled by default on the Sweet-Spot build.
- **Hidden OC, `PP0` Current Limit & Memory Timings Unlocked**: Exposes stock-hidden OC submenus, `PP0_CURT_CFG_CTRL_MSR` (`Form 0x03A3`), and the `0x0081` Memory Timings & Voltage Override entry.
- **Microcode Cleanup & Stability Defaults**: Precisely removes both `0x306F2` microcodes while retaining E5 v4 support and `MPDT`, and enables `C0/C1` Package limit and stability power defaults on the Sweet-Spot build.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Batch (NO Cross-Flashing!)**:
>    - This firmware is strictly for the **2019 older JINGSHA X99-8D3 (烈焰战神, single-socket 8-DIMM DDR3, PCB silkscreen `X99 V1.0Y`, `$FID = KLX99017`, `2019-09-10`)**.
>    - **DO NOT cross-flash with the 2023 `X99 V1.0` ([`Jingsha-X99-V1.0`](../Jingsha-X99-V1.0/README_EN.md), `$FID = KLX99018`, `2023-04-21`)** — confirmed in Discussion #70 to stall at POST `B7`!
>    - **DO NOT cross-flash with `X99-D8I-PLUS` ([`Jingsha-X99-D8I-PLUS`](../Jingsha-X99-D8I-PLUS/README_EN.md), single-socket, `$FID = X99-D007`) or other `X99-D8` variants**.
>    - This firmware is currently **⚠️ Untested on real hardware** — ensure stable power before flashing and ideally keep an SPI programmer ready or complete the automatic backup first.
> 2. **Choose Sweet-Spot or Stock-Defaults (`_DEF`) Based on Your GPU & OS Disk**: **Modern UEFI GOP GPUs + GPT drives should use Sweet-Spot (`JS8D3ZH_8M.bin`)**; **MBR drives / legacy GPUs / non-GOP cards must use Stock-Defaults (`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`)**, which restores CSM enabled, Above 4G/ReBAR disabled, and `0 mV` while preserving 100% of modded features.
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: Under Windows, strongly prefer running **`一键刷写BIOS.bat`**, which flashes only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended Method (8 MB BIOS-Only)**: Place the extracted `Jingsha-X99-8D3` folder in a **short ASCII-only path** (e.g., `D:\JS8D3\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**. The script performs hardware pre-checks, backs up the current BIOS region as **`本机备份/<run>-BIOS备份.bin`**, writes your selected image, and runs `fc /b` read-back verification (press **`Y`** when FPT prompts for confirmation).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or boot into BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Reboot.
2. Sweet-Spot defaults start with **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`**, **`PL1 Tau = 56 s`**, **`1.2x/1.4x TDP`**, and **`C0/C1`** (`_DEF` stays at `0 mV` stock defaults).
3. To tune undervolts or multipliers, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Explanation |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dynamic turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; manually cap for cooler sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `30` ~ `65` / `[-]` | Sweet-Spot defaults to `-30 mV` (`5 mV` steps, clamped at `1000 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `20` ~ `45` / `[-]` | Sweet-Spot defaults to `-20 mV`; avoids WHEA errors from aggressive cache undervolting |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped automatically if fused off on retail CPUs |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` | Prevents voltage-droop freezes during sudden light/heavy load transitions under undervolt |

> [!WARNING]
> **For locked E5-26xx v3 CPUs, `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative undervolt)!** (Unlocked E5-16xx v3 / XE CPUs support `[+]` and override voltage modes.)

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds keep all four default stores at factory stock (`OverClocking Feature = Disabled`, `0 mV`, `Tau = 1 s`, so `A134C001` skips all overrides by default; note that if you manually enable `OverClocking Feature` while leaving `PL1 Ovrd = Enabled / Auto`, the engine applies `1.2x / 1.4x TDP`). On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Safe Bypass
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build uses native `PciBus` Resizable BAR, so **no need to run `ReBarState.exe`** — check `Resizable BAR` status directly in GPU-Z once in Windows.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`JS8D3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`JS8D3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`JS8D3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |
| Stalls at POST code `B7` | Board is actually the 2023 `X99 V1.0` (`KLX99018`) flashed with `KLX99017` | Use an SPI programmer to restore your backup or flash [`Jingsha-X99-V1.0`](../Jingsha-X99-V1.0/README_EN.md) 16 MB image (do NOT run Windows flasher when stalled) |

- **Q: What if GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you are using the Sweet-Spot Default build (or have ensured **`大于 4G 地址解码 (Above 4G Decoding)` = `启用` (`Enabled`)** and **`CSM 兼容支持` (`CSM Support`) = `禁用` (`Disabled`)** in BIOS).
  - Note: This board links native ReBAR directly to **`大于 4G 地址解码` (`Setup[0x39]`) via a single switch**, so no separate `Re-Size BAR` toggle or `ReBarState.exe` is needed; also verify GPU/driver ReBAR support and GPT pure UEFI boot.
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
  - Use `R` in `一键刷写BIOS.bat` to restore a verified local BIOS backup.
  - **Roll back to stock factory image**: Copy [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) to the same directory and run `fptw64.exe -f X99-8D3.rom` (or flash with a programmer).
  - **Restore original Windows Intel microcode**: Run **`微码开关工具.bat`** again as Administrator and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME `9.1.40.1000`, `PCHSTRP0 = 0x0020D783`) of `JS8D3ZH.ROM` is byte-for-byte identical to [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) (`$FID = KLX99017`, BIOS date `09/10/2019`);
   - Fully preserves stock `DAF4BF89` SMBIOS Type 2 manufacturer/model (`X99-D3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-JS8D3-v5.6`) and Type 2 Version (`1.0 / SnowMod-JS8D3-v5.6`) at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting a **922-glyph** (103 narrow + 819 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **Single-Socket `v5.6` Dynamic Turbo Unlock + S3 Resume (`A134C001 v5.6` + `A134S3Pei v5.6`)**
   - Upgraded for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`, `SA = 0x1684/0x1686`) to `A134C001 v5.6` (`17,920 B`, `diag = Js8d3A134Dig`, with `SmPerfSnap` / `SmOcSnap` / `SmPwrSnap`, unlocked XE support, and `EndOfDxe` + `ReadyToBoot` dual-stage protection) and 32-bit XIP `A134S3Pei v5.6` (`@0x6C3230`, `base = 0xFFEC3288`);
   - Removed the redundant `Js8d3MpAll` (`425CA10D`, slot `0x2060 B`) in-place with an equal-length zero-move `PAD (0xF0)`, keeping the 3-site `PpmInitialize` (`sigB`) anti-overwrite patch intact.
4. **Homologous Native `PciBus` Resizable BAR Port (Linked via Single Switch to `大于 4G 地址解码 / Above 4G Decoding`)**
   - Stock `PciBus` lacked the ExtCap `0x15` ReBAR branch, so native `PciBus (3C1DE39F)` was transplanted from homologous `Koenao-X99D4M4` and relocated for `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`; Sweet-Spot enables `Above 4G Decoding` and disables `CSM` by default (no `ReBarDxe` or `ReBarState.exe`).
5. **Hidden OC, `PP0` Current Limit & `0x0081` Memory Timings Unlocked + `$SPF` Offset Sync**
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)`, and `PP0_CURT_CFG_CTRL_MSR (0x03A3)`, inserted a 15 B `REF` to expose **`Memory Timings & Voltage Override (0x0081)`**, and verified exact `+15` shifting of **2,110** pointers and the `Platform` FormSet length (`206924 → 206939`) in `$SPF (FE612B72)`.
6. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed 2 copies of `0x000306F2` microcode and compacted forward, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000021`** (2017-03-01), and `MPDT`, with `FIT` updated in sync.
7. **Full 4-Store Default Sync (`v5.6` Sweet-Spot Baseline)**
   - Sweet-Spot Default config: `OverClocking Feature = Enabled`, `OverClocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `CPU C State = Enabled`, `Package C State limit = C0/C1 (0)`, `CPU C3/C6 = Disabled`, `PL1 Ovrd = Enabled`, `PL1 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `MemTest = Disabled`.
   - Stock-Defaults variant (`JS8D3ZH_DEF_*`): Restores all 4 default storages back to factory stock defaults (`OverClocking Feature = Disabled` so `A134C001` skips all overrides, CSM enabled, Above 4G/ReBAR disabled, `0 mV`, `Tau = 1 s`, etc.; note stock `OFF_PL1_EN = 1`, so manually enabling `OverClocking Feature` with `PL1 Ovrd = Enabled / Auto` applies `1.2x / 1.4x TDP`) while keeping 100% of all modded features above.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

> **`原厂底包/` Folder Note**: [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) in this directory is the stock 16 MB base BIOS image used for this mod, provided for first-8 MB IFD/ME parity verification and factory rollback.

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ JS8D3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs/MBR)
├─ JS8D3ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ JS8D3ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs/MBR)
├─ 一键刷写BIOS.bat                      # SnowMod v6.5
├─ board.json                            # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat        # DOS: full 16MB flash scripts
├─ 微码开关工具.bat                      # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # Chinese & English documentation
└─ 原厂底包/
   └─ X99-8D3.rom                        # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`v5.6` sweet-spot, preferred for Windows `-bios`) | `37b131eb821fec4f310f8789e4b9df2b` | `41309e305fdd555132815bc5d21e3273fc00ad5e677264966e55ff5c48210f03` |
| **`JS8D3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (`v5.6` stock defaults, legacy GPU/MBR) | `cdf3b78bbe87deb5c3e0d26f3c603c40` | `30343ad9832de1817677d451b3d9283ac81722e79320f5a706bff7604286bf66` |
| **`JS8D3ZH.ROM`** | `16,777,216` | Modded 16MB full image (`v5.6` sweet-spot, first 8MB identical to stock) | `3a0508189f8febc1f83850876d032866` | `9dde24a3d8373c035cd796a3c0da9b23949886b1c3b6bf39807ae2f6574899f8` |
| **`JS8D3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (`v5.6` stock defaults, legacy GPU/MBR) | `0126799bdbe68abe8da014460fd1a20b` | `e282762e8dfea4f5734b602bc0a1c462ecb7ecd3573d3a567f0ddfdc522b8a25` |
| [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) | `16,777,216` | Stock 16MB base image | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |

</details>
