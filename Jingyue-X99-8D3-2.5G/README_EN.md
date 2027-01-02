# JGINYUE X99-8D3/2.5G Dual-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `8D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `8D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard (`$FID = J9984301`, 2024-09-20, Dual-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Verification Status**: `✅ Community-tested` (Bilibili user [拖延派再快点](https://www.bilibili.com/video/BV1bi1RzKEr2#reply323058766369) reports the JGINYUE 8D3 flashed; 3060m cannot enable ReBAR, 580 works (stock also does))
>
> [Discussion #26](https://github.com/snow930/SnowMod-X99BIOS/discussions/26) — UFGHY reported dual E5-2696 v3 CPUs, 64 GB RAM, DG1 + P100 and sweet-spot defaults. HWiNFO in Windows identified the JGINYUE X99-8D3/2.5G running `SnowMod-8D3` and showed an average active clock of about 3.79 GHz for CPU #0. GPU-Z listed ReBAR as `Enabled` for the DG1, though several fields also showed `Unsupported GPU`.
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99-8D3-2.5G-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **X99-8D3/2.5G (`J9984301`)** stock 16 MB firmware [`原厂底包/J9984301.bin`](原厂底包/J9984301.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. After flashing, no external EFI driver is needed—you can directly tune independent 3-rail negative voltage offsets (IA/CLR/SA) for both CPUs inside the BIOS menu, with native Resizable BAR enabled out of the box.

---

## ✨ What This Mod Brings

- **Dual-Socket All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Built-in `A134C001` v5.6 main driver and dedicated dual-socket companion driver [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) (keeping stock `PpmInitialize` untouched), automatically synchronizing ratio limits, power limits (including dual-socket PCU CSR `0x0A0040E8/EC`), and independent **IA (Core) / CLR (Ring/Cache) / SA (Uncore/System Agent)** negative voltage offsets (`5` to `110 mV`) across both CPUs (Socket 0 and Socket 1), eliminating external EFI drivers.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font while preserving JGINYUE dual-socket fan control, dual 2.5G NICs, and wake-on-power options with 0 missing glyphs.
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively supports Resizable BAR. This build enables `Above 4G` and `Re-Size BAR Support` and disables `CSM` by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- **Hidden Menus Unlocked + Undervolt Freeze-Prevention Tuning**: Unlocks hidden OverClocking Feature, Memory Page Policy/Training, and XE Ratio Limit menus; defaults Package C-State to `C2` and disables `C3/C6` to reduce the risk of light-load idle voltage-droop reboots or freezes under deep undervolting.
- **Stock Low-Level Base Preserved + Win10/11 Anti-BSOD Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official stock image, fully preserving onboard dual 2.5G LAN, audio, and SmartFan control; includes `微码开关工具.bat` for safe one-click bypass of OS runtime microcode updates.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **This release is currently `⚠️ Untested on real hardware`**: Double-check that your board is indeed the **JGINYUE X99-8D3/2.5G Dual-Socket Motherboard** (16 MB SPI Flash) and never cross-flash across different models; keep a stock backup or SPI programmer ready just in case.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus stability tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `8D3ZH_DEF_8M.bin` / `8D3ZH_DEF.ROM`)**, which preserves all modded features and unlocked menus while keeping stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`一键刷写BIOS.bat`](一键刷写BIOS.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME region—lowest risk and automatically backs up your current firmware; extract the entire kit to a **short ASCII-only path** (e.g. `D:\8D3\`) before running, and never cut power during flashing.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\8D3\`), right-click [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs) when prompted; the script automatically backs up your current BIOS to `本机备份/<run>-BIOS备份.bin` and writes `8D3ZH_8M.bin`—press `Y` when FPT asks to proceed.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS Method**: Copy the files to a FreeDOS bootable USB drive, boot into DOS, run [`X_DOS.bat`](X_DOS.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, power off, unplug AC, and clear CMOS (remove battery or short jumper), or boot into BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit.
2. On first boot, the turbo unlock master switch, native ReBAR, pure UEFI, and C2 droop protection are all active by default, **starting safely at `0 mV` undervolt** so you can verify dual-socket boot stability first.
3. Enter **`IntelRCSetup` (`Intel 平台设置 → 超频设置`)** in BIOS to fine-tune core/ring undervolting and ratios as needed:

| BIOS Menu Path | Default in This Build | Plain-English Notes & Recommended Range |
| :--- | :--- | :--- |
| `OverClocking Feature` (`超频功能总开关`) | **Enabled (`启用`)** | Master switch for `A134C001` & dual-socket `J8d3MpAll`; set to `Disabled` to bypass turbo unlock & voltage tuning during troubleshooting |
| `Core Voltage Offset` (`核心电压偏移`) | `0` (`-` prefix) | Start stress testing around `40`–`50` (`-40` to `-50 mV`); good samples may reach `-5` to `-110 mV` |
| `CLR Voltage Offset` (`环形总线/缓存电压偏移`) | `0` (`-` prefix) | Controls L3 cache & ring bus voltage; `-30` to `-45 mV` recommended to avoid WHEA errors |
| `Uncore / SA Voltage Offset` (`非核心/系统代理电压偏移`) | `0` (`-` prefix) | `0` to `-30 mV` recommended (`5–110 mV`); probes `0x80000310` before applying and safely skips if stepping-locked |
| `Package C State limit` (`封装 C 状态限制`) | **C2 state** | Balances idle power saving and dual-socket load-transition stability under undervolting |
| `CPU C3 / C6 report` | **Disabled (`禁用`)** | Prevents deep-sleep voltage-droop reboots or freezes on dual-socket setups at light load |
| `Above 4G Decoding` / `Re-Size BAR Support` | **Enabled (`启用`)** | Native `PciBus` support for large-VRAM GPUs & ReBAR out of the box |
| `CSM Support` (`兼容性支持模块`) | **Disabled (`禁用`)** | Pure UEFI boot, preventing CSM conflicts that disable ReBAR |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative)!** Leaving it at default or selecting `[+]` will not apply an undervolt; always verify the prefix is `[-]` when tuning `Core` or `CLR` voltage offsets.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Bypass & Verify
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- **ReBAR Note**: This build uses native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. Verify `Resizable BAR` shows `Enabled` in GPU-Z inside Windows.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`8D3ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`8D3ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`8D3ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Black screen / no display after flashing (especially on older GPUs)?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and swap in a modern UEFI GPU to enable `CSM Support` in BIOS, or re-run the flash script in a working display setup / use a programmer to flash **`[2]` Stock Default (`8D3ZH_DEF_8M.bin`)**.
  - If excessive undervolting (e.g. beyond `-90 mV`) prevents POST, simply **clear CMOS** to reset to `0 mV`.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `Above 4G Decoding` and `Re-Size BAR Support` under `Advanced / PCI Subsystem` are `Enabled`, and `CSM Support` under `Boot / CSM Configuration` is `Disabled`.
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with updated drivers installed.

- **Q: How to quickly troubleshoot suspected turbo-unlock or dual-socket driver compatibility issues?**
  - Set `OverClocking Feature` to `Disabled` directly in BIOS so `J8d3MpAll` and `A134C001` skip writes immediately; advanced users can also inspect EFI variables `J8d3Dig` / `J8d3Log` (GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`) for boot-time dual-socket MSR status.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore official stock base image**: Copy [`原厂底包/J9984301.bin`](原厂底包/J9984301.bin) to the current directory and run `fptw64.exe -f J9984301.bin` (or flash the upper 8 MB with `-bios`), or run `fpt.exe -f bak\J9984301.bin` under DOS for a full-chip restore; if unable to POST, flash the 16 MB [`原厂底包/J9984301.bin`](原厂底包/J9984301.bin) via a CH341A or similar SPI programmer.
  - **Restore Win10/11 stock microcode**: Run [`微码开关工具.bat`](微码开关工具.bat) as Administrator again and press `R`.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Dual-Socket All-Core Turbo Unlock + Independent 3-Rail Undervolt (`A134C001` v5.6 + `J8d3MpAll` v5)**
   - Ported and recompiled `A134C001` v5.6 and dual-socket Socket 1 sync companion driver [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) with offsets matched to `J9984301` (`IntelSetup` length `0x17C5`, `OverClocking Feature` offset `0x1619`, `PL1/PL2` offsets `0x13B0/0x13B7`, Core offsets `0x163F`/`0x1641`, CLR offsets `0x167A`/`0x167C`, SA offsets `0x167F`/`0x1681`; see [`src/README.md`](src/README.md), keeping stock `PpmInitialize` untouched).
   - Synchronizes Socket 0 / Socket 1 MSR `0x610` (PL1/PL2), dual-socket PCU CSR `0x0A0040E8/EC`, `0x1AD..0x1AF` (ratio limits), `0x620` (Ring ratio), `0x194`, and Core/CLR/SA OC Mailbox negative offsets (`5` to `110 mV`, Domain 3 probed via `0x80000310` first) over the firmware's `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}` (with fallback to `…3C08`).
   - **Removed `0x000306F2` (Haswell-EP) microcode and updated the FIT table** (preserving `0x406F1 rev 0x0B00002E`, `0x406F0`, `0x306F1`, `0x306F0`); Windows 10/11 users can pair with [`微码开关工具.bat`](微码开关工具.bat) to block OS runtime microcode loading.
   - Diagnostic EFI variables: `J8d3Dig` / `J8d3Log` (GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`).
2. **Native Resizable BAR + Pure UEFI Out of the Box (Tool-Free)**
   - Disassembly confirmed that stock `PciBus` (`3C1DE39F`) natively includes PCIe Ext Cap `0x15` (reading `Setup+0x34` Above 4G and `Setup+0x35` Re-Size BAR Support), requiring no extra `ReBarDxe` injection or OS-side tools.
   - 4-store defaults synchronized (`FV_NVRAM` + `StdDefaults/9221315B` + `AMITSE $SPF` + `Setup`/`Platform` IFR): **Above 4G Decoding = Enabled**, **Re-Size BAR Support = Enabled**, **CSM Support = Disabled**.
3. **Chinese–English Reference & Annotation Menu + SimSun 16px Font**
   - Fully localized `AMITSE` (150 strings), `Setup` (836 strings), and `Platform` (5,852 strings), preserving and translating JGINYUE X99-8D3/2.5G board-specific menu entries (NCT5532D Super IO SmartFan, New Boot Option Policy, RTC Wake, PCH Restore AC Power Loss, Dual 2.5G Onboard LAN 1/2 controls, etc.).
   - Injected the merged repo-wide SimSun 16px bitmap font (103 narrow + 802 wide glyphs, 0 missing glyphs across all strings) into `AMITSE`, updating `.rsrc` and `.reloc` PE sections accordingly.
4. **Hidden Menus Unlocked & Power/Stability Defaults Tuned**
   - Removed 3 `SUPPRESS_IF` hidden restrictions in `Platform`: **OverClocking REF**, **Page Policy & Memory Training**, and **XE Ratio Limit**.
   - Default power/OC policy: **Package C State limit = C2**, **CPU C3 report = Disabled**, **CPU C6 report = Disabled**, **Overclocking Lock = Disabled (unlocked)**, **OverClocking Feature = Enabled**.
5. **Zero Modification to Lower 8 MB Stock Structure**
   - The lower 8 MB (IFD / ME region `0x000000..0x7FFFFF`) of `8D3ZH.ROM` is byte-for-byte identical to [`原厂底包/J9984301.bin`](原厂底包/J9984301.bin).

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99-8D3-2.5G/
├─ 8D3ZH_8M.bin                       # Upper 8 MB pure BIOS region image (recommended for Windows -bios)
├─ 8D3ZH_DEF_8M.bin                   # Stock-default 8MB pure BIOS region (keeps stock defaults, legacy/non-GOP GPU compatible)
├─ 8D3ZH.ROM                          # Full 16 MB modded image (programmer / DOS full-chip flash)
├─ 8D3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS / FreeDOS full 16MB flash scripts
├─ 微码开关工具.bat          # Windows 10/11 one-click disable/restore for OS-level mcupdate_GenuineIntel.dll
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # Chinese documentation
├─ src/                               # Dual-socket companion driver source and build/pack scripts
│  ├─ J8d3MpAll.efi                   # Dual-socket Socket 1 sync driver (PE CheckSum 0x0000708D)
│  ├─ J8d3MpAll.c / chkstk.asm / pack_ffs.py / README.md
└─ 原厂底包/
   └─ J9984301.bin                    # JGINYUE stock J9984301 (2024-09-20) backup image (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 | Description |
| :--- | ---: | :--- | :--- | :--- |
| [`8D3ZH.ROM`](8D3ZH.ROM) | `16,777,216` | `987ced41ea338b544d13d3e0236bd155` | `88b74db10bf258ecb4fd58a8707bf6f90845b05bda7fa0f87fe837a1e1682c62` | Full 16 MB modded image (programmer / DOS full-chip flash) |
| [`8D3ZH_DEF.ROM`](8D3ZH_DEF.ROM) | `16,777,216` | `d2b4540434a5574ac01ea9a628499d7e` | `15e958f4041cc03eb9628acd88a0ed21185d435e66b57c19cf53b34ac4224c41` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) |
| [`8D3ZH_8M.bin`](8D3ZH_8M.bin) | `8,388,608` | `b2729351e6bbeca3657feae231126320` | `14870db63448c46bdaa44b715dc7fba587939cea52c04402916767a25ffd3a0f` | Upper 8 MB pure BIOS region image (recommended for Windows `-bios`) |
| [`8D3ZH_DEF_8M.bin`](8D3ZH_DEF_8M.bin) | `8,388,608` | `d375fc4be4101a143c7e8de45d566044` | `c51c474100ad1ad32cc1e514618f1859f1bd0e621c414e6a95698bff51c2461b` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) |
| [`原厂底包/J9984301.bin`](原厂底包/J9984301.bin) | `16,777,216` | `e824f4e33f5718364b96df0311179707` | `8ec1eb8f3868b6058e61ad06cf05fde2f40a7adde92aa0b84d4a8757d8f5a07e` | JGINYUE stock `J9984301` (2024-09-20) backup image |
| [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) | `9,728` | `e9c74aef7fa05b33d2afa529a4f6fab1` | `742be8df8a9c25deb3ba338dc1f043918cec69a88a17a85718929552a8229cf9` | Dual-socket Socket 1 sync driver (PE CheckSum `0x0000708D`) |

**Bundled Scripts & Tools**:
- [`一键刷写BIOS.bat`](一键刷写BIOS.bat): **Windows Admin recommended** (backs up stock BIOS to `本机备份/<run>-BIOS备份.bin`, then flashes `8D3ZH_8M.bin` or `8D3ZH_DEF_8M.bin` only via `fptw64.exe -bios`, without touching ME/IFD).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- [`X_DOS.bat`](X_DOS.bat) / [`X_DOS_NOBACKUP.bat`](X_DOS_NOBACKUP.bat): Flashes the 16 MB image under DOS / FreeDOS using JGINYUE's bundled `fpt.exe` + `fparts.txt`.
- [`微码开关工具.bat`](微码开关工具.bat): One-click disable/restore for Windows 10/11 system-level `mcupdate_GenuineIntel.dll` (for `0x306F2` Haswell-EP turbo unlock use).

</details>
