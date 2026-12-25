# JINGSHA X99-8D3 Dual-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `JS8D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `JS8D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JINGSHA X99-8D3 Dual-Socket (Dual-Socket LGA2011-3, `$FID = KLX99017`, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Untested on real hardware (all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph font, 4-store default sync, byte-for-byte stock IFD/ME parity, and `capstone` disassembly audit have passed; awaiting real-hardware power-on feedback)  
> **Quick Entry**: [📦 Download Integrated Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip) · [📄 Official Stock BIOS Backup](bak/X99-8D3.rom) ｜ [中文说明](README.md)

This custom BIOS is deeply built on the stock JINGSHA **X99-8D3 Dual-Socket** 16 MB firmware [`bak/X99-8D3.rom`](bak/X99-8D3.rom) (`$FID = KLX99017`, date `09/10/2019`), bringing **Chinese–English reference & annotation menus, dual-socket synchronized all-core turbo unlock, 3-rail independent undervolting, native Resizable BAR, and full memory timing unlocks** out of the box for dual-socket E5 platforms, while fully preserving stock IFD/ME and hardware drivers.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs and crisp, garble-free rendering.
- **Dual-Socket E5 v3 All-Core Turbo Unlock + Synchronized Dual-CPU Undervolting**: Through the `A134C001` v5.5 main driver and `Js8d3MpAll` dual-socket companion driver, max all-core turbo is automatically unlocked for both CPUs at boot, and Core / Ring / SA negative voltage offsets can be tuned in sync for Socket 0 and Socket 1 directly in BIOS (no repeated re-flashing needed).
- **Native Resizable BAR Out of the Box (No `ReBarState.exe`)**: Transplanted homologous native `PciBus` ReBAR driver linked via a single switch to `Above 4G Decoding` (`大于 4G 地址解码`), with pure UEFI and ReBAR enabled by default on the Sweet-Spot build to unlock modern discrete GPU performance.
- **Hidden OC & Memory Timings Fully Unlocked**: Exposes stock-hidden OC submenus and the `0x0081` Memory Timings & Voltage Override entry for fine-tuning multi-channel dual-socket memory timings.
- **Microcode Cleanup & Stability Defaults**: Precisely removes `0x306F2` microcode while retaining E5 v4 support and `MPDT`, and enables C2 Package limit and stability power defaults out of the box to reduce droop risks during light/heavy load transitions under heavy undervolts.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **JINGSHA X99-8D3 Dual-Socket (Dual-Socket LGA2011-3, 16 MB SPI Flash)**. This firmware is currently **⚠️ Untested on real hardware** — ensure stable power before flashing and ideally keep an SPI programmer ready or complete the automatic backup first.
> 2. **Choose `[1]` Sweet-Spot Default or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script prompts interactively — **for modern UEFI GOP-capable GPUs, choose `[1]` Sweet-Spot Default** (CSM off, Above 4G/ReBAR and stability presets enabled by default); **for older GPUs / non-GOP display cards, choose `[2]` Stock-Defaults (`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent black screens while preserving 100% of modded features (Chinese–English reference & annotation UI, dual-socket turbo unlock, microcode cleanup, native ReBAR, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: Under Windows, strongly prefer running **`一键刷写BIOS.bat`**, which flashes only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions completely untouched for maximum safety.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended Method (8 MB BIOS-Only)**: Place the extracted `Jingsha-X99-8D3` folder in a **short ASCII-only path** (e.g., `D:\JS8D3\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**. The script automatically performs hardware pre-checks, backs up the current BIOS region as **`backups/<run>-bios.bin`**, writes the image per your choice (`[1]` or `[2]`), and runs `fc /b` read-back verification (press **`Y`** when FPT prompts for confirmation).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or boot into BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Reboot.
2. The OC master switch, dual-socket synchronized turbo unlock, native ReBAR, pure UEFI, and C2 Package limit are now active by default, starting safely at **`0 mV` negative offset**.
3. To undervolt, lower temps, or manually cap multipliers, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below (automatically applied to both CPUs in sync):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Explanation |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dual-socket dynamic turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; manually cap for cooler sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | Avoids WHEA errors from overly aggressive cache undervolting (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped automatically if fused off on retail CPUs |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Setting `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.5 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.5` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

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

- **Q: What if I get a black screen on boot, cannot enter OS, or get no display on an older GPU?**
  - The Sweet-Spot Default build disables `CSM` and enables `Above 4G Decoding` by default; some older GPUs or cards without UEFI GOP firmware cannot display in pure UEFI mode.
  - Try clearing CMOS, or temporarily swap in a UEFI-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`); alternatively, re-flash and select **`[2]` Stock-Defaults (`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`)**.
- **Q: What if GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you are using the Sweet-Spot Default build (or have ensured **`大于 4G 地址解码 (Above 4G Decoding)` = `启用` (`Enabled`)** and **`CSM 兼容支持` (`CSM Support`) = `禁用` (`Disabled`)** in BIOS).
  - Note: This board links native ReBAR directly to **`大于 4G 地址解码` (`Setup[0x39]`) via a single switch**, so there is no need to look for a separate `Re-Size BAR` toggle or run `ReBarState.exe`; also verify that your GPU hardware/driver supports Resizable BAR and that your OS drive uses GPT pure UEFI boot.
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Roll back to stock factory image**: Copy [`bak/X99-8D3.rom`](bak/X99-8D3.rom) to the same directory and run `fptw64.exe -f X99-8D3.rom` (or flash with a programmer).
  - **Restore original Windows Intel microcode**: Run **`微码开关工具.bat`** again as Administrator and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `JS8D3ZH.ROM` is byte-for-byte identical to [`bak/X99-8D3.rom`](bak/X99-8D3.rom) (`$FID = KLX99017`, BIOS date `09/10/2019`);
   - Fully preserves stock `DAF4BF89` SMBIOS Type 2 manufacturer/model (`X99-D3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-JS8D3-V2`) and Type 2 Version (`1.0 / SnowMod-JS8D3-V2`) at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting a **909-glyph** (103 narrow + 806 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **Dual-Socket Dynamic Turbo Unlock + Socket 1 Companion Driver + Dual-Socket PCU CSR Sync (`A134C001` v5.5 + [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi))**
   - Injected Socket 0 main driver `A134C001` and dual-socket Socket 1 sync driver **`Js8d3MpAll`** (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`, bound to AMI `MP_SERVICES …3D08`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - AP callback syncs Socket 1's `MSR 0x610`, `0x1AD..0x1AF`, `0x620`, `0x194`, and `MSR 0x150` 3-rail `[-]` undervolts (`5–110 mV`, SA probes `0x80000310` first); BSP writes PCU CSR **`0x0A0040E8 / 0x0A0040EC`** in sync for `SocId = 0` and `SocId = 1` (without setting `bit 31` Lock), while 3-site `PpmInitialize` patches remove `ExitPmAuth` overwrites and lockouts.
4. **Homologous Native `PciBus` Resizable BAR Port (Linked via Single Switch to `大于 4G 地址解码 / Above 4G Decoding`)**
   - Stock `PciBus` lacked the ExtCap `0x15` ReBAR branch, so native `PciBus (3C1DE39F)` was transplanted from homologous `Koenao-X99D4M4` and relocated for `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`; `Above 4G Decoding` defaults to `Enabled` and `CSM` to `Disabled` in BIOS, enabling native ReBAR out of the box (no `ReBarDxe` or `ReBarState.exe`).
5. **All Hidden OC & `0x0081` Memory Timings Unlocked + `$SPF` Offset Sync**
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`, inserted a 15 B `REF` to expose **`Memory Timings & Voltage Override (0x0081)`**, and verified exact `+15` shifting of **2,110** pointers in `$SPF (FE612B72)`.
   - **`SnowMod-JS8D3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x78318` (`206924 → 206939`, `+15`), fixed `A134C001` little-endian `DEPEX`, synced active NVRAM tails, and aligned `FV_MAIN` `17088572` to 16 bytes.
6. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed 2 copies of `0x000306F2` microcode and compacted forward, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000021`** (2017-03-01), and `MPDT`, with `FIT` updated in sync.
7. **Full 4-Store Default Sync**
   - Sweet-Spot Default config: `OverClocking Feature = Enabled`, `OverClocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
   - Stock-Defaults variant (`JS8D3ZH_DEF_*`): Restores all 4 default storages back to factory stock defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while keeping 100% of all modded features above.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

> **`bak/` Folder Note**: [`bak/X99-8D3.rom`](bak/X99-8D3.rom) in this directory is the stock 16 MB base BIOS image used for this mod, provided for first-8 MB IFD/ME parity verification and factory rollback.

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ JS8D3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ JS8D3ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ JS8D3ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ 微码开关工具.bat             # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                  # Dual-socket companion driver source & binaries (A134C001 / Js8d3MpAll)
├─ README.md                             # Chinese documentation
└─ bak/
   └─ X99-8D3.rom                        # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `48dbe42a4b8fbfc6426b44b370439402` | `02549375826fb97c28b7c713755ab9236191effed2a369f67d5d9da7af4b4b0c` |
| **`JS8D3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `a71ce8e020b14d5a50f71785e30b0dfb` | `ee17ee3ca138b103eaad18f85a6b71b428352ed77cb6389d8a0065f3bde4798a` |
| **`JS8D3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `b2d8760d029587ffea5543cfd2a8e5a7` | `b4558e51ec8666c99b7209ea89984d33b356b8805f74d62602e2e6e88a9fa9d6` |
| **`JS8D3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `f876c1a3943519d594d3b804d3090f67` | `0c66ed0ebbedb0490496095b31fb07abba6fc0344096daa2c8b3d73599a0c6dc` |
| [`bak/X99-8D3.rom`](bak/X99-8D3.rom) | `16,777,216` | Stock 16MB base image | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |
| [`src/A134C001.efi`](src/A134C001.efi) | `11,776` | Socket 0 main driver (`A134C001` v5 + PCU CSR) | `c510d260c1ddf18a5b66ae6170c26e62` | `b0fa2fa2c2d7c2b28104eace9a31e0e896b78ba667d9bf087ddfc488575ff4b6` |
| [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi) | `8,192` | Dual-socket Socket 1 companion driver (AP MSR + BSP CSR) | `4af0ed9eea8cd328e9053787f2bd2d9d` | `c5b061deadfd6dd6d5d6704005f5069bc83320310b32ee42c996ade40f48ce59` |

</details>
