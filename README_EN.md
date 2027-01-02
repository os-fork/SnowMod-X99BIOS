<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 Custom BIOS (SnowMod-X99BIOS)</h1>

  <p>🌐 <strong>Chinese–English Reference & Annotation UI</strong> · ⚡ <strong>Dynamic All-Core Turbo &amp; IA/CLR/SA 3-Rail Undervolt</strong> · 🔓 <strong>Hidden Menus Unlocked</strong> · 🚀 <strong>Native ReBAR Out-of-the-Box</strong> · 🛠️ <strong>One-Click Flash Kits</strong></p>

  <p>
    <strong>Series</strong>: <strong>Snow X99</strong> ｜ <strong>GitHub</strong>: <a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>Safe Flasher</strong>: <a href="https://github.com/snow930/SnowMod-X99-Safe-Flasher">SnowMod Helper</a> (<a href="https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases">Beta Releases</a>) ｜ <strong>Portal</strong>: <a href="https://snow930.github.io/">snow930.github.io</a> (<a href="https://snow930.github.io/boards/">Boards</a> · <a href="https://snow930.github.io/guides/">Guides</a> · <a href="https://snow930.github.io/changelog/">Changelog</a>) ｜ <strong>QQ Group</strong>: <code>1137521727</code><br>
    Changelog: <a href="CHANGELOG_EN.md">CHANGELOG_EN.md</a> ｜ 中文说明: <a href="README.md">README.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&amp;label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&amp;label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&amp;label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20Verify%20%26%20Feedback-Check--in%20Wall-2EA043?style=flat-square" alt="Community Check-in"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20Support-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

> **Windows kit v6.5**　[Kit guide](docs/flash-kit-v6.md). Use trusted packages only. Select by filename. Failed backups stop the operation.

[Contribute board specifications](common/hardware/README.md) for a specific PCB revision with links to manuals, photos or test results. These details do not affect flash eligibility.

**Snow X99** (`SnowMod-X99BIOS`) is a deeply customized open-source BIOS series for Intel LGA2011-3 (X99) motherboards. Built on top of stock or localized vendor BIOS bases, it **eliminates manual external EFI turbo-unlock patching**, allowing you to tune CPU core/ring voltage offsets and overclocking/memory parameters directly in the BIOS Setup UI with one-click flash kits.

> ⚠️ **Disclaimer**: Flashing a modded BIOS, undervolting, raising power limits, or disabling SVID carries risks of bricking, overheating, or VRM damage. All firmware and settings are provided for technical study and personal reference only. Always back up your stock BIOS first—you assume all responsibility for any hardware damage or data loss.

---

### 🧭 Quick Navigation

| Section | Summary | Section | Summary |
| :--- | :--- | :--- | :--- |
| [✨ Key Features](#key-features) | 5 improvements over stock | [📋 Supported Boards](#supported-boards) | **117 boards &amp; downloads** |
| [🚀 Beginner Guide](#quick-start) | Flash, tune & troubleshoot | [🏷️ File Naming & Versions](#naming-conventions) | `.ROM` / `_8M` / Sweet-Spot / `_DEF` |
| [📢 Recent Updates](#recent-updates) | Latest releases & check-ins | [📖 Detailed Flashing & Tuning](#step-1-flash) | Advanced options & microcode |
| [🖥️ ReBAR & Legacy GPU](#rebar-compat) | Pure UEFI & non-GOP notes | [⚠️ Warnings & Notes](#warnings) | Safety & recovery tips |

---

<a id="key-features"></a>

### ✨ Key Features

| Area | Stock BIOS | Snow X99 (117 Boards; 116 Upgraded to v5.6) |
| :--- | :--- | :--- |
| 🌐 **Bilingual Menu** | English-only, hard for beginners | Clean Chinese menu with original English labels and notes on the right; complete built-in font with zero missing glyphs |
| ⚡ **Turbo / Undervolt / OC** | Multi-core turbo capped; requires manual EFI mod; no direct undervolt or OC | Unlocks E5 v3 all-core turbo out of the box with in-BIOS undervolting (persists after sleep/wake); supports unlocked CPU multiplier & +/- offset or fixed voltage; dual-socket synced; ships **Sweet-Spot** & **`_DEF`** variants ([Convergence Matrix](docs/CONVERGENCE_MATRIX.md)) |
| 🔓 **Hidden Menus** | OC switch and memory timings/voltage hidden | Unlocks OC master switch, memory timings, memory voltage, multiplier limits, and **PP0 current limit (`MSR 0x601`)** |
| 🚀 **Resizable BAR** | Unsupported on most stock X99 boards | Native ReBAR built in on almost all boards; auto-enabled on modern GPUs and survives CMOS resets (a few legacy bases need the bundled tool) |
| 🛠️ **Microcode & Kits** | Redundant microcode blocks turbo; hard to flash | Removes blocking E5 v3 microcode (keeps E5 v4 support); bundles one-click BIOS-region-only scripts, microcode toggle & stock backups |

---

<a id="quick-start"></a>

### 🚀 Beginner-Friendly Flashing & Setup Guide

#### 1. Before You Flash (Match Your Board & Pick the Right Variant)

1. **Check the PCB model, revision and SPI capacity before flashing.** The HUANANZHI TF V3.0 build has been verified only on V3.0 / V1.1. Check the stock BIOS batch and `$FID` for V1.0 / V2.0. **Never flash this build on TF V6.0 or TF V7.0.**
2. **Use the Windows script only on supported boards that boot normally** (or use the GUI **[SnowMod Helper (Beta)](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)** for guided safety checks):
   - Right-click **`一键刷写BIOS.bat`** → **Run as Administrator** (auto-backs up stock BIOS and flashes only the 8MB BIOS region without touching ME or LAN MAC—safest method).
   - *Note*: If using AMI AFU manually, you must use the Aptio 5 version (`AFUWIN v5.x`) with `*_8M.bin`; `v3.x` throws `Error 18`.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` (legacy `备份/` auto-detected on restore) and verifies readback.

| Option | Default Preset | Best For |
| :--- | :--- | :--- |
| **Sweet-Spot Default** | Turbo on, mild undervolt (`-30/-20 mV`), `56s` power limits, CSM off, native ReBAR, `C0/C1` | **Only if** your OS drive is confirmed **GPT (UEFI boot)** + GPU supports pure UEFI/GOP & Above 4G/ReBAR |
| **Stock Defaults (`_DEF`)** | All modded features kept; `OverClocking Feature` defaults `Disabled` (114/116), stock defaults kept (CSM on, 4G/ReBAR off, `0 mV`, `Tau = 1s`) | **Required for MBR OS drives (Legacy boot)!** Also required for legacy GPUs (e.g. R9 390 / non-ReBAR cards), mining/non-GOP cards, or when unsure |

#### 2. Post-Flash BIOS Setup (1 Step for Plug-and-Play, 3 Steps for Tuning)

* **Step 1 (Required): Reset Defaults** — Power off and clear CMOS after flashing, or enter BIOS and press `F9` (Load Optimized Defaults) → `F10` (Save & Exit).
  > 💡 **Plug-and-Play**: If you flashed **Sweet-Spot Default**, all-core turbo, mild undervolt, and ReBAR are already active—skip straight to **Step 3** if you don't want to tweak further!
* **Step 2 (Optional Tuning): Baseline Diff + 6-Row Tuning Fork** (press `F10` to save & reboot; enter **positive mV numbers** with Offset Prefix **`[-]`**; menus live under `Intel 平台设置`):

**1) Out-of-Box Baseline Differences (check which build you flashed; audited across 116 image pairs)**

| Item | Sweet-Spot Default (GPT + GOP GPU) | Stock Defaults `_DEF` (MBR / Legacy GPU) |
| :--- | :--- | :--- |
| CSM / Above 4G / ReBAR | Disabled / Enabled / Enabled | Enabled / Disabled / Disabled (**do not change for MBR / non-GOP**) |
| OverClocking Feature | `Enabled` (116/116) | **`Disabled`** (114/116; `Enabled` on `E097ZH` / `I9TGUIZH` only) |
| Long Pwr Limit Ovrd / PL1·PL2 / Tau | `Enabled` / `0` (**1.2× / 1.4× TDP**) / `56s` | `Enabled` (116/116) / `0` (116/116) / `1s` (115/116)* |
| Core / CLR / Uncore (SA) Offsets | `30` / `20` / `0` (`[-]`) | `0` / `0` / `0` |
| C-State Defaults | `C0/C1`, `C3/C6 Report = Disabled` | Stock (`0x17CB` 52-board sample: `C6 Retention` 44 / `C0/C1` 7; `C3 = Disabled` 52/52; `C6 = Enabled` 50/52) |

> `*` When `OverClocking Feature = Disabled` on `_DEF`, the driver skips `ApplyPowerLimit` and keeps stock BIOS limits. After manually enabling `OverClocking Feature`, keeping `Long Pwr Limit Ovrd = Enabled` applies **`1.2× / 1.4× TDP`**; set `Long Pwr Limit Ovrd = Disabled` if you want strict **`1.0× / 1.2× TDP`** (`I9TGUIZH_DEF_8M.bin` defaults `Tau = 0`).

**2) E5 v3 Tuning Fork (applies to both builds; enable `OverClocking Feature` first on `_DEF`)**

| BIOS Option | 🏆 Performance-First (Microcode Bypass) | 🛡️ Stability-First (Stock Windows Microcode, e.g. `0x44`) |
| :--- | :--- | :--- |
| Windows Runtime Microcode | `Rev 0` (bypass via `微码开关工具.bat`; skips security microcode updates) | Stock (leave Microsoft `mcupdate_GenuineIntel.dll` untouched) |
| **CPU C6 Report** | **Disabled** (required; C6 on risks 1.2 GHz lock / freezes) | **Disabled** (recommended unattended; keep `Enabled` only for lower idle / peak 1T, suspected idle-freeze risk) |
| Package C State Limit | `C0/C1` (optional `C6 Retention` for short bursts) | `C0/C1` (or keep stock `C6 Retention`) |
| SVID Support | Enabled (daily); `Disabled` only with strong VRMs + direct airflow (maxes FPU, but power readout is bogus & thermal-only) | Enabled (no clock gain when disabled on stock `0x44`) |
| Core / CLR Voltage Offset | Try `50–60` / `20` (`[-]`) once stable | Keep `30` / `20` on Sweet-Spot; troubleshoot at `0`, then try `50` / `20` (`[-]`) |
| Power Limits (`Ovrd` / PL1·PL2 / `Tau`) | `Enabled` / `0` (**1.2× / 1.4× TDP**) / `56s`† | Choose `Disabled` for strict **`1.0× / 1.2× TDP`** (Tau untouched), or keep `Enabled` (**1.2× / 1.4× TDP**) + `1–56s` |

*Leave unchanged: `CPU C State = Enabled`, `CPU C3 Report = Disabled`, `Enhanced Halt State (C1E) = keep default` (`0x17CB` 49/52 `Enabled`), `CLR Min / Max Ratio = 12 / 0`, `Uncore (SA) Voltage Offset = 0`, `PP0_CURT_CFG_CTRL_MSR` (unchanged by default; full details in [Step 2](#step-2-bios-tuning)). **E5 v4 users** skip microcode bypass and should set `CPU C6 Report` to **`Enabled`**. If tuning alone prevents booting, simply power off and clear CMOS to recover.*

*`†` Single-board measured reference (not universal defaults): on `HUANANZHI X99-TF V3.0 + E5-2696 v3`, hardware SKU max Tau is `40s` and historical comparisons used `230 / 250 W`; disabling `SVID` under `Rev 0` hit `3.39 GHz / 83°C` (`107/129` thermal throttling) and `505 W` at the wall; `−70 / −80 mV` triggered `WHEA 19` on `APIC ID 20`; `0x44 + C6 off` still lacks a same-condition 7-Zip benchmark.*

**🔓 Unlocked CPU Overclocking (`E5-1650/1660/1680 v3`, `i7-5xxx/6xxx`)** (locked CPUs `E5-1620/1630 v3`, `E5-1600 v4`, `E5-2600 v3/v4` only need the undervolt table above; see [Full Unlocked CPU OC Guide](#step-2-unlocked-oc)):

| Item | Recommended Setting | Notes |
| :--- | :--- | :--- |
| **Starting Ratio** | `1~2` bins above stock all-core turbo (e.g., `38~40`) | Start with `Core / CLR` offsets at `0`; step `+1` once stable, and raise per-core `XE Ratio Limit` if capped in Windows |
| **Voltage (v5.6)** | `[-]` (`-15~-30 mV`) to cool / `[+]` (`+20~+50 mV`) or `Override` for higher OC | v5.6 supports both +/- offsets and fixed voltage; watch temps when adding voltage |
| **Power & Check** | Raise `PL1/PL2` and `Tau = 56s` (keep `SVID = Enabled` daily) | Verify via bundled [`鸡血超频检测.bat`](tools/鸡血超频检测.bat) or [`运行态诊断.bat`](tools/运行态诊断.bat). If tuning prevents startup, power off and clear CMOS first. |

* **Step 3 (E5 v3 Only; Skip for v4): Verify All-Core Turbo in Windows** — Run `运行态诊断.bat` or check full-load clocks in CPU-Z / HWiNFO:
  - **Already at full turbo**: You're done—no further action needed! (Skip the microcode toggle; multiple players reported higher RAM latency and lower read/write speed when enabled.)
  - **Clocks didn't boost**: Right-click `微码开关工具.bat` → **Run as Administrator** → press `Y` → reboot. (**NEVER** manually delete `System32\mcupdate_GenuineIntel.dll`—causes Win10/11 boot-repair BSOD loops!)

#### 3. Quick Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Loops into BIOS, won't boot Windows | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G Decoding` & `Re-Size BAR` first** → enable **`CSM Support`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → `F10`. If the board still fails to boot, see the recovery steps below. |
| Boots at `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with Sweet-Spot `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G Decoding`** & **`Re-Size BAR`** in BIOS and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen with power on | Legacy / mining GPU lacks UEFI GOP | Use an SPI programmer with the matching full `*_DEF.ROM`. Follow the verification and CMOS steps below. |
| Garbled BIOS screen | Above 4G enabled with CSM Video = Legacy | Power off and clear CMOS; never combine both |
| E5 v4 single/dual-core turbo stuck at all-core clock | Sweet-Spot disables CPU C6 Report by default | Enter BIOS **Adv. Power Mgmt → CPU C State Control** and set **`CPU C6 Report`** to **`Enabled`** (keep Package C State at `C0/C1`) |
| Stuck on a POST code / no boot | Startup checks did not finish | Use a hardware SPI programmer with a matching full image or the original full-chip backup as described below. |

<a id="spi-recovery"></a>

**SPI programmer recovery for a black screen, failed boot or rollback**

1. Check the PCB revision and chip capacity. For a 16 MB chip, use the full `.ROM` for that board or its original full-chip backup. For [HUANANZHI TF V3.0](Huananzhi-X99-TF-V3.0/README_EN.md) specifically, use `TFZH_V30.ROM` with a GOP GPU and GPT system drive, or `TFZH_V30_DEF.ROM` for a legacy non-GOP GPU or MBR drive. Never use an 8 MB BIOS-region file as a 16 MB image.
2. Verify the **MD5** against the board documentation for that release. For a backup, use the hash recorded when you saved it. Stop on a mismatch.
3. Disconnect motherboard power. Use a **hardware SPI programmer** to write the full image and verify the readback. Remove the programmer and **clear CMOS with power off** before restarting. Ask a repair technician for help if you lack the equipment or experience.

> 💬 **When asking for help**, include: board model & revision, CPU, GPU, flashed filename, and symptom / POST code (advanced details: [Detailed Flashing & Tuning Guide](#step-1-flash)).

> ✅ **Player Verification & Feedback**: Flashed successfully or hit an issue? Share your hardware setup, boot status, and test results to help upgrade `⚠️ Untested` boards to `✅ Community-tested`!
> - **No-Login Check-in (Recommended for Beginners)**: Run the bundled [`运行态诊断.bat`](tools/运行态诊断.bat) in Windows (read-only anonymized hardware/microcode/ReBAR/`*Dig` telemetry, auto-copied to clipboard), then click **Check-in** in the table below to paste into the board's login-free check-in section on the portal, or browse the [Untested Board Check-in Wall](https://snow930.github.io/community/#untested-boards-title)
> - **GitHub Discussions (Upload `.zip` Backups & Logs)**: [Submit a Check-in Post ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1-board-check-in&title=%5BX99+Check-in%5D+Motherboard+Brand+%26+Model+%28%24FID%29&body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A%0A-+FID%3A%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload)
> - **Request New Board Support (attach stock BIOS)**: [Submit Stock BIOS Request ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82-board-requests&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+Board+Information%0A-+Brand+%26+Model%3A%0A-+FID+%28if+known%29%3A%0A-+PCB+revision+%26+markings+%28please+attach+clear+photos%29%3A%0A-+CPU+%2F+RAM+%2F+GPU+setup%3A%0A%0A%23%23+Stock+BIOS%0A-+Stock+BIOS+version+%26+download+URL%3A%0A-+Stock+BIOS+dump+%28package+as+.zip+and+upload%29%3A%0A-+Current+issues+with+stock+BIOS%3A%0A%0A%23%23+Backup+%26+Adaptation+Request%0A-+Full+SPI+programmer+backup+ready%3F%3A%0A-+Backup+archive+%28.zip%2C+always+keep+a+stock+backup+before+flashing%29%3A%0A-+Requested+features%3A%0A-+Additional+notes+%26+logs%3A) ｜ **Bug Reports**: [Open a GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **Interactive Firmware Hub & Guides**: [Board Catalog](https://snow930.github.io/boards/) · [Flashing Guides](https://snow930.github.io/guides/) · [Changelog](https://snow930.github.io/changelog/)
> - **QQ Group**: <code>1137521727</code> (Snow X99 player chat · flashing help · feedback)

---

<a id="recent-updates"></a>

### 📢 Recent Updates

> Only the most recent updates (2026-12-21 ~ 2027-01-02) are shown below; see [CHANGELOG_EN.md](CHANGELOG_EN.md) for the full history.

* **2027-01-02 (Added 3 Boards w/ Custom Static `brand_logo.bmp` + JGINYUE `D3/D4 V4.1` Dedup Note; 117 Boards Total)**: Added [aigo `X99M D3`](Aigo-X99M-D3/README_EN.md) (`$FID = A99M4301`, DDR3, `ME 9.1.37.1002`, stock native ReBAR, `Form 0x0081` + `$SPF` sync, `907` glyphs), [HUANANZHI `X99-AD4 V2.0 / V2.2`](Huananzhi-X99-AD4-V2.0/README_EN.md) (`$FID = X9AD4008`, DDR4, C612 `SPS 3.1.3.72`, transplanted &amp; relocated `AD4 V2.3` native ReBAR `PciBus` (`Setup 0x7E→0x7D`, `IntelSetup 0x17EC→0x17CB`, 33 disps), `Form 0x0081` + `$SPF` sync, `922` glyphs), and [Koenao / MACHINIST `X99Z V102 (C612RD25)`](Koenao-X99Z-V102-C612RD25/README_EN.md) (`$FID = C612RD25`, actual non-C612 `ME 9.1.37.1002`, lower 8 MB differs by `45,440 B` from `C612RD24R` — never cross-flash, legacy `ReBarDxe` `A8EE1777` removed &amp; native ReBAR `PciBus` transplanted, `904` glyphs). All 3 embed custom static `brand_logo.bmp` (`1200×900` 8bpp, MD5 `59507b568517b6e677728fc02dfcd5db`) and are marked `⚠️ Untested`. Verified Quark backup `X99M PLUS D3(V4.1)主板BIOS文件(1).rar` (`2022-06-15` / MD5 `1F7E630B4FFB5C9D8C18561857261495`) is **100% byte-identical** to [JGINYUE `X99M-PLUS D4 V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README_EN.md) (no duplicate folder; `expectedMemory` relaxed to `ANY`). (`Supermicro X10DAi` download requires Supermicro.com login; pending stock file.)

* **2027-01-02 (Full-Repo Rollout of SnowMod `v5.6` RC9 + Unified Minimal `SnowMod` Boot Logo Across 113 Boards; 114 Total)**: Upgraded all **111 standard boards** (226 `*_8M.bin` images, 214 paired 16 MB `*.ROM` files, 12 dual-socket `*MpAll` drivers, and 5 `src/*.efi` folders, incl. new `Jingsha-X99SE-D3`) plus 2 programmer-only boards ([Supermicro `X10DRi`](Supermicro-X10DRi/README_EN.md) and [ASRock `X99 Extreme3`](ASRock-X99-Extreme3/README_EN.md)) to **`v5.6` RC9**: adds a single-shot anti-loop auto warm reset (`SmSvidRst` 1-byte NV guard with write+readback verification; cleared on boot 2 with `DIAG_SVID_RST = 0x00040000`; deferred branch also skips boot 1 `OC_LOCK` and registers `EndOfDxe` independently; zero reset logic in `A134S3Pei.c`) for Haswell-EP (`0x306F2`) cold-boot SVID disable `CC=0x07` (`OC_MB_REBOOT_REQUIRED`), updates `[SVID Support]` / `[SVID Control Enable]` BIOS top-right help text, and unifies boot logo to the new minimal `SnowMod` logo (`brand_logo.bmp`) across 110 standard boards (77 `SnowModGopLogoDxe` + 33 static `492×400` BMP; preserving stock logos on `PASN-X99-I9T-V1.3-GUI`, Supermicro, ASRock, and Gigabyte). `Huananzhi-X99-TF-V7.0` reclaimed interior dead PADs `[208]`/`[211]` with zero stock-module moves, `ASRock-X99-Extreme3` keeps its bare `_FIT_` table byte-identical, and [Gigabyte `GA-X99-UD4 (rev. 1.0)`](Gigabyte-GA-X99-UD4-V1.0/README_EN.md) stays untouched on M.I.T. `v5.5`. Hardware-verified on `HUANANZHI X99-TF V3.0 + E5-2696 v3` cold boot (`TFV30A134Dg = 0x00041BAE`; see [docs/v5.6.md](docs/v5.6.md) and [Convergence Matrix](docs/CONVERGENCE_MATRIX.md)). Optional upgrade for users who do not need SVID PowerCut or the new logo.

* **2027-01-01 (Full-Repo Upgrade to SnowMod `v5.6` RC7: 110 Standard + 2 Programmer-Only Boards)**: Upgraded all **110 standard boards** (224 `*_8M.bin` images, paired 16 MB `*.ROM` files, 12 dual-socket `*MpAll` drivers, and 5 `src/*.efi` folders) plus 2 programmer-only boards ([Supermicro `X10DRi`](Supermicro-X10DRi/README_EN.md) and [ASRock `X99 Extreme3`](ASRock-X99-Extreme3/README_EN.md)) to **`v5.6` (RC7)**, adding `SmPwrSnap v2` (168B) with unconditional read-only `EndOfDxe` telemetry, 16-bit `PL1 Tau` bounds fixes, safe `OC_LOCK` skipping, and `SmPerfMode` support (see [docs/v5.6.md](docs/v5.6.md) and [Convergence Matrix](docs/CONVERGENCE_MATRIX.md)). [Gigabyte `GA-X99-UD4 (rev. 1.0)`](Gigabyte-GA-X99-UD4-V1.0/README_EN.md) remains on its dedicated M.I.T.-safe `v5.5` build. Flash kits now also bundle `性能模式切换.bat` and `分线程测试.bat`. Users running stably on `v5.5` **do not need to re-flash**; upgrade if you need `SmPwrSnap v2`, `SmPerfMode`, or the unlocked-CPU `OC_LOCK` fix.

* **2026-12-31 (Community Check-in: JINGSHA `X99-D8I` Verified Working on `v5.5` 8MB)**: QQ group member **2698v3-劲鲨d8i** confirmed on real hardware that [JINGSHA X99-D8I+ / X99-D8I](Jingsha-X99-D8I-PLUS/README_EN.md) (`$FID = X99-D007`) works seamlessly on an **X99-D8I** board (`E5-2698 v3`) after flashing the stock BIOS via SPI programmer and then flashing the latest `v5.5` 8 MB image from the website. Removed stale "v5.4 pending feedback" notes and cleaned up legacy typos in the board READMEs. Docs-only update; **no BIOS image changes**, existing users do not need to re-flash.
* **2026-12-30 (Added Koenao `ZX99_V1.31` (`KLX99114`, 8MB pure BIOS) & JGINYUE `X99M GAMING D3 V1.0` `X9MPS004`; 113 Boards / 17 Brands, `v5.6` Stack; 2 Dedup Verifications)**: Added [Koenao ZX99 V1.31 (`ZX99_V1.31` / `KLX99114`)](Koenao-X99-KLX99114/README_EN.md) (8MB `-bios` only, legacy `Ser8989_DXETurboHack` removed, native ReBAR, `Form 0x0081` + `$SPF` sync) and [JGINYUE X99M GAMING D3 V1.0](Jingyue-X99M-GAMING-D3/README_EN.md) (`$FID = X9MPS004`, `2024-10-09`, genuine C612 `SPS 3.1.3.72`, 3 top-level FVs, native ReBAR). Verified **`科脑X99E V1.3 DDR3`** is 0-byte identical outside runtime NVRAM to [Koenao-X99E3-V1.4](Koenao-X99E3-V1.4/README_EN.md), and **`X99H671 DDR3`** is 0-byte identical outside runtime NVRAM to [TG-X99G581](TG-X99G581/README_EN.md) (no duplicate folders needed).
* **2026-12-30 (Community Check-in: KOENAO `ZX-D3M V1.2` ↔ `ZX-X99D3M V1.21` Cross-Flash & `KINGBOX X99Ultra-D3` Fix)**: [KOENAO ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README_EN.md) (`$FID = 99D3M005`) promoted to `✅ Community-tested` — Bilibili user **风挽寄遥舟** confirmed on real hardware that the 8 MB BIOS regions of **KOENAO `ZX-D3M V1.2` (`99D3M005`) and [KOENAO ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README_EN.md) (`99D3M006`) are cross-flashable with all functions working normally** (`V1.21` ships a newer base BIOS). Additionally, **`SYSFAN` speed control failure and missing `EFI Shell`** on these boards can be resolved by cross-flashing **[KINGBOX X99Ultra-D3](Kingbox-X99-Ultra-D3/README_EN.md)** (`$FID = X9UD3001`, 8 MB `-bios` region only). Always back up your stock BIOS first, flash only the 8 MB `-bios` region, and keep an SPI programmer handy (batch differences may apply). Docs-only update; **no BIOS image changes**, existing users do not need to re-flash.
* **2026-12-29 (Added KOENAO `ZX-X99D4M4 V1.11`; 109 Boards / 16 Brands, `v5.6` Stack)**: Added [KOENAO ZX-X99D4M4 V1.11](Koenao-ZX-X99D4M4-V1.11/README_EN.md) (`⚠️ Untested`, `$FID = X99M4003`, `2023-09-05`, DDR4, desktop 8-series PCH / `ME 9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, `NCT5532D`): removed `0x306F2:0x43` keeping `0x406F1:0xB000036`, `MPDT` &amp; `FIT @ 0xFFD90000`; injected committed `HEAD` `A134C001 v5.6` (`D4m411A134D`) &amp; `A134S3Pei v5.6`; **kept untouched stock `PpmInitialize`** to prevent D4M4 reboot loops and stock dual-switch native ReBAR `PciBus`; unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` &amp; `Form 0x0081` (`$SPF` `2,111` pointers shifted `+15`); 4-store sync incl. active `FV[1]` `attr=0x88` tails; `SimSun 16px` `896` glyphs (`0` missing); ships `D4M411ZH` &amp; `D4M411ZH_DEF` (**do NOT cross-flash with `V1.13 / X99M4004`**).
* **2026-12-29 (Added `PASN X99-I9T V1.3` GUI Edition (`X99104`); 111 Boards / 17 Brands, `v5.6` Stack)**: Added [**PASN X99-I9T V1.3 (GUI)**](PASN-X99-I9T-V1.3-GUI/README_EN.md) (`$FID = X99104`, `2018-10-11`, DDR4, MSI Click BIOS II GUI, 8-series `ME 9.1.40.1000`, `NCT6792D`, `ReBarDxe + ReBarState.exe`, clean `FV[0]` + `Form 0x0081`/`0x03A3` unlocked, `966` glyphs, stock `OemLogo`/`MyOemLogo1`/JPEG `Logo.bmp` preserved, `v5.6`, `⚠️ Untested`; **same motherboard as classic text-UI `X9I9T006`** — clear CMOS after switching editions).
* **2026-12-29 (Added `PASN I9T V1.3` &amp; Rebuilt HUANANZHI `X99-T8 V7.0` on Official Clean Stock; 110 Boards / 17 Brands, `v5.6` Stack)**: [**PASN I9T V1.3**](PASN-X99-I9T-V1.3/README_EN.md) (`$FID = X9I9T006`, `2018-01-26`, 8-series `ME 9.1.40.1000`, `NCT6792D`, `ReBarDxe + ReBarState.exe`, `.rsrc+0x20` unlocked `Form 0x0081` &amp; `0x03A3`, `917` glyphs, `v5.6`); [**HUANANZHI X99-T8 V7.0**](Huananzhi-X99-T8-V7.0/README_EN.md) switched to official clean factory `99t8v70.bin` (`2026-09-14` package, `0x306F2:0x3D` removed) and rebuilt all 8 ZH/EN variants on `v5.6` (`918` glyphs + `SnowModGopLogoDxe`). Both `⚠️ Untested`.
* **2026-12-28 (Added HUANANZHI `X99-QD3`, Supermicro `X10DRi`, &amp; MACHINIST `X99-V9S MV872000`; 108 Boards / 16 Brands, `v5.6` Stack)**: All 3 new boards are built from current `HEAD` `v5.6` (RC3) source and honestly stamped `-v5.6` (default sweet-spot values match the `v5.5` baseline; all marked `⚠️ Untested`). Added [HUANANZHI X99-QD3 V1.0](Huananzhi-X99-QD3/README_EN.md) (`$FID = H81X9903`, DDR3, stock `PpmInitialize` kept to prevent `12x` clock lock + ported `QD4-V1.0` native ReBAR, `908` glyphs; **never cross-flash with DDR4 `X99-QD4`**), [Supermicro X10DRi](Supermicro-X10DRi/README_EN.md) ([Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80), `$FID = 00728007`, dual-socket DDR4 / C612 / official `3.4a`, **SPI programmer 16MB only**, `SmX10MpAll v5.6` + `ReBarDxe` + `ReBarState.exe`, zeroed `AMITSE` `gPagesToRemove` to expose `IntelRCSetup` + unlocked hidden menus, stock `7BB28B99` logo preserved for BMC/iKVM, `934` glyphs), and [MACHINIST X99-V9S (`MV872000`)](Juxieshi-X99-V9S-MV872000/README_EN.md) (`2026-07-08`, DDR4, `NCT6796D`, stock dual-switch native ReBAR, `910` glyphs; **never cross-flash with `G796K010`**).
* **2026-12-28 (Community Check-in: HUANANZHI `X99-F8 V5.0` & `X_DOS.bat` Anti-Brick Warning Fix)**: [HUANANZHI X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README_EN.md) (`$FID = G3X99916`) promoted to `✅ Community-tested` ([Issue #78](https://github.com/snow930/SnowMod-X99BIOS/issues/78): `@kimouser64` confirmed clean boot into Windows with the 16M image via programmer). Also updated all 95 `X_DOS.bat` scripts to replace the stale `*_BIOS_ONLY.bat` fallback hint with an explicit `-bios` anti-brick warning (`fpt -f <8M_FILE>.bin -bios`). Docs and DOS script hint updates only; no BIOS image changes.
* **2026-12-28 (Community Check-in: KOENAO `ZX-X99D3M V1.21`)**: [KOENAO ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README_EN.md) (`$FID = 99D3M006`) promoted to `✅ Community-tested` ([Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79): `@TigerShota` verified `_DEF` build `D3M121ZH_DEF_8M.bin` on `E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G` — bilingual BIOS menu, `SmOcSnap` diagnostics, and 10-core full-load all-core turbo `3.39–3.40 GHz` confirmed). Docs-only verification update; no BIOS image changes, existing users do not need to re-flash.
* **2026-12-28 (Added KOENAO `ZX-X99D3M V1.21` 8MB BIOS-Only Build; 105 Boards / 15 Brands)**: Added [KOENAO ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README_EN.md) (Discussion #79 by `@TigerShota`, `$FID = 99D3M006`, `2024-03-05`, DDR3, `NCT5532D`, `ALC892`; ships 8 MB `D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin` and `-bios` scripts only; never cross-flash with `99D3M005` / `9D3MR202`) with full **SnowMod v5.5** (`0x306F2` removed, E5 v4 `0x406F1` kept, `A134C001`/`A134S3Pei` v5.5, 3-site `PpmInitialize`, untouched native ReBAR, unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` + `Form 0x0081` & `$SPF` sync, `800×600` Mode 0, 4-store sync, `SimSun 16px` 894 glyphs / 0 missing, `SnowModBrandDxe`, `SnowModGopLogoDxe`).

* **2026-12-28 (Unlocked BIOS PP0 Current Limit Menu `Form 0x03A3` Across All 104 Boards)**: Flipped the `SuppressIf TRUE (0x46 02 → 0x47 02)` gate on `Form 0x03A0` → `Form 0x03A3` (`Program PP0_CURT_CFG_CTRL_MSR` / `MSR 0x601`) in-place inside `Platform (ABBCE13D)` with zero byte shift and zero `$SPF` changes (3 boards already unlocked + 101 newly unlocked, covering all 212 variants / 412 image files). Added in-place slack / equal-size `PAD (0xF0)` append and `assert_fit_intact()` guards to protect the raw `_FIT_` table in `ASRock-X99-Extreme3`'s `FV @ 0x290000` tail. Menu path: `Intel 平台设置 → 高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR` (driver clamps `<= 2040` / `255 A` to prevent POST `92`; keep VRM cooling sufficient and never disable `FIVR Faults`). Optional re-flash for users who want in-BIOS current limit control.

* **2026-12-27 (Added Gigabyte `GA-X99-UD4 (rev. 1.0)` Programmer-Only Build; 104 Boards / 15 Brands)**: Added [Gigabyte GA-X99-UD4 (rev. 1.0)](Gigabyte-GA-X99-UD4-V1.0/README_EN.md) (`$FID = 8A07AG07`, BIOS `F22`, non-standard 14 MB BIOS layout + DualBIOS, SPI programmer 16 MB full-chip only; preserves stock UI/Logo, M.I.T. menus, and clean `PpmInitialize`; `0x306F2` removed + `A134C001 v5.5` + `ReBarDxe` + `ReBarState.exe` + `SnowModBrandDxe v5.5`; unlocks `Page Policy`/`Memory Training`; sweet-spot synced across 3 stores).
* **2026-12-27 (Added KOENAO `X99-Turbo V1.31`; 103 Boards / 14 Brands)**: Added [KOENAO X99-Turbo V1.31](Koenao-X99-Turbo-V1.31/README_EN.md) (Discussion #74, `$FID=X99H8816`, `2023-02-24`, desktop 8-series PCH / ME `9.1.30.1008`, `IT8772E`, removed legacy `Ser8989_DXETurboHack`, rebuilt clean `FV[0]`, `A134C001 v5.5` + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch + transplanted native `PciBus` ReBAR linked to `Above 4G` + `640×480 → 800×600` fix + `SimSun 16px` bilingual UI with 895 glyphs / 0 missing; ships `TB131ZH` and `TB131ZH_DEF`).
* **2026-12-26 (Added HUANANZHI `X99-4MF V1.0`; 102 Boards / 14 Brands)**: Added [HUANANZHI X99-4MF V1.0](Huananzhi-X99-4MF/README_EN.md) (`$FID=X94MF005`, DDR4, desktop 8-series PCH / ME `9.1.30.1008`, `NCT5532D`, native ReBAR, `SnowMod-X99BIOS v5.5` + 4-store sync incl. LZMA `9221315B` & explicit `CSM/ReBAR` `0x5B` defaults + `SimSun 16px` bilingual UI with 925 glyphs / 0 missing; ships `X94MFZH` and `X94MFZH_DEF`). Also confirmed `X9AD3010.bin` is byte-identical to existing [Huananzhi-X99-AD3-V3.0](Huananzhi-X99-AD3-V3.0/README_EN.md).
* **2026-12-24 (Community reports)** — A QQ group member confirmed POST on the [Angxun X99-P8D3](Angxun-X99-P8D3/README_EN.md) after flashing. The PCB revision and image were unspecified. The [JINGSHA X99 V1.0](Jingsha-X99-V1.0/README_EN.md) (`KLX99018`) booted with sweet-spot defaults, reached 3.3 GHz all-core and showed ReBAR enabled in GPU-Z. See [Discussion #70](https://github.com/snow930/SnowMod-X99BIOS/discussions/70).
* **2026-12-24 (Community Check-in: JGINYUE `X99 TITANIUM D4 ATX V1.21 / V1.01`)**: Added a new real-hardware check-in for [JGINYUE X99 TITANIUM D4 ATX V1.21 / V1.01](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md) from QQ group member **亚** (`E5-2696 v4` + 32 GB DDR4 4×8 GB / 2400 MHz + `AMD Radeon RX 580 2048SP`, GPT, `SnowMod-TID4-v5.1` flashed successfully and boots cleanly). Docs-only verification update — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-24 (Added JGINYUE `X99M-G D3/ARGB V2.2`; 101 Boards / 14 Brands)**: Added [JGINYUE X99M-G D3/ARGB V2.2](Jingyue-X99M-G-D3-ARGB-V2.2/README_EN.md) (`$FID=X9MG3006`, DDR3, `NCT5532D`, native ReBAR, built from the clean stock BIOS inside the official archive, `SnowMod-X99BIOS v5.5` + 4-store sync + `SimSun 16px` bilingual UI with 0 missing glyphs; ships `MG3V2ZH` and `MG3V2ZH_DEF`).
* **2026-12-24 (Added JGINYUE `X99 GAMING8 D3`; 99 Boards / 14 Brands)**: Added [JGINYUE X99 GAMING8 D3](Jingyue-X99-GAMING8-D3/README_EN.md) (`$FID = KLX99107`, `2019-08-28`, DDR3, desktop 8-series PCH / ME `9.1.37.1002`, `NCT5532D`; `0x306F2` removed + `A134C001 v5.5` + 3-site `sigB` `PpmInitialize` patch + ported native ReBAR `PciBus` from `KLX99109` + `.rsrc` expansion for `Form 0x0081` & `$SPF` sync + `SimSun 16px` `903` glyphs / `0` missing).
* **2026-12-24 (Added ASRock `X99 Extreme3` Programmer-Only Build; 98 Boards / 14 Brands)**: Added [ASRock X99 Extreme3](ASRock-X99-Extreme3/README_EN.md) (`$FID = A1219`, BIOS `3.70`, non-standard 14 MB BIOS layout, SPI programmer 16 MB full-chip only; stock UI/Logo preserved, `0x306F2` removed + `A134C001 v5.5` + custom 3-site `PpmInitialize` patch + `ReBarDxe` + `ReBarState.exe`).
* **2026-12-23 (Added Koenao `ZX-DU99D4 V1.41` Dual-Socket Board; 97 Boards Total)**: Added [Koenao ZX-DU99D4 V1.41](Koenao-ZX-DU99D4-V1.41/README_EN.md) (`$FID = DU994400`, dual-socket DDR4, C612 / `SPS 3.1.3.38`, stock native ReBAR, `Du99MpAll v5`, `900` glyphs / `0` missing).
* **2026-12-23 (Fixed `X99-P3` DDR3 pre-check + Added `X99-P3 V1.6` & `V9.01`; 96 Boards Total)**: Fixed the `DDR4` typo in [ANGXUN X99-P3 V5.23](Angxun-X99-P3-V5.23/README_EN.md) flash pre-check and added cross-chipset guards; added [ANGXUN X99-P3 V1.6](Angxun-X99-P3-V1.6/README_EN.md) (`$FID = X99P3010`, desktop 8-series PCH / ME 9.1, `2026-03-11`, `899` glyphs) and [ANGXUN X99-P3 V9.01](Angxun-X99-P3-V9.01/README_EN.md) (`$FID = X99P3002`, desktop 8-series PCH / ME 9.1, `2025-11-19`, `896` glyphs), both built on `v5.5`, passing `x99_rom_inspect`, `x99_bios_localize`, and `audit-ffs`, with cross-links across all 3 revisions.
* **2026-12-23 (Added `TG-X99G581`, `Angxun-X99-QD3-V2.0`, & `EVGA-X99-FTW-K`; 94 Boards Total)**: Added [TG-X99G581](TG-X99G581/README_EN.md) (Discussion #71, `@cqwoo`, `$FID = X99H8816`, ported native ReBAR from Jingyue X99M-H D3, `v5.5`), [ANGXUN X99-QD3 V2.0](Angxun-X99-QD3-V2.0/README_EN.md) (official `2026-10-13`, `$FID = X9QD3003`, C612 / SPS `3.1.3.72`, stock native ReBAR, `v5.5`), and [EVGA X99 FTW K (`151-BE-E097`)](EVGA-X99-FTW-K/README_EN.md) (official BIOS `2.08`, `$FID = 1ASUX208`, custom 3-site `PpmInitialize` patch, stock `PciBus` retained, no `$SPF`, `v5.5`), bringing the repo total to 94 boards / 13 brands.
* **2026-12-23 (Community Check-in: 5 New Bilibili Check-ins across 4 Boards)**: Added 2 new success reports for [JGINYUE X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md): [你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952) on 12-22 07:39 — "successfully booted after flashing yesterday" (previously reported not finding the overclock master switch); [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185) on 12-23 16:44 — "All good now, power readings display normally". [ANGXUN X99-XD3](Angxun-X99-XD3/README_EN.md): [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016) on 12-22 21:35 — "Angxun XD3 succeeded", followed up at 23:59 about high voltage and AVX2 throttling. [HUANANZHI X99-TF V3.0](Huananzhi-X99-TF-V3.0/README_EN.md): [脑容量](https://www.bilibili.com/video/BV1bi1RzKEr2#reply327849167456) on 12-23 09:06 — "2696v4 tuned — OK now, turbo frequency normal". [KOENAO / MACHINIST X99Z V102](Koenao-X99Z-V102/README_EN.md): [黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001) on 12-23 19:02 — "flashed and usable", asked whether the core-disable feature is gone after flashing (couldn't find it after searching). This is a docs-only verification update; no BIOS image changes — existing users do not need to re-flash.
* **2026-12-23 (Full-Repo Upgrade to `SnowMod-X99BIOS v5.5` & Community Check-ins)**: Upgraded all **91 motherboards** (**186 `_8M.bin` images, 178 paired 16 MB `.ROM` files**, excluding 4 pure-8MB BIOS boards, sweet-spot + `_DEF`) to **`SnowMod-X99BIOS v5.5`** (`A134C001 v5.5` + `A134S3Pei v5.5` + dual-socket `X99MpAll v5.5` + `SnowModBrandDxe v5.5`, `12/23/2026`): directly programs `MSR 0x150` (`MaxOcRatio`, Fixed Override, and `[+]`/`[-]` offsets) when `ocBins == 7` (unified `0x50`/80x bound; fixes stock `OcInit` skipping non-CRB X99 boards), preserves stock / per-core `XE Ratio Limit` when `Core Max OC Ratio = 0`, clamps `MSR 0x601 <= 2040` (255 A) and mirrors it to Socket 1 in `X99MpAll v5.5` to prevent POST `92` hangs on `2048`, adds `SmOcSnap` 56 B runtime snapshots (paired with `tools/鸡血超频检测.bat`), and syncs all sweet-spot variants to v5.5 defaults (`C0/C1`, `1.2x/1.4x TDP + 56s Tau`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`; `_DEF` stays stock). Promoted [HUANANZHI X99-AD4 V2.3](Huananzhi-X99-AD4-V2.3/README_EN.md) to `✅ Community-tested` (thanks to **陈 2698bv3-昂讯xd4**), and thanks to **精粤X99 GAMING D4/ARGB E5 1650V3** for assisting with **`E5-1650 v3` unlocked multiplier overclocking** testing on [JGINYUE X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md)!

* **2026-12-22 (Community Check-in: HUANANZHI X99-TF V7.0 & Boot Logo Fix)**: [HUANANZHI X99-TF V7.0](Huananzhi-X99-TF-V7.0/README_EN.md) promoted to `✅ Community-tested` (thanks to lcz.me user [Pitt](https://lcz.me/topic/3799/16) for real-hardware testing and helping troubleshoot/verify the boot logo issue). Accompanied by commit `3a126c6`, which removed the nested `05CA020B` stock logo on `TF-V7.0` and replaced stock static logos across 21 boards; re-flashing is optional for users who want the updated boot logo display.
* **2026-12-22 (Community Check-in: HSGM X99-YF3 & Repo-Wide Microcode Bypass Advisory Update)**: [HSGM X99-YF3](HSGM-X99-YF3/README_EN.md) promoted to `✅ Community-tested` (thanks to QQ group member **小手不要抖**: verified `E5-2696 v3` 12C/24T all-core `3.7 GHz` turbo unlock, `1N` Command Timing working, and confirmed across old and new BIOSes that enabling `微码开关工具.bat` increases memory latency from ~`71–71.9 ns` to `83 ns`). Accordingly, all docs, scripts, and diagnostics across the repo now recommend: **check whether all-core turbo is already active first; skip the microcode toggle if it works, and run it only if turbo fails to activate**. Documentation/script update only — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-22 (Eliminated All Hidden BIOS Menus Across the Repo + 7 Boards Upgraded to `v5.4`)**: A full 91-board re-scan identified and fixed remaining locked menus (`0x03F0` / `0x007D` / `0x007E` / `0x0381`) or missing `Form 0x0081` memory timings/voltage entries on 20 boards, and upgraded the 7 non-v5.4 boards to `SnowMod-X99BIOS v5.4` (`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`). Repo-wide re-scan confirmed 0 locked and 0 missing.
* **2026-12-22 (HUANANZHI `X99-TF V3.0` Upgraded to `v5.4` & Naming Unified)**: Unified the hardware-verified baseline board from `V3R` (`Huananzhi-X99-TF-V3.0-ReBAR-Native`) to [`Huananzhi-X99-TF-V3.0`](Huananzhi-X99-TF-V3.0/README_EN.md) (`TFZH_V30.ROM` / `TFZH_V30_8M.bin`), and upgraded to `SnowMod-X99BIOS v5.4` (XE OC bypass, direct `MSR 0x601` current limit control, `-110 mV` undervolt cap removed, native ReBAR preserved).
* **2026-12-22 (7 `FormId: 0x3F0`-Unlocked Boards Upgraded to `v5.4`)**: Upgraded `Angxun-X99-2D3-V1.0`, `Huananzhi-X99-CH8-V3.0`, `Huananzhi-X99-TF-V7.0`, `Jingyue-X99-9D3`, `Jingyue-X99-GAMING9`, `Jingyue-X99-TITANIUM-D3-V1.21`, and `Koenao-X99Z-V102` to `SnowMod-X99BIOS v5.4`.
* **2026-12-22 (Unlocked Hidden `OverClocking Feature` `FormId: 0x3F0` on 11 Boards + `MGD4A` Upgraded to `v5.4`)**: Removed the stock hidden condition on `OverClocking Feature` (`FormId: 0x3F0`) in `Platform Setup` across 11 boards, and upgraded [`Jingyue-X99M-GAMING-D4-ARGB`](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md) to `v5.4`.
* **2026-12-22 (Added `Koenao-X99E3-V1.4` & `Koenao-X99-KLX99115`; 91 Boards Total)**: Added [KOENAO X99E3 V1.4](Koenao-X99E3-V1.4/README_EN.md) (`$FID = X99P3003`, `v5.4`) and [KOENAO X99-KLX99115](Koenao-X99-KLX99115/README_EN.md) (`$FID = KLX99115`, FIT fix), bringing the repo total to 91 boards.
* **2026-12-22 (HSGM `CF4 / PF4 / PF7 / YF3` Unified to `v5.4` & Fixed Hardcoded `3N` Command Timing)**: Applied Plan B `UncoreInitPeim` patch to unlock factory hardcoded `3N` Command Timing on all 4 boards (`Auto` falls back to `3N`; manual `1N / 2N / 3N` takes effect) and unified all 4 on `SnowMod-X99BIOS v5.4`.
* **2026-12-21 (Community Check-in: KOENAO / MACHINIST X99Z V102, ANGXUN X99-DS3 V4.0, JGINYUE X99M-G D4/ARGB V2.3)**: [KOENAO / MACHINIST X99Z V102](Koenao-X99Z-V102/README_EN.md), [ANGXUN X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README_EN.md), and [JGINYUE X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md) promoted to `✅ Community-tested` (Bilibili video [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) comments: [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) flashed and OK — previously reported missing `_DEF` ReBAR option passed after the update; [DPP8425](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323820049297) succeeded, −100 mV stable; [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) booted successfully with only low power readings, corrected board to JGINYUE X99M-G D4/ARGB (official id/302)); verification status only — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-21 (Community Check-in: JGINYUE X99M GAMING D4/ARGB V3.1)**: [JGINYUE X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md) promoted to `✅ Community-tested` (GitHub user [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) check-in: `E5-2690 v3` + 2×8GB DDR4-2400 (DIMM_B1 / D1) + Intel Arc A770, Windows 11 26200 UEFI, Sweet-Spot Default booted, full-load all-core 3.5 GHz (% Processor Performance 134.6%), GPU-Z Resizable BAR enabled; also reported abnormal RAPL power readings and PawnIO MSR read `0xC0000096`); verification status only — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-21 (Added `HSGM-X99-CF4`, `Jingyue-X99M-G-D4-ARGB-V2.3`, `HSGM-X99-PF4`, `Jingyue-X99-GAMING9` & Upgraded `Yingjie-ZX-X99D3M-V2.1`)**: Added [HSGM X99-CF4](HSGM-X99-CF4/README_EN.md), [JGINYUE X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md), [HSGM X99-PF4](HSGM-X99-PF4/README_EN.md), and [JGINYUE X99 GAMING9 ATX V2.0](Jingyue-X99-GAMING9/README_EN.md), and upgraded [YINGJIE ZX-X99D3M V2.1](Yingjie-ZX-X99D3M-V2.1/README_EN.md) to the clean factory `9D3MR202` ME base.

> 👉 [View Full Changelog (CHANGELOG_EN.md)](CHANGELOG_EN.md) ｜ [Portal Changelog ↗](https://snow930.github.io/changelog/) ｜ [Convergence Audit Matrix](docs/CONVERGENCE_MATRIX.md)

---

<a id="naming-conventions"></a>

### 🏷️ File Naming & Versions

All 117 boards in this repository include 116 boards on **SnowMod v5.6** and 1 Gigabyte M.I.T.-safe board on **v5.5**. Numbers in filenames only identify firmware revisions or PCB variants—they are **not factory vendor versions**:

| Category | Description |
| :--- | :--- |
| **Dual firmware files** | `*.ROM` (full 16MB image for SPI programmers) and `*_8M.bin` (8MB BIOS region only, **recommended for Windows flashing** without touching ME/MAC; 6 pure-8MB boards ship 8MB only) |
| **Sweet-Spot Default** | Standard filename (e.g. `TFZH_V30_8M.bin`); turbo on, mild undervolt (`-30/-20 mV`), `56s` power limits, CSM off, native ReBAR, and `C0/C1` — **only for confirmed GPT drives + UEFI/GOP GPUs compatible with Above 4G/ReBAR** |
| **Stock Defaults (`_DEF`)** | `_DEF` suffix (e.g. `TFZH_V30_DEF_8M.bin`); **keeps 100% of modded features** while restoring factory defaults (CSM on, 4G/ReBAR off, `0 mV`) — **required for MBR OS drives**, legacy/non-ReBAR GPUs (e.g. R9 390), mining/non-GOP cards, or when unsure |
| **Flash kits & tools** | Each board ships a `*-flash-kit.zip` archive. Prefer `一键刷写BIOS.bat` or GUI **[SnowMod Helper (Beta)](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)**; also bundles `兼容性体检.bat`, `运行态诊断.bat`, `鸡血超频检测.bat`, `微码开关工具.bat`, `性能模式切换.bat`, and `分线程测试.bat` |
| **ReBAR modes** | **Native (no tool)** activates automatically and survives CMOS resets; a few legacy bases marked **ReBarDxe + tool** require re-running `ReBarState.exe` after clearing CMOS |
| **Stock base ROM (`原厂底包/`)** | Each board folder's `原厂底包/` directory holds the stock/reference base image for verification or SPI programmer reference (**NOT** your own machine backup; flash kit saves yours under `本机备份/`) |

---

<a id="supported-boards"></a>

### 📋 Supported Motherboards (17 Brands / 117 Models)

#### HUANANZHI (27)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>⭐ <a href="Huananzhi-X99-TF-V3.0/README_EN.md"><strong>X99-TF V3.0</strong> (Verified on V3.0 / V1.1 · Check stock <code>$FID</code> on V1.0 / V2.0 · Never flash on V6.0 / V7.0)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Hardware-verified</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/X99-TF-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v3-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-8M-T-V1.3/README_EN.md"><strong>X99-8M-T V1.3</strong> (<code>X98MT005</code> · 2022-12-01 DDR3 · ported ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8M-T-V1.3/Huananzhi-X99-8M-T-V1.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-8m-t-v1-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V6.0/README_EN.md"><strong>X99-TF V6.0</strong> (<code>HN368001</code> · 2026-04-17 · native ReBAR · HUANANZHI X99-TF V1/V2/V3 and V6.0 differ in hardware design — never cross-flash)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README_EN.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v6-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README_EN.md"><strong>X99-T8 GAMING V2.0</strong> (Legacy initial build · <code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README_EN.md"><strong>X99-AD3</strong> (10-phase VRM, V1/V2/V4.4 · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README_EN.md"><strong>X99-AD3 V3.0</strong> (6-phase VRM · <code>X9AD3010</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3-v3-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD4-V2.0/README_EN.md"><strong>X99-AD4 V2.0 / V2.2</strong> (DDR4 · C612 <code>SPS 3.1.3.72</code> · <code>X9AD4008</code> · ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-AD4-V2.0/Huananzhi-X99-AD4-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad4-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD4-V2.3/README_EN.md"><strong>X99-AD4 V2.3</strong> (DDR4 · C612 <code>SPS 3.1.3.72</code> · <code>X9AD4010</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad4-v2-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README_EN.md"><strong>X99-BD3</strong> (<code>V1.35</code> / <code>X9BD3011</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-bd3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD4-V1.35/README_EN.md"><strong>X99-BD4 V1.35</strong> (<code>X9BD4006</code> · DDR4)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD4-V1.35/Huananzhi-X99-BD4-V1.35-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CH8-V3.0/README_EN.md"><strong>X99-CH8 V3.0</strong> (<code>G3X99018</code> · DDR4 · AST2300/2400)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CH8-V3.0/Huananzhi-X99-CH8-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD3/README_EN.md"><strong>X99-QD3 V1.0</strong> (<code>H81X9903</code> · DDR3 · ported ReBAR · v5.6)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD3/X99-QD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4-V1.0/README_EN.md"><strong>X99-QD4 V1.0</strong> (<code>H81X9903</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-qd4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4-V3.0/README_EN.md"><strong>X99-QD4 V3.0</strong> (<code>H81X9903</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V3.0/X99-QD4-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README_EN.md"><strong>X99-F8 V5.0</strong> (<code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8-v5-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-V2.0/README_EN.md"><strong>X99-F8D V2.0 Dual-Socket</strong> (<code>F8DV27 / X9F8D006</code> · dual-socket sync + ported <code>F8DV311</code> native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md"><strong>X99-F8D PLUS V1.3 Dual-Socket</strong> (<code>X9F8P009</code> · dual-socket sync, never cross-flash F8D V2/V3)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README_EN.md"><strong>X99-CD4 GAMING V1.0</strong> (<code>X9CD4002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd4-gaming/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD3-GAMING/README_EN.md"><strong>X99-CD3 GAMING V1.0</strong> (<code>X9CDG002</code> · DDR3 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-CD3-GAMING/Huananzhi-X99-CD3-GAMING-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd3-gaming/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-4MT-PLUS-V1.0/README_EN.md"><strong>X99-4MT PLUS V1.0</strong> (<code>X94TP001</code> · C612 Server PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94TP/Huananzhi-X99-4MT-PLUS-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-4mt-plus-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-4MF/README_EN.md"><strong>X99-4MF V1.0</strong> (<code>X94MF005</code> · DDR4 · 8-Series PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94MF/Huananzhi-X99-4MF-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-4mf/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V1.0/README_EN.md"><strong>X99-TF V1.0</strong> (<code>G3X99016</code> · 2021-10-01 · ported native ReBAR + fixed <code>FIT</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.2/README_EN.md"><strong>X99-F8D PLUS V1.2 Dual-Socket</strong> (<code>X9F8P003</code> · DDR4 · <code>F8dp12MpAll</code> + ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/F8DPV12/Huananzhi-X99-F8D-PLUS-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8D-V2.4/README_EN.md"><strong>X99-T8D V2.4 Dual-Socket</strong> (<code>X9T8D003</code> · DDR3 · <code>T8d24MpAll</code> + ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8DV24/Huananzhi-X99-T8D-V2.4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8d-v2-4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V7.0/README_EN.md"><strong>X99-T8 V7.0</strong> (<code>HN368206</code> · DDR3 · official stock · incl. English <code>T8V70EN</code> · v5.6)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v7-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V7.0/README_EN.md"><strong>X99-TF V7.0</strong> (<code>HN368206</code> · 2026-09-11)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JGINYUE (24)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README_EN.md"><strong>X99M-PLUS D4 V4.1</strong> (<code>X9MP2009</code> · same-source ReBAR · compatible w/ <code>X99M PRO D3</code> &amp; <code>2022-06-15</code> D3 V4.1/V4.2)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v4-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README_EN.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v5-x/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README_EN.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong> (<code>X9MP2004</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README_EN.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong> (<code>X9MP2009</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README_EN.md"><strong>X99-8D3 / 2.5G</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d3-2-5g/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong> (D4 compatible)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-ti-d3-plus-ti-d4-plus/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md"><strong>X99 TITANIUM D4 ATX V1.21 / V1.01</strong> (<code>X99H8816</code> · 2023-12-06 native ReBAR stock base)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-titanium-d4-v1-21/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-9D3/README_EN.md"><strong>X99-9D3 V1.0</strong> (<code>X99D3003</code> · DDR3 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-9D3/Jingyue-X99-9D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TITANIUM-D3-V1.21/README_EN.md"><strong>X99 TITANIUM D3 ATX V1.21</strong> (<code>X99H8816</code> · DDR3)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3/README_EN.md"><strong>X99M GAMING D3 V1.0</strong> (<code>X9MPS004</code> · DDR3 · C612 SPS · <code>v5.6</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-GAMING-D3/Jingyue-X99M-GAMING-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README_EN.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d3-argb/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4-ARGB/README_EN.md"><strong>X99M GAMING D4/ARGB V3.1</strong> (<code>X9MPA005</code> · DDR4 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README_EN.md"><strong>X99M GAMING D4</strong> (<code>X9MPA002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README_EN.md"><strong>X99M-H D3</strong> (<code>X99H8816</code> · relocated native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-h-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V5.1/README_EN.md"><strong>X99M-PLUS D3 V5.1</strong> (<code>X9MP2014</code> · DDR3 separate pkg · no S3)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3V5/Jingyue-X99M-PLUS-D3-V5.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v5-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-ARGB/README_EN.md"><strong>X99M-PLUS D3 ARGB</strong> (<code>X9MP2016</code> · DDR3 · <code>V5.31</code> · no S3)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3A/Jingyue-X99M-PLUS-D3-ARGB-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-argb/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-V1.0/README_EN.md"><strong>X99M-PLUS V1.0</strong> (<code>X9MPS002</code> · C612 Server PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPV10/Jingyue-X99M-PLUS-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99I-SERVER/README_EN.md"><strong>X99I-SERVER</strong> (<code>X990A006</code> · 8-series · transplanted ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99I-SERVER/Jingyue-X99I-SERVER-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99i-server/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-D-D3/README_EN.md"><strong>X99M-D D3 V1.0</strong> (<code>X99VG002</code> · DDR3 · 8-series)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-D-D3/Jingyue-X99M-D-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-d-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-GAMING9/README_EN.md"><strong>X99 GAMING9 ATX V2.0</strong> (<code>X9GM9001</code> · DDR3/DDR4 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-GAMING9/Jingyue-X99-GAMING9-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-GAMING8-D3/README_EN.md"><strong>X99 GAMING8 D3</strong> (<code>KLX99107</code> · DDR3 · 8-series ME 9.1)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-GAMING8-D3/Jingyue-X99-GAMING8-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-G-D3-ARGB-V2.2/README_EN.md"><strong>X99M-G D3/ARGB V2.2</strong> (<code>X9MG3006</code> · DDR3 · <code>NCT5532D</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-G-D3-ARGB-V2.2/Jingyue-X99M-G-D3-ARGB-V2.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md"><strong>X99M-G D4/ARGB V2.3</strong> (<code>X99MG007</code> · DDR4 · <code>NCT5532D</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-G-D4-ARGB-V2.3/Jingyue-X99M-G-D4-ARGB-V2.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D4-2.5G-V1.41/README_EN.md"><strong>X99-8D4/2.5G Dual-Socket V1.41</strong> (<code>J9984402</code> · Dual DDR4 · <code>Jy8d4MpAll</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JY8D4/Jingyue-X99-8D4-2.5G-V1.41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d4-2-5g-v1-41/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### ANGXUN (16)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Angxun-X99-XD3/README_EN.md"><strong>X99-XD3 V2.11 / V2.2</strong> (<code>X9XD3003</code> / <code>X9XD3004</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-XD4/README_EN.md"><strong>X99-XD4 V2.0</strong> (<code>X9XD4001</code> · native ReBAR stock base)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-XD4-V2.12/README_EN.md"><strong>X99-XD4 V2.12</strong> (<code>X9XD4006</code> · 2026-06-05 · DDR4 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-XD4-V2.12/Angxun-X99-XD4-V2.12-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd4-v2-12/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3/README_EN.md"><strong>X99-2D3</strong> (V1.02 · <code>X92D3006</code> · DDR3 · Dual C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-2d3-v1-02/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.0/README_EN.md"><strong>X99-2D3 V1.0</strong> (Early · <code>X92D3002</code> · DDR3 · Dual C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README_EN.md"><strong>X99-DD31 V1.1</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd31-v1-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README_EN.md"><strong>X99-DD41 V1.0</strong> (Dual-Socket / <code>X9D41005</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Not hardware-validated</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd41-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README_EN.md"><strong>X99-P8D3</strong> (<code>V2.2</code> / <code>XP8D3005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested (POST only)</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p8d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V5.23/README_EN.md"><strong>X99-P3 V5.23</strong> (<code>X99P3005</code>, DDR3 / C612/SPS only, no V1.x/V9.x)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V1.6/README_EN.md"><strong>X99-P3 V1.6</strong> (<code>X99P3010</code>, DDR3 / 8-series PCH ME 9.1, no V5.23/V9.x)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V9.01/README_EN.md"><strong>X99-P3 V9.01</strong> (<code>X99P3002</code>, DDR3 / 8-series PCH ME 9.1, no V5.23/V1.x)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/X99-P3-V9.01-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README_EN.md"><strong>X99M-DM3 V3.2</strong> (<code>X9DM3008</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99m-dm3-v3-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-A3-V1.2/README_EN.md"><strong>X99-A3 V1.2</strong> (<code>X99A3004</code> · 2024-03-14 · native ReBAR + dual-gate <code>0x03F0</code> ungrey)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-a3-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS4-V1.6/README_EN.md"><strong>X99-DS4 V1.6</strong> (<code>X9DS4006</code> · DDR4)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS4/Angxun-X99-DS4-V1.6-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds4-v1-6/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS3-V4.0/README_EN.md"><strong>X99-DS3 V4.0</strong> (<code>X9DS3009</code> · 2026-06-30 · DDR3)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS3/Angxun-X99-DS3-V4.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds3-v4-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-QD3-V2.0/README_EN.md"><strong>X99-QD3 V2.0</strong> (<code>X9QD3003</code> · 2026-10-13 · DDR3 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-QD3-V2.0/Angxun-X99-QD3-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### KOENAO (20)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Koenao-X99-Turbo-V1.31/README_EN.md"><strong>X99-Turbo V1.31</strong> (<code>X99H8816</code> · <code>ME 9.1.30</code> · <code>IT8772E</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TB131/Koenao-X99-Turbo-V1.31-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-turbo-v1-31/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D4M4-V1.11/README_EN.md"><strong>ZX-X99D4M4 V1.11</strong> (<code>X99M4003</code> · <code>ME 9.1.37</code> · <code>NCT5532D</code> · <code>v5.6</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99D4M4/README_EN.md"><strong>X99D4M4</strong> (<code>ZX-X99D4M4 V1.13</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99d4m4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V1.23/README_EN.md"><strong>X99-EV3 V1.23</strong> (<code>ZX-99EV3 V1.23</code> · cross-flashed <code>X99-TF / GHX99014</code> base · ReBarDxe)</a></td>
      <td>ReBarDxe + tool</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v1-23/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README_EN.md"><strong>X99-EV3</strong> (<code>ZX-99EV3 V1.51</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V2.0/README_EN.md"><strong>X99-EV3 V2.0</strong> (<code>ZX-99EV3 V2.0 / 99EV3408</code> · stock native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README_EN.md"><strong>X99-D3M4</strong> (<code>X99M4005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-d3m4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0/README_EN.md"><strong>ZX-X99D3 V2.0</strong> (<code>JX9D3205</code> · 2026-09-17 stock · native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0-X99D3201/README_EN.md"><strong>ZX-X99D3 V2.0 (X99D3201)</strong> (2025-10-13 stock · native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0-x99d3201/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.5/README_EN.md"><strong>ZX-X99D3 V1.5</strong> (<code>KLX99117</code> · 8MB BIOS only · stock native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V1.5/Koenao-ZX-X99D3-V1.5-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-5/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-KLX99114/README_EN.md"><strong>ZX99 V1.31 (ZX99_V1.31)</strong> (<code>KLX99114</code> · DDR3 · C610/X99 · 8MB pure BIOS · native ReBAR + <code>0x0081</code> · <code>v5.6</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99114/Koenao-X99-KLX99114-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-KLX99115/README_EN.md"><strong>X99 (KLX99115)</strong> (<code>KLX99115</code> · 16MB · Koenao-family TBD PCB · native ReBAR + <code>0x0081</code> + FIT fix)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99115/Koenao-X99-KLX99115-flash-kit.zip">Flash Kit</a></td>
      <td>—</td>
    </tr>
    <tr>
      <td><a href="Koenao-X99E3-V1.4/README_EN.md"><strong>X99E3 V1.4 / X99E V1.3</strong> (<code>X99P3003</code> · DDR3 · 16MB · same-base · native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99E3-V1.4/Koenao-X99E3-V1.4-flash-kit.zip">Flash Kit</a></td>
      <td>—</td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-DU99D4-V1.41/README_EN.md"><strong>ZX-DU99D4 V1.41</strong> (<code>DU994400</code> · Dual DDR4 · C612 SPS · native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-DU99D4-V1.41/Koenao-ZX-DU99D4-V1.41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3T-V1.01/README_EN.md"><strong>ZX-X99D3T V1.01</strong> (<code>X993T001</code> · DDR3 · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3T101/Koenao-ZX-X99D3T-V1.01-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3t-v1-01/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.2/README_EN.md"><strong>ZX-X99D3 V1.2</strong> (<code>KLX99109</code> · 8MB BIOS only · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3V12/Koenao-ZX-X99D3-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99Z-V102/README_EN.md"><strong>X99Z V102</strong> (<code>C612RD23</code> · Koenao/<code>MACHINIST</code> · <code>ME 9.1.37</code> · ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99Z-V102/Koenao-X99Z-V102-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/58">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99Z-V102-C612RD25/README_EN.md"><strong>X99Z V102 (C612RD25)</strong> (<code>2023-07-14</code> · <code>ME 9.1.37</code> · ported native ReBAR · no <code>RD24R</code> cross-flash)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99Z-V102-C612RD25/Koenao-X99Z-V102-C612RD25-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99z-v102-c612rd25/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-D3M-V1.2/README_EN.md"><strong>ZX-D3M V1.2</strong> (<code>99D3M005</code> · DDR3 · 8-series · 8M cross-flash w/ <code>V1.21</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-D3M-V1.2/Koenao-ZX-D3M-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-d3m-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3M-V1.21/README_EN.md"><strong>ZX-X99D3M V1.21</strong> (<code>99D3M006</code> · DDR3 · 8MB only · cross-flash w/ <code>V1.2</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3M-V1.21/Koenao-ZX-X99D3M-V1.21-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3m-v1-21/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JINGSHA (4)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingsha-X99-8D3/README_EN.md"><strong>X99-8D3</strong> (Single-Socket 8-DIMM DDR3 / <code>X99 V1.0Y</code> / <code>KLX99017</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-8d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README_EN.md"><strong>X99-D8I+ / X99-D8I</strong> (<code>X99-D007</code> · shared base · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-d8i-plus/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README_EN.md"><strong>X99 V1.0</strong> (<code>KLX99018</code> · same-source ReBAR + <code>Js8d3MpAll</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99SE-D3/README_EN.md"><strong>X99SE_D3 V1.0</strong> (DDR3 / <code>ME 9.1.40</code> / <code>X94TP001</code> · no 4MT PLUS cross-flash)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99se-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### HSGM (5)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="HSGM-X99-PF7/README_EN.md"><strong>X99-PF7</strong> (NATIVE build, same-source ReBAR)</a></td>
      <td>Native (no tool) / ReBarDxe</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-pf7/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-YF3/README_EN.md"><strong>X99-YF3</strong> (<code>G3X99911</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-yf3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-PF4/README_EN.md"><strong>X99-PF4</strong> (<code>G3X99911</code> · CR 3T fix + same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-PF4/HSGM-X99-PF4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/68">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-S680/README_EN.md"><strong>X99-S680</strong> (<code>FLX99011</code> · DDR3 · ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSS680/HSGM-X99-S680-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-s680/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-CF4/README_EN.md"><strong>X99-CF4</strong> (<code>G3X99907</code> · DDR4 · ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-CF4/HSGM-X99-CF4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### KINGBOX (2)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D4/README_EN.md"><strong>X99 Ultra D4</strong> (<code>X9UD4001</code> · 8MB BIOS Region only)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-ultra-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D3/README_EN.md"><strong>X99Ultra-D3</strong> (<code>X9UD3001</code> · 8MB BIOS Region only, compatible with <code>X99Ultra-V2.0-D3</code>; community cross-flash fixes <code>SYSFAN</code> &amp; EFI Shell on KOENAO <code>ZX-D3M V1.2/V1.21</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### SOYO (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Soyo-X99E-D3/README_EN.md"><strong>SY-X99E-D3</strong> (<code>X9P31003</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/soyo-x99e-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### MACHINIST (6)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Juxieshi-X99-K9/README_EN.md"><strong>X99-K9 D4</strong> (<code>X9XK9008</code> / <code>V5.2</code> · FIT pointer fix)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ BIOS setup reached, features unverified</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README_EN.md"><strong>F-X9D-D4</strong> (<code>FX9D1001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-f-x9d-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-K9-D3/README_EN.md"><strong>X99-K9-D3 V1.0</strong> (<code>X9XK9007</code> · C612 · shares base w/ K9 D4 V5.1)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXK9D3/Juxieshi-X99-K9-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-V9S/README_EN.md"><strong>X99-V9S</strong> (<code>G796K010</code> · DDR4 · <code>2025-09-05</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXV9S/Juxieshi-X99-V9S-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-v9s/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-V9S-MV872000/README_EN.md"><strong>X99-V9S</strong> (<code>MV872000</code> · DDR4 · <code>2026-07-08</code> · v5.6)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-V9S-MV872000/Juxieshi-X99-V9S-MV872000-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-MR9D-PLUS-V2.1/README_EN.md"><strong>X99-MR9D PLUS V2.1</strong> (<code>X9D48002</code> · ALC897 · transplanted ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-MR9D-PLUS-V2.1/Juxieshi-X99-MR9D-PLUS-V2.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-mr9d-plus-v2-1/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### aigo (4)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Aigo-X99-D3MAX/README_EN.md"><strong>X99-D3MAX</strong> (<code>X9MD3001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99-d3max/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99L-D3/README_EN.md"><strong>X99L D3 V1.0</strong> (<code>AGX99111</code> · DDR3 · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99L-D3/Aigo-X99L-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99l-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99M-D4-MAX-V1.0/README_EN.md"><strong>X99M D4 MAX V1.0</strong> (<code>X9MDM001</code> · DDR4 · C612)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99M-D4-MAX-V1.0/Aigo-X99M-D4-MAX-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99m-d4-max-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99M-D3/README_EN.md"><strong>X99M D3</strong> (<code>A99M4301</code> · DDR3 · <code>ME 9.1.37</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99M-D3/Aigo-X99M-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99m-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### YINGJIE (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Yingjie-ZX-X99D3M-V2.1/README_EN.md"><strong>ZX-X99D3M V2.1</strong> (<code>9D3MR202</code> · 2026-01-29 · native ReBAR · never cross-flash with Koenao <code>X99D3201</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/yingjie-zx-x99d3m-v2-1/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### TG (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="TG-X99G581/README_EN.md"><strong>TG-X99G581 / X99H671 DDR3</strong> (<code>X99H8816</code> · H6.1/H81 · same-base · never cross-flash with JGINYUE same FID)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TG-X99G581/TG-X99G581-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/tg-x99g581/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### EVGA (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="EVGA-X99-FTW-K/README_EN.md"><strong>X99 FTW K</strong> (<code>151-BE-E097</code> · BIOS 2.08 · stock PciBus retained · no <code>$SPF</code>)</a></td>
      <td>Stock retained</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/EVGA-X99-FTW-K/EVGA-X99-FTW-K-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/evga-x99-ftw-k/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### ASRock (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="ASRock-X99-Extreme3/README_EN.md"><strong>X99 Extreme3</strong> (<code>A1219</code> · BIOS 3.70 · 14MB layout · programmer-only · stock UI)</a></td>
      <td>ReBarDxe (tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="ASRock-X99-Extreme3/README_EN.md">Details</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/72">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### Gigabyte (1 Board)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Gigabyte-GA-X99-UD4-V1.0/README_EN.md"><strong>GA-X99-UD4 (rev. 1.0)</strong> (<code>8A07AG07</code> · BIOS F22 · 14MB layout · programmer-only · stock UI)</a></td>
      <td>ReBarDxe (tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="Gigabyte-GA-X99-UD4-V1.0/README_EN.md">Details</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### Supermicro (1 Board)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Supermicro-X10DRi/README_EN.md"><strong>X10DRi</strong> (<code>00728007</code> · dual-socket · BIOS 3.4a · programmer-only · v5.6)</a></td>
      <td>ReBarDxe (tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="Supermicro-X10DRi/README_EN.md">Details</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### PASN (2 Boards)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="PASN-X99-I9T-V1.3/README_EN.md"><strong>X99-I9T V1.3</strong> (Classic UI · <code>X9I9T006</code> · single-socket · <code>NCT6792D</code> · v5.6)</a></td>
      <td>ReBarDxe (tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3/PASN-X99-I9T-V1.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="PASN-X99-I9T-V1.3-GUI/README_EN.md"><strong>X99-I9T V1.3</strong> (GUI · <code>X99104</code> · DDR4 · <code>NCT6792D</code> · v5.6)</a></td>
      <td>ReBarDxe (tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3-GUI/PASN-X99-I9T-V1.3-GUI-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">Check-in</a></td>
    </tr>
  </tbody>
</table>


> **Test status legend**: `Hardware-verified` = flashed and validated by the author on real hardware; `Community-tested` = confirmed by Bilibili / community members on real hardware; `Untested` = no hardware feedback yet.  
> 📢 **Community Check-in Welcome**: If you flashed any `⚠️ Untested` (or other) build on real hardware, please report your CPU/RAM/GPU setup and results (boot, turbo, undervolt, ReBAR) on the **[Check-in Wall](https://snow930.github.io/community/#untested-boards-title)** or **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** so we can mark it as `✅ Community-tested`!

<details>
<summary>🔍 Expand: Detailed base images, microcode, direct image links, and tuning notes</summary>

**⭐ Huananzhi-X99-TF-V3.0** (`V3.0`) — [`Huananzhi-X99-TF-V3.0/`](Huananzhi-X99-TF-V3.0/README_EN.md), images `TFZH_V30.ROM` / `TFZH_V30_8M.bin`
- The HUANANZHI X99-TF V3.0 build (`$FID=G3X99916`) is verified only on TF V3.0 / V1.1. For V1.0 / V2.0, check the stock BIOS batch and `$FID`. `G3X99016` has a [separate V1.0 package](Huananzhi-X99-TF-V1.0/README_EN.md). **Never flash this build on TF V6.0 (`HN368001`) or TF V7.0 (`HN368206`).**
- Download: [8MB image][V30-8M] · [16MB image][V30-16M] · [Flash Kit][V30-KIT]
- Base: `TFV30JX.bin` + `PciBus` transplanted from stock `TFV60`; E5 v4 microcode kept at `0x0B000038`
- ReBAR: native engine, active at boot; dedicated toggle under `Advanced → PCI Subsystem Settings`, no `ReBarState.exe`
- Highlights: keeps V3.0's UNDI LAN / NVMe / NCT5532D fan-and-temperature stack, upgraded to **SnowMod v5.5** (`A134C001` v5.5 + `A134S3Pei` v5.5, `ocBins == 7` `MSR 0x150` takeover, `MSR 0x601 <= 2040` clamp, 56 B `SmOcSnap` runtime snapshot, sweet-spot defaults `C0/C1` / `1.2x/1.4x` TDP + `56s Tau` / `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `[-]` default prefix, `PpmInitialize` 3-site bypass, `Form 0x3C0`/`CPU C State` unlocked), and syncs V6.0's PCIe L1/ASPM and memory stability defaults

**Huananzhi-X99-TF-V6.0** — [`Huananzhi-X99-TF-V6.0/`](Huananzhi-X99-TF-V6.0/README_EN.md), images `TFZH_V60.ROM` / `TFZH_V60_8M.bin`
- Board: HUANANZHI X99-TF V6.0 (`$FID = HN368001`, 2026-04-17, Intel C612, 16 MB SPI Flash; **hardware design differs from X99-TF V1/V2/V3 — never cross-flash**)
- Download: [8MB image][TF60-8M] · [16MB image][TF60-16M] · [Flash Kit][TF60-KIT] (✅ community-tested)
- Base: stock `TFV60.bin` (2026-04-17); `0x306F2` removed with `FIT` updated (`MPDT` preserved), E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (`Setup[0x42]` / `Setup[0x43]`, no tool); the sweet-spot build also sets `Storage / Video / Other PCI OpROM = UEFI`, while `_DEF` restores `CSM Enabled` / `Legacy OpROM` / `Above 4G+ReBAR Disabled`
- Highlights: `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + `MSR 0x610`/PCU CSR `0x0A0040E8/EC` sync, stock `PpmInitialize` kept as on `T8-V6.0`, ⚠️ RAPL override protection pending hardware validation) + hidden OC/Memory menus unlocked + `SnowMod-X99BIOS` branding (`SnowModBrandDxe` `SnowMod-TF-V60` + `AMITSE` banners, stock `DAF4BF89` byte-for-byte) + SimSun 16px bilingual UI (0 missing glyphs)

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README_EN.md), images `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V6.0 Motherboard
- Download: [8MB image][T8-8M] · [16MB image][T8-16M] · [Flash Kit][T8-KIT] (✅ community-tested)
- Base: stock `T8V60.bin` (2026-04-17); E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: X99-T8 V6.0 specific kit, ships the updated `fparts.txt`, keeps stock `X99-T8` DMI, `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched), hidden OC/Memory menus unhidden

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README_EN.md), images `AD3ZH.ROM` / `AD3ZH_8M.bin`
- Board: HUANANZHI X99-AD3 (10-phase VRM, V1/V2/V4.4) Motherboard
- Download: [8MB image][AD3-8M] · [16MB image][AD3-16M] · [Flash Kit][AD3-KIT] (✅ community-tested: OC/turbo, native ReBAR & memory timing override verified)
- Base: stock `AD3V44.bin` (2023-03-01, `$FID = X9AD3008`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `AD3V44.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CB`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README_EN.md), images `XD3ZH.ROM` / `XD3ZH_8M.bin` (plus stock-defaults companion `XD3ZH_DEF.ROM` / `XD3ZH_DEF_8M.bin`)
- Board: ANGXUN X99-XD3 V2.11 / V2.2 Motherboard (single-socket DDR3, C612 SPS; compatible with `$FID = X9XD3003 / X9XD3004`)
- Download: [8MB image][XD3-8M] · [16MB image][XD3-16M] · [Flash Kit][XD3-KIT]
- Base: localized `X9XD3003_ZH_16M.bin` (V2.11, `2026-05-07`); `0x306F2 rev 0x3D` removed with `FIT`/`MPDT` preserved, E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: `FV_MAIN` zero-move in-place `PAD (0xF0)` rebuild (`moved_unchanged = 0`) + `SnowMod v5.6 RC9` (`A134C001 v5.6 RC9` + `A134S3Pei v5.6`, `IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt, `OC_LOCK` safety & SVID `CC=0x07` single-shot auto warm reset guard) + 3-site `PpmInitialize` patch + adaptive `SnowModGopLogoDxe` v2 minimal logo + native ReBAR + hidden OC/Memory/PP0 current-limit menus unlocked

**Angxun-X99-2D3** — [`Angxun-X99-2D3/`](Angxun-X99-2D3/README_EN.md), images `2D3ZH.ROM` / `2D3ZH_8M.bin`
- Board: ANGXUN X99-2D3 V1.02 Dual-Socket Motherboard (latest clean factory base)
- Download: [8MB image][2D3-8M] · [16MB image][2D3-16M] · [Flash Kit][2D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X92D3006.bin` (V1.02 TPM, 2026-07-08, C612 / `SPS 3.1.3.72`); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + `A134C001` v5.1 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, 3-site `PpmInitialize` patch) + `2D3MpAll` dual-socket sync + hidden OC/Memory menus unhidden

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README_EN.md), images `DD31ZH.ROM` / `DD31ZH_8M.bin`
- Board: ANGXUN X99-DD31 V1.1 Dual-Socket Motherboard
- Download: [8MB image][DD31-8M] · [16MB image][DD31-16M] · [Flash Kit][DD31-KIT]
- Base: stock `X9D31005.bin` (V1.1, 2026-01-23); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + primary image keeps community-tested classic `A134C001` & `Dd31MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; community dual E5-2696 v3 with 3 cores disabled & -70 mV verified at all-core ~3.6 GHz on both sockets in Proxmox VE) + hidden OC/Memory menus unhidden; optional `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin` (`A134C001` v5 + `Dd31MpAll_v5` 3-rail IA/CLR/SA undervolt & dual-socket PCU CSR, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README_EN.md), images `DD41ZH.ROM` / `DD41ZH_8M.bin`
- Board: ANGXUN X99-DD41 V1.0 Dual-Socket Motherboard (`$FID = X9D41005`)
- Download: [8MB image][DD41-8M] · [16MB image][DD41-16M] · [Flash Kit][DD41-KIT] (⚠️ not yet hardware-validated)
- Base: stock `X9D41005.bin` (V1.0, 2024-06-02); `0x306F2 rev 0x3D` removed with forward-compaction and `FIT` update (`MPDT` preserved); E5 v4 microcode kept at `0x0B000038`
- ReBAR: same-source port of the ANGXUN X99-DD31 native `PciBus` (`GetPolicy` relocated for `Setup` `0x7E→0x7D` plus 33 field offsets shifted by `-1`; ReBAR bound to `Above 4G Decoding` — no separate ReBAR item in the menu is by design, no `ReBarState.exe` needed)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 & `Dd41MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; IA/CLR/SA three-rail `[-]` offsets 5–110 mV + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC/Memory menus unhidden + four-way default sync

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README_EN.md), images `PF7ZH.ROM` / `PF7ZH_8M.bin` (`ReBarDxe`) & `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin` (native `PciBus`)
- Board: HSGM X99-PF7 Motherboard
- Download: [8MB image][PF7-8M] · [16MB image][PF7-16M] · [Flash Kit][PF7-KIT]
- Base: localized `火神革命X99_PF7_ZH_16M.rom` (2021-06-28); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `PF7ZH_NATIVE` transplants same-source native `PciBus` bound to `Above 4G` (no `ReBarState.exe`, ⚠️ untested on real hardware); `PF7ZH` retains `ReBarDxe` + `ReBarState.exe` (re-run after clearing CMOS)
- Highlights: TF V3.0-style mod set (primary images keep community-tested classic `A134C001` `IntelSetup=0x17CB` with IA/CLR undervolt + dual ReBAR options); optional `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**HSGM-X99-YF3** — [`HSGM-X99-YF3/`](HSGM-X99-YF3/README_EN.md), images `YF3ZH.ROM` / `YF3ZH_8M.bin`
- Board: HSGM X99-YF3 Motherboard (`$FID = G3X99911`)
- Download: [8MB image][YF3-8M] · [16MB image][YF3-16M] · [Flash Kit][YF3-KIT] (✅ Community-tested: thanks to QQ group member **小手不要抖** — `E5-2696 v3` turbo & `1N` timing verified)
- Base: stock English 16MB `X99YF3.bin` (2021-06-28, SMBIOS `HSGM / X99`); cleaned live-dumped dirty NVRAM, removed `0x306F2` with `FIT`/`MPDT` preserved, E5 v4 kept at `0x0B000038`
- ReBAR: same-source native `PciBus` ported from `G3X99911` (`HSGM-X99-PF7 NATIVE`) bound to `Above 4G Decoding` (`Setup+0x1E`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (900 glyphs) + `A134C001` v5.1 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches + `A134S3Pei` S3 resume) + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + `Form 0x0081` inserted with 2,112 `$SPF` offsets shifted + 4-way default sync (incl. `_DEF` variant) + SnowMod banners & SMBIOS branding

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README_EN.md), images `X99MZH.ROM` / `X99MZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V5.X Motherboard
- Download: [8MB image][X99M-8M] · [16MB image][X99M-16M] · [Flash Kit][X99M-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-06-14 package (`$FID = X9MP2014`, microcode/FIT cleanup synced from `JX_BIOS.bin`); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed -30 mV driver + hidden OC/Memory menus unhidden + ASPM/L1 disabled by default

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README_EN.md), images `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V3.1 / V4.0 Motherboard (`$FID = X9MP2004`)
- Download: [8MB image][X99MD3-V40-8M] · [16MB image][X99MD3-V40-16M] · [Flash Kit][X99MD3-V40-KIT] (✅ community-tested)
- Base: stock `X9D33104.bin` (2022-02-23, `$FID = X9MP2004`, SMBIOS `V3.1`); fixed stale `FIT[3..4]` pointers while preserving `MPDT` and E5 v4 `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (918 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, replacing `XFModE5-30Dxe`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + unlocked hidden OC & `0x0081` memory timings (`$SPF` `+15` shifted) + 4-store defaults synced

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README_EN.md), images `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V4.1/V4.2 Motherboard
- Download: [8MB image][X99MD3-8M] · [16MB image][X99MD3-16M] · [Flash Kit][X99MD3-KIT] (✅ community-tested: V4.2 verified out-of-the-box native ReBAR)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-07-03 package (`$FID = X9MP2009`, SMBIOS `V4.2`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `JGINYUE_X99M.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image upgraded to `A134C001 v5.6` (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README_EN.md), images `8D3ZH.ROM` / `8D3ZH_8M.bin`
- Board: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard
- Download: [8MB image][8D3-8M] · [16MB image][8D3-16M] · [Flash Kit][8D3-KIT] (✅ community-tested)
- Base: stock `J9984301.bin` (2024-09-20); `0x306F2` microcode removed with FIT updated, E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 & `J8d3MpAll` v5 dual-socket dynamic turbo/undervolt (`IntelSetup=0x17C5`, 3-rail IA/CLR/SA `[-]` undervolt + dual-socket PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory menus unhidden

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md), images `TID3ZH.ROM` / `TID3ZH_8M.bin`
- Board: JGINYUE X99-TI D3 PLUS Motherboard (compatible with X99-TI D4 PLUS: the D4 PLUS can flash this D3 PLUS build and run normally)
- Download: [8MB image][TID3-8M] · [16MB image][TID3-16M] · [Flash Kit][TID3-KIT] (✅ community-tested: verified on TI D3 PLUS; community also reports TI D4 PLUS boots normally with this build)
- Base: stock `J99TI302.bin` (2025-08-14, with Secure Boot); `0x306F2 rev 0x43` microcode & `FIT[5]` cleaned, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CA`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README_EN.md), images `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- Board: JGINYUE X99M GAMING D3/ARGB Motherboard (`X9MPS007` / `V3.1`)
- Download: [8MB image][MGD3-8M] · [16MB image][MGD3-16M] · [Flash Kit][MGD3-KIT] (✅ community-tested)
- Base: stock `X9MPS007.bin` (2026-03-18, `V3.1`); `0x306F2 rev 0x3D` microcode removed with `FIT` updated (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarDxe` or `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed `Ser8989_DXETurboHack` + unlocked `OverClocking Feature`/`XE Ratio Limit` + 4-store defaults synced

**Koenao-ZX-X99D4M4-V1.11** — [`Koenao-ZX-X99D4M4-V1.11/`](Koenao-ZX-X99D4M4-V1.11/README_EN.md), images `D4M411ZH.ROM` / `D4M411ZH_8M.bin` (`SnowMod-D4M411-v5.6`)
- Board: KOENAO ZX-X99D4M4 V1.11 (`$FID = X99M4003` / `2023-09-05`, DDR4, desktop 8-series PCH / `ME 9.1.37.1002`, `NCT5532D`; do NOT cross-flash with `V1.13 / X99M4004`)
- Download: [8MB image][D4M411-8M] · [16MB image][D4M411-16M] · [Flash Kit][D4M411-KIT] (⚠️ untested on real hardware)
- Base: programmer dump `ZX-X99D4M4-V1.11-X99M4003.bin` (`2023-09-05`); `0x306F2 rev 0x43` microcode removed (`MPDT` &amp; `FIT` preserved), E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out of the box (dual switches `Above 4G` / `Re-Size BAR`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (896 glyphs, 0 missing) + `A134C001` v5.6 (`D4m411A134D`) + `A134S3Pei` v5.6 + untouched stock `PpmInitialize` (prevents D4M4 reboot loops) + unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` & `Form 0x0081` memory timings (`$SPF` 2,111 pointers shifted `+15`) + 4-store sync (incl. active `FV[1]` `attr=0x88` tails) + `SnowModBrandDxe` + `SnowModGopLogoDxe`

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README_EN.md), images `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- Board: KOENAO X99D4M4 (`ZX-X99D4M4 V1.13` / `X99M4004`) Motherboard
- Download: [8MB image][D4M4-8M] · [16MB image][D4M4-16M] · [Flash Kit][D4M4-KIT] (✅ community-tested)
- Base: stock `X99D4M4.ROM` (2023-10-30); `0x306F2 rev 0x43` microcode removed, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` **v5.6** + `A134S3Pei` v5.6 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, fixes `OC_LOCK` `#GP(0)` no-POST on E5-1650 v3 / unlocked CPUs, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Koenao-X99-EV3-V1.23** — [`Koenao-X99-EV3-V1.23/`](Koenao-X99-EV3-V1.23/README_EN.md), images `EV3V123ZH.ROM` / `EV3V123ZH_8M.bin` (`SnowMod-EV3-V123-v5.3`)
- Board: KOENAO / PlexHD X99-EV3 (`ZX-99EV3 V1.23` / `GHX99014`) Motherboard
- Download: [8MB image][EV3V123-8M] · [16MB image][EV3V123-16M] · [Flash Kit][EV3V123-KIT] (⚠️ untested on real hardware)
- Base: real-machine backup `ZX-99EV3_V1.23.bin` (actually `HUANANZHI X99-TF` / `$FID: GHX99014`, `2019-10-28`, ME `9.1.37.1002` — not an official KOENAO factory ROM); `0x306F2 rev 0x3D` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: `v5.3` continues the `v5.2` compatibility scheme, keeping the stock `PciBus` (fixing the POST `02` hang from cross-generational transplant) and injecting `ReBarDxe`; Sweet-Spot enables `Above 4G` and disables `CSM` by default — run `ReBarState.exe` as Admin (enter `32`) in Windows to activate Resizable BAR
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (901 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` (`v5.2` fixes missing `IntelRCSetup` tab; `0x0081` memory timings already open in stock) + `v5.3` unlocks `XE Ratio Limit` 1–24 cores, `CPU - Advanced Power Management Tuning` (`PP0_CURT_CFG_CTRL_MSR`), `CPU C/T State Control`, `CPU Thermal Management`, `Uncore (SA Voltage)`, `SVID/FIVR`, `TJ-Max offset`, and defaults `Power Technology = Custom` + 4-store defaults synced (with `EV3V123ZH_DEF*` stock-default companion)

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README_EN.md), images `EV3ZH.ROM` / `EV3ZH_8M.bin`
- Board: KOENAO / PlexHD X99-EV3 (`ZX-99EV3 V1.51` / `A9EV3403`) Motherboard
- Download: [8MB image][EV3-8M] · [16MB image][EV3-16M] · [Flash Kit][EV3-KIT] (✅ community-tested)
- Base: stock `ZX-99EV3_V1.51.rom` (2023-03-31); `0x306F2 rev 0x43` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: native `PciBus` transplanted from `TF_V3.0` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `ZX-99EV3_V1.51.rom` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README_EN.md), images `BD3ZH.ROM` / `BD3ZH_8M.bin`
- Board: HUANANZHI X99-BD3 (`V1.35` / `X9BD3011`) Motherboard
- Download: [8MB image][BD3-8M] · [16MB image][BD3-16M] · [Flash Kit][BD3-KIT] (✅ community-tested)
- Base: stock `X9BD3011.bin` (2023-11-18); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (915 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked & 4-store defaults synced

**Huananzhi-X99-QD4-V1.0** — [`Huananzhi-X99-QD4-V1.0/`](Huananzhi-X99-QD4-V1.0/README_EN.md), images `QD4ZH.ROM` / `QD4ZH_8M.bin` (`SnowMod-QD4-v5.5`, ✅ Community Tested)
- Board: HUANANZHI X99-QD4 V1.0 (`H81X9903`) Motherboard
- Download: [8MB image][QD4-8M] · [16MB image][QD4-16M] · [Flash Kit][QD4-KIT] (✅ community-verified on `E5-2660 v3` with full turbo & native ReBAR)
- Base: stock `QD4V10.bin` from vendor `X99-QD4V1.022-10-10.rar` (2022-10-10); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: same-source native `PciBus` transplanted from `TF V3.0` (the stock `PciBus` is byte-identical to `TF V3.0`/`PF7` and lacks PCIe ExtCap `0x15`, so path B was used); ReBAR policy is bound to `Above 4G Decoding` (`0x1E`) — no separate ReBAR switch in Setup is expected, default enabled with CSM disabled, verify via GPU-Z, no `ReBarState.exe`
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (918 glyphs) + classic `A134C001` dynamic turbo & IA/CLR `[-]` undervolt + unmodified stock `PpmInitialize` (avoids 1.2 GHz lock) + hidden OC menus unlocked (`0x0081` already open, `$SPF` untouched) & 4-store defaults synced

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README_EN.md), images `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- Board: ANGXUN X99-P8D3 (`V2.2` / `XP8D3005`) Motherboard
- Download: [8MB image][P8D3-8M] · [16MB image][P8D3-16M] · [Flash Kit][P8D3-KIT] (✅ Community-tested (POST only))
- Base: stock `XP8D3005.bin` (2025-12-30); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (919 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked (stock memory timings already accessible)

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README_EN.md), images `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- Board: KOENAO X99-D3M4 (`X99M4005`) Motherboard
- Download: [8MB image][D3M4-8M] · [16MB image][D3M4-16M] · [Flash Kit][D3M4-KIT] (✅ community-tested)
- Base: stock `X99D3M4_dump.bin` (2024-03-06); trailing `0x306F2` microcode removed with `FIT`/`MPDT` updated, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (888 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,187 pointers shifted `+15`)

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README_EN.md), images `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin` (`SnowMod-JS8D3-v5.6`)
- Board: JINGSHA X99-8D3 Single-Socket 8-DIMM DDR3 (PCB `X99 V1.0Y`, `KLX99017`)
- Download: [8MB image][JS8D3-8M] · [16MB image][JS8D3-16M] · [Flash Kit][JS8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99-8D3.rom` (2019-09-10); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (922 glyphs) + single-socket `A134C001 v5.6` + `A134S3Pei v5.6` S3 resume (redundant `Js8d3MpAll` removed; 3 `PpmInitialize` patches kept) + `PP0` current limit & `0x0081` memory timings unlocked (`$SPF` 2,110 pointers shifted `+15`)

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README_EN.md), images `D8IZH.ROM` / `D8IZH_8M.bin`
- Board: JINGSHA X99-D8I+ / X99-D8I (`X99-D007`, `Ver: X99-D8I 007` / `2020-10-17` — shared stock base with identical IFD/ME/drivers; no separate X99-D8I request needed)
- Download: [8MB image][D8I-8M] · [16MB image][D8I-16M] · [Flash Kit][D8I-KIT] (✅ community-tested: QQ group member 2698v3-劲鲨d8i verified v5.5 8MB image on X99-D8I; v5.3 also community-tested)
- Base: stock `Jingsha_X99-D8I-PLUS_orig.rom` (2020-10-17); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17A4`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,028 pointers shifted `+15`)

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README_EN.md), images `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- Board: HUANANZHI X99-F8 V5.0 (`G3X99916`) Motherboard
- Download: [8MB image][F8V50-8M] · [16MB image][F8V50-16M] · [Flash Kit][F8V50-KIT] (⚠️ untested on real hardware)
- Base: stock `99F8V50.bin` (`G3X99916`, SMBIOS `HUANANZHI / X99-F8 GAMING`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: native `PciBus` transplanted from `TF V3.0` and relocated to `Setup[0x1E]` (`Above 4G Decoding`, Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + 3-layer SnowMod branding + hidden OC menus unlocked & 4-store defaults synced

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README_EN.md), image `KBUD4ZH_8M.bin`
- Board: KINGBOX X99 Ultra D4 (`X9UD4001`, 8MB BIOS Region only)
- Download: [8MB image][KBUD4-8M] · [Flash Kit][KBUD4-KIT] (✅ community-tested by Bilibili user 蓝雨地)
- Base: stock 8MB BIOS-region dump `X9UD4001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D4`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (917 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Kingbox-X99-Ultra-D3** — [`Kingbox-X99-Ultra-D3/`](Kingbox-X99-Ultra-D3/README_EN.md), image `KBD3ZH_8M.bin`
- Board: KINGBOX X99Ultra-D3 (`X9UD3001`, 8MB BIOS Region only, compatible with `X99Ultra-V2.0-D3`)
- Download: [8MB image][KBD3-8M] · [Flash Kit][KBD3-KIT] (✅ community-tested; Bilibili user **风挽寄遥舟** confirmed 8 MB cross-flash onto KOENAO `ZX-D3M V1.2 / V1.21` fixes `SYSFAN` speed control and missing `EFI Shell`)
- Base: stock 8MB BIOS-region image `X9UD3001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (913 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README_EN.md), images `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- Board: SOYO SY-X99E-D3 (`X9P31003`)
- Download: [8MB image][X99ED3-8M] · [16MB image][X99ED3-16M] · [Flash Kit][X99ED3-KIT] (⚠️ untested on real hardware)
- Base: stock `x9p31003-soyo.bin` (2025-03-26, SMBIOS `SOYO / X99E-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` both enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (907 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + hidden OC/Memory/RAPL menus unlocked + reverse `Overclocking Lock = 1` + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`1920×1080 8bpp` grayscale logo)

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README_EN.md), images `CD4ZH.ROM` / `CD4ZH_8M.bin`
- Board: HUANANZHI X99-CD4 GAMING V1.0 (`X9CD4002`, 2025-02-12)
- Download: [8MB image][CD4-8M] · [16MB image][CD4-16M] · [Flash Kit][CD4-KIT] (✅ community tested)
- Base: stock production `X9CD4002.bin` (SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README_EN.md), images `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin` (`SnowMod-AD3V3-V10`, ✅ Community-tested)
- Board: HUANANZHI X99-AD3 V3.0 (6-phase VRM, `X9AD3010`, 2023-11-21)
- Download: [8MB image][AD3V3-8M] · [16MB image][AD3V3-16M] · [Flash Kit][AD3V3-KIT] (✅ community-verified in [Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7): `E5-2696 v3` + AMD R9700 32GB + Ubuntu, native 32G ReBAR out-of-the-box)
- Base: official `X99AD3-V4.52023-11-21.rar` (`X9AD3010.bin`, SMBIOS `HUANANZHI / X99-AD3 / V4.5`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (907 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-AD4-V2.3** — [`Huananzhi-X99-AD4-V2.3/`](Huananzhi-X99-AD4-V2.3/README_EN.md), images `AD4V23ZH.ROM` / `AD4V23ZH_8M.bin` (`SnowMod-AD4V23-v5.5`, ✅ Community-tested)
- Board: HUANANZHI X99-AD4 V2.3 (DDR4, genuine C612 server PCH `SPS 3.1.3.72`, `X9AD4010`, 2023-11-21, `NCT5532D`)
- Download: [8MB image][AD4V23-8M] · [16MB image][AD4V23-16M] · [Flash Kit][AD4V23-KIT] (✅ Community-tested: thanks to QQ tester **陈 2698bv3-昂讯xd4** for `E5-1650 v3` OC, voltage & current-limit testing)
- Base: official `X99_AD4V2.32023-11-20.rar` (`X9AD4010.bin`, SMBIOS `HUANANZHI / X99-AD4 / V2.3`); `0x306F2` removed with `FIT` & trailing-locked `MPDT` preserved, zero-shift in-place `PAD` `FV_MAIN` packing
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (927 glyphs) + `A134C001` v5.5 (`IntelSetup=0x17EC`, `ocBins == 7` `MSR 0x150` ratio/override/`[+]`/`[-]` takeover, `MSR 0x601 <= 2040` clamp, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`) + `A134S3Pei` v5.5 S3 resume + 3-site `PpmInitialize` patch + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README_EN.md), images `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V4.1 (`X9MP2009`, 2022-06-15)
- Download: [8MB image][MD4V41-8M] · [16MB image][MD4V41-16M] · [Flash Kit][MD4V41-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `X9MP2009` native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (923 glyphs) + `A134C001` v5.6 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, 3-site `PpmInitialize` patch) + `Platform` IFR OC menu injection & `$SPF` offset shift (+15B, 2,110 entries) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99-P3-V5.23** — [`Angxun-X99-P3-V5.23/`](Angxun-X99-P3-V5.23/README_EN.md), images `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- Board: ANGXUN X99-P3 V5.23 (DDR3, `X99P3005`, 2025-11-05; C612/SPS only, do NOT flash on V1.x/V9.x desktop PCH)
- Download: [8MB image][AXP3-8M] · [16MB image][AXP3-16M] · [Flash Kit][AXP3-KIT] (⚠️ untested on real hardware)
- Base: official `X99-P3V5.23_X99_005_2025-11-5.rar` (`X99P3005.bin`, SMBIOS `INTEL / X99-P3 / V5.23`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5.5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, `A134S3Pei` v5.5 S3 resume) + 3-site `PpmInitialize` patch + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99-P3-V1.6** — [`Angxun-X99-P3-V1.6/`](Angxun-X99-P3-V1.6/README_EN.md), images `AXP3V16ZH.ROM` / `AXP3V16ZH_8M.bin`
- Board: ANGXUN X99-P3 V1.6 (DDR3, `X99P3010`, 2026-03-11; desktop 8-series PCH / ME 9.1, do NOT cross-flash with V5.23/V9.x)
- Download: [8MB image][AXP3V16-8M] · [16MB image][AXP3V16-16M] · [Flash Kit][AXP3V16-KIT] (⚠️ untested on real hardware)
- Base: official `X99-P3V1.6_010_2026-3-11.rar` (`X99P3010.bin`, SMBIOS `INTEL / X99-P3 / V1.6`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: `SnowMod-X99BIOS v5.5` + `A134C001/A134S3Pei v5.5` + 3-site `PpmInitialize` patch + SimSun 16px font (899 glyphs, 0 missing) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant)

**Angxun-X99-P3-V9.01** — [`Angxun-X99-P3-V9.01/`](Angxun-X99-P3-V9.01/README_EN.md), images `AXP3V901ZH.ROM` / `AXP3V901ZH_8M.bin`
- Board: ANGXUN X99-P3 V9.01 (DDR3, `X99P3002`, 2025-11-19; desktop 8-series PCH / ME 9.1, do NOT cross-flash with V5.23/V1.x)
- Download: [8MB image][AXP3V901-8M] · [16MB image][AXP3V901-16M] · [Flash Kit][AXP3V901-KIT] (⚠️ untested on real hardware)
- Base: official `X99-P3V9.01_002_2025-11-19.rar` (`X99P3002.bin`, SMBIOS `INTEL / X99-P3 / V9.01`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: `SnowMod-X99BIOS v5.5` + `A134C001/A134S3Pei v5.5` + 3-site `PpmInitialize` patch + SimSun 16px font (896 glyphs, 0 missing) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant)

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README_EN.md), images `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- Board: ANGXUN X99M-DM3 V3.2 (DDR3, `X9DM3008`, 2024-07-19)
- Download: [8MB image][AXDM3-8M] · [16MB image][AXDM3-16M] · [Flash Kit][AXDM3-KIT] (⚠️ untested on real hardware)
- Base: official `X99M_DM3V3.2_008_2024-7-19.rar` (`X9DM3008.bin`, SMBIOS `INTEL / X99-DM3 / V3.2`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (912 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README_EN.md), images `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- Board: MACHINIST X99-K9 D4 (`X9XK9008`, `V5.2`, 2025-05-05)
- Download: [8MB image][K9D4-8M] · [16MB image][K9D4-16M] · [Flash Kit][K9D4-KIT] (⚠️ BIOS setup reached, features unverified)
- Base: stock `X99K9D450.bin` (SMBIOS `MACHINST / X99-K9 / V5.2`); fixed stock `FIT` Type 0x01 `-0x110` pointer offset while preserving `MPDT`
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (911 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README_EN.md), images `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- Board: MACHINIST F-X9D-D4 (`FX9D1001`, `V1.0`, 2026-06-02)
- Download: [8MB image][FX9D4-8M] · [16MB image][FX9D4-16M] · [Flash Kit][FX9D4-KIT] (✅ community-tested)
- Base: stock `YBIOS.rom` (SMBIOS `MACHINIST / F-X9D / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README_EN.md), images `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- Board: aigo X99-D3MAX (DDR3, `X9MD3001`, 2024-11-05)
- Download: [8MB image][D3MAX-8M] · [16MB image][D3MAX-16M] · [Flash Kit][D3MAX-KIT] (⚠️ untested on real hardware)
- Base: stock `fullbackup_020826_115501.bin` (SMBIOS `aigo / X99M D3 MAX / V1.1`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README_EN.md), images `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V2.0 (Legacy initial DDR3 revision, `G3X99916`, 2022-10-29)
- Download: [8MB image][T8V20-8M] · [16MB image][T8V20-16M] · [Flash Kit][T8V20-KIT] (⚠️ untested on real hardware)
- Base: official `X99-T8V2.022-10-29.rar` (`99T8V20.bin`, SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `G3X99916` (`X99-F8 V5.0`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (921 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README_EN.md), images `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- Board: JGINYUE X99M GAMING D4 (DDR4, `X9MPA002`, 2024-10-09)
- Download: [8MB image][MGD4-8M] · [16MB image][MGD4-16M] · [Flash Kit][MGD4-KIT] (⚠️ untested on real hardware)
- Base: official `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (911 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README_EN.md), images `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- Board: JGINYUE X99M-H D3 (DDR3, `X99H8816`, 2023-07-21)
- Download: [8MB image][MHD3-8M] · [16MB image][MHD3-16M] · [Flash Kit][MHD3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99MHD3HY.rom` (SMBIOS `JGINYUE / X99M-H D3`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: `capstone`-relocated native `PciBus` (`+0x16` offset shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (903 glyphs) + `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README_EN.md), images `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- Board: JINGSHA X99 V1.0 (DDR3/ECC, `KLX99018` 2023 rev, 2023-04-21)
- Download: [8MB image][JSV10-8M] · [16MB image][JSV10-16M] · [Flash Kit][JSV10-KIT] (✅ Community-tested)
- Base: stock `jingsha_x99_orig.bin` (SMBIOS `X99-D3 / 1.0`); all 3 `0x306F2` microcodes removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `KLX99017` (`Jingsha-X99-8D3`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (914 glyphs) + `A134C001` v5 + `Js8d3MpAll` (1S/2S safe, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingsha-X99SE-D3** — [`Jingsha-X99SE-D3/`](Jingsha-X99SE-D3/README_EN.md), images `JSSED3ZH.ROM` / `JSSED3ZH_8M.bin` (`SnowMod-JSSED3-v5.6`)
- Board: JINGSHA X99SE_D3 V1.0 (single-socket 4-DIMM dual-channel DDR3, `$FID = X94TP001`, non-C612 `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`, `NCT5532D`, 16 MB SPI; **do NOT cross-flash with C612 `Huananzhi-X99-4MT-PLUS-V1.0`**)
- Download: [8MB image][JSSED3-8M] · [16MB image][JSSED3-16M] · [Flash Kit][JSSED3-KIT] (⚠️ untested on real hardware)
- Base: [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) stock `YBIOS.rom` (SMBIOS `JIKE / X99SE_D3 / V1.0`, `10/08/2026`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x0B000038` preserved, clean single-`StdDefaults` NVRAM rebuilt
- ReBAR: stock native `PciBus` (`Setup[0x48]` / `Setup[0x49]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (924 glyphs) + `A134C001 v5.6` (`Jssed3A134D` + 3 `PpmInitialize` patches + `A134S3Pei v5.6`) + unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` + all 23 controls 4-store synced (incl. `_DEF` variant) + 3-layer SnowMod branding & adaptive `SnowModGopLogoDxe`

**Angxun-X99-A3-V1.2** — [`Angxun-X99-A3-V1.2/`](Angxun-X99-A3-V1.2/README_EN.md), images `A3V12ZH.ROM` / `A3V12ZH_8M.bin`
- Board: ANGXUN X99-A3 V1.2 (`$FID = X99A3004`, 2024-03-14, SIO `NCT5532D`)
- Download: [8MB image][A3V12-8M] · [16MB image][A3V12-16M] · [Flash Kit][A3V12-KIT] (⚠️ untested on real hardware)
- Base: stock `X99A3004.bin` (SMBIOS `INTEL / X99-A3 / V1.2`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` (`Setup[0x47]` / `Setup[0x48]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (920 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `0x03F0` SuppressIf & `GrayOutIf(0x13D5==1)` unlocked alongside `0x007D`/`0x007E`/`0x0381` + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`568×151 4bpp` logo)

**Koenao-ZX-X99D3-V2.0** — [`Koenao-ZX-X99D3-V2.0/`](Koenao-ZX-X99D3-V2.0/README_EN.md), images `ZXD3V2ZH.ROM` / `ZXD3V2ZH_8M.bin`
- Board: KOENAO ZX-X99D3 V2.0 (`$FID = JX9D3205`, 2026-09-17 stock release, SIO `NCT6796D`)
- Download: [8MB image][ZXD3V2-8M] · [16MB image][ZXD3V2-16M] · [Flash Kit][ZXD3V2-KIT] (✅ community-tested)
- Base: stock `JX9D3205.bin`; `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (912 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`568×151 4bpp` logo)

**Koenao-ZX-X99D3-V2.0-X99D3201** — [`Koenao-ZX-X99D3-V2.0-X99D3201/`](Koenao-ZX-X99D3-V2.0-X99D3201/README_EN.md), images `XD3201ZH.ROM` / `XD3201ZH_8M.bin`
- Board: KOENAO ZX-X99D3 V2.0 (`$FID = X99D3201`, 2025-10-13 stock release, C612 / quad-channel DDR3 / SIO `NCT6796D`)
- Download: [8MB image][XD3201-8M] · [16MB image][XD3201-16M] · [Flash Kit][XD3201-KIT] (⚠️ untested on real hardware)
- Base: user-supplied stock dump `ZX99D3.rom` from [Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (904 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + dual NVRAM & 4-store defaults synced (incl. `_DEF` variant) + SnowMod branding (`AMITSE` bars + `SnowModBrandDxe`)

**Koenao-X99-EV3-V2.0** — [`Koenao-X99-EV3-V2.0/`](Koenao-X99-EV3-V2.0/README_EN.md), images `EV3V2ZH.ROM` / `EV3V2ZH_8M.bin`
- Board: KOENAO ZX-99EV3 V2.0 (`$FID = 99EV3408`, 2024-08-29 stock release, SIO `NCT5532D`)
- Download: [8MB image][EV3V2-8M] · [16MB image][EV3V2-16M] · [Flash Kit][EV3V2-KIT] (⚠️ untested on real hardware)
- Base: stock `ZX-99EV3_V2.0.rom`; `FV_BB` & E5 v4 `0x0B000036` microcode preserved untouched (already free of `0x306F2`)
- ReBAR: stock native `PciBus` (`Setup[0x1D]` / `Setup[0x1E]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (915 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + dual NVRAM & 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-F8D-V2.0** — [`Huananzhi-X99-F8D-V2.0/`](Huananzhi-X99-F8D-V2.0/README_EN.md), images `F8DV2ZH.ROM` / `F8DV2ZH_8M.bin`
- Board: HUANANZHI X99-F8D V2.0 Dual-Socket (`$FID = X9F8D006`, 2023-03-22 stock `F8DV27.bin`)
- Download: [8MB image][F8DV2-8M] · [16MB image][F8DV2-16M] · [Flash Kit][F8DV2-KIT] (⚠️ untested on real hardware)
- Base: stock `F8DV27.bin` (SMBIOS `HUANANZHI / X99-F8D / V2.7`, preserving stock `GenericSio` / `SioDxeInit` / `RTLG+RTLA` DSDT); `0x306F2` removed with `FIT`/`MPDT` updated, `0x406F1 rev 0x0B000038` preserved
- ReBAR: native `PciBus` ported from same-vendor `F8DV311` (`Setup` `0x7E → 0x7D`, 33 `[rsi+off]` reads relocated & bound to `Setup[0x48] Above 4G Decoding`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (916 glyphs) + `A134C001` v5 & `F8dv2MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + `Form 0x0081` inserted with 2,114 `$SPF` offsets shifted + 4-store defaults synced (preserving `Setup[0x73] Lan Wake up Control = Enabled`, disabling DMI ASPM/RP L1 Substates/C3/C6, incl. `_DEF` variant) + 3-layer SnowMod branding

**Yingjie-ZX-X99D3M-V2.1** — [`Yingjie-ZX-X99D3M-V2.1/`](Yingjie-ZX-X99D3M-V2.1/README_EN.md), images `YJD3MZH.ROM` / `YJD3MZH_8M.bin`
- Board: YINGJIE ZX-X99D3M V2.1 (`$FID = 9D3MR202`, 2026-01-29, 8-series ME `9.1.37.1002`, quad-channel DDR3)
- Download: [8MB image][YJD3M-8M] · [16MB image][YJD3M-16M] · [Flash Kit][YJD3M-KIT] (⚠️ untested on real hardware)
- Base: user-submitted stock 16 MB dump `yijieX99D3MBIOS.rom` from [Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24); wiped 186 dirty NVARs, removed `0x306F2 rev 0x43` with `FIT`/`MPDT` preserved, E5 v4 `0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (901 glyphs) + `A134C001` v5-C (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` `sigB` patches + `A134S3Pei`) + `800×600` Mode 0 video fix + `Form 0x0081` inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + 4-store defaults synced (incl. `_DEF` variant) + SnowMod branding

</details>

<!-- Release download links -->
[V30-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/TFZH_V30_8M.bin
[V30-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/TFZH_V30.ROM
[V30-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/X99-TF-V3.0-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[TF60-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60_8M.bin
[TF60-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60.ROM
[TF60-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[DD41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH_8M.bin
[DD41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH.ROM
[DD41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip
[PF7-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[YF3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH_8M.bin
[YF3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH.ROM
[YF3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip
[X99M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-V40-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40_8M.bin
[X99MD3-V40-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40.ROM
[X99MD3-V40-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[MGD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH_8M.bin
[MGD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH.ROM
[MGD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip
[D4M411-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/D4M411ZH_8M.bin
[D4M411-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/D4M411ZH.ROM
[D4M411-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3V123-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH_8M.bin
[EV3V123-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH.ROM
[EV3V123-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip
[EV3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip
[BD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH_8M.bin
[BD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH.ROM
[BD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip
[QD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH_8M.bin
[QD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH.ROM
[QD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip
[P8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH_8M.bin
[P8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH.ROM
[P8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip
[D3M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH_8M.bin
[D3M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH.ROM
[D3M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip
[JS8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH_8M.bin
[JS8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH.ROM
[JS8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip
[D8I-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH_8M.bin
[D8I-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH.ROM
[D8I-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip
[F8V50-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50_8M.bin
[F8V50-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50.ROM
[F8V50-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip
[KBUD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/KBUD4ZH_8M.bin
[KBUD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[AD4V23-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH_8M.bin
[AD4V23-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH.ROM
[AD4V23-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
[AXP3V16-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/AXP3V16ZH_8M.bin
[AXP3V16-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/AXP3V16ZH.ROM
[AXP3V16-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip
[AXP3V901-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/AXP3V901ZH_8M.bin
[AXP3V901-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/AXP3V901ZH.ROM
[AXP3V901-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/X99-P3-V9.01-flash-kit.zip
[AXDM3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH_8M.bin
[AXDM3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH.ROM
[AXDM3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip
[K9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH_8M.bin
[K9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH.ROM
[K9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip
[FX9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH_8M.bin
[FX9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH.ROM
[FX9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip
[D3MAX-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH_8M.bin
[D3MAX-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH.ROM
[D3MAX-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip
[T8V20-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH_8M.bin
[T8V20-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH.ROM
[T8V20-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip
[MGD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH_8M.bin
[MGD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH.ROM
[MGD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip
[MHD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH_8M.bin
[MHD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH.ROM
[MHD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip
[JSV10-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH_8M.bin
[JSV10-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH.ROM
[JSV10-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip
[JSSED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/JSSED3ZH_8M.bin
[JSSED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/JSSED3ZH.ROM
[JSSED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip
[A3V12-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH_8M.bin
[A3V12-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH.ROM
[A3V12-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip
[ZXD3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH_8M.bin
[ZXD3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH.ROM
[ZXD3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip
[XD3201-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH_8M.bin
[XD3201-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH.ROM
[XD3201-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip
[EV3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH_8M.bin
[EV3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH.ROM
[EV3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip
[F8DV2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH_8M.bin
[F8DV2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH.ROM
[F8DV2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip
[YJD3M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH_8M.bin
[YJD3M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH.ROM
[YJD3M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip

---

## 🧭 Complete Setup & Tuning Workflow (Flash BIOS → Undervolt/OC → Microcode Bypass → Stability Test)

<a id="step-1-flash"></a>

### Step 1 | Verify Board, Flash BIOS & Clear CMOS

1. **Verify hardware & revision**: Click your motherboard model in the table above to confirm **PCB silk-screen revision, memory type (DDR3/DDR4), single/dual-socket layout, and `$FID`**. Never cross-flash blindly by listing name.
2. **Pick the right variant**:
   - **Sweet-Spot Primary Build**: Ships with pure UEFI (CSM disabled), native ReBAR, and **v5.6 sweet-spot defaults** (`C0/C1`, `PL1/PL2 Auto 1.2x/1.4x TDP`, `Tau = 56s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`; Gigabyte M.I.T. build stays on `v5.5`) — **only if** your OS drive is confirmed **GPT (UEFI boot)** and your GPU supports UEFI GOP plus Above 4G/ReBAR.
   - **Stock-Defaults Companion Build (`*_DEF`)**: Retains 100% of modded features (dynamic turbo, 3-domain undervolt, native ReBAR engine), defaults `OverClocking Feature = Disabled` (114/116), and keeps factory BIOS defaults (CSM enabled, Above 4G/ReBAR disabled, `0 mV`, `Tau = 1s`) — **required for Legacy MBR OS drives**, legacy/non-ReBAR GPUs (e.g. R9 390), mining/non-GOP cards, or whenever you are unsure of your partition style or GPU compatibility.
3. **Choose a flashing method (either option)**:
   - **Option A | [SnowMod Helper (GUI Safe Flasher, Beta)](https://github.com/snow930/SnowMod-X99-Safe-Flasher)**: Standalone Windows desktop app ([download from Releases](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)) with a guarded pipeline (read-only inspection → auto board matching & SHA-256 verification → dual-read backup → 7 safety gates → read-back verification), plus menu presets and boot logo customization (currently in `Beta`; report app bugs in its own repo).
   - **Option B | Offline kit** Extract the matching kit and run `一键刷写BIOS.bat` for registered BIOS regions. Programmer-only boards are excluded.
4. **Clear CMOS / Load Defaults**: After flashing, power off and clear CMOS (battery removal or jumper), or boot into BIOS and execute **`Load Optimized Defaults`** → Save & Exit to purge stale NVRAM entries.

<a id="step-2-bios-tuning"></a>

### Step 2 | BIOS Undervolting, Power Limits, Time Window & SVID

> [!IMPORTANT]
> **Why does stock SnowMod v5.6 clock lower in FPU stress tests than community "S3 Mod / S3TurboTool" BIOSes?**
> - **Community "S3 Mod / One-Click" packs enable power spoofing by default**: Those packs hardcode fixed undervolts (e.g. `-50/-70 mV`) AND enable **SVID/FIVR power spoofing (`PowerCut`)** out of the box, blinding the CPU's PCU to real current draw so FPU loads bypass factory fused TDP immediately (at the cost of bogus software wattage readings, zero protection for weak/aging VRMs, and unrecoverable boot/OS crashes on tight-silicon CPUs).
> - **SnowMod v5.6 ships with mild sweet-spot defaults (no aggressive power spoofing)**: Sweet-spot primary builds default to **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` + `PL1 Ovrd = Enabled` (`Auto`, `1.2x / 1.4x` factory fused TDP) + `PL1 Tau = 56s` + `C0/C1` + `SVID = Enabled` (no power spoofing)** across all **117 X99 boards** (116 on `v5.6`, Gigabyte M.I.T. build on `v5.5`), balancing daily sustained clocks with accurate HWiNFO wattage readings. **`*_DEF` companion builds keep `0 mV` and default `OverClocking Feature = Disabled` (114/116, skipping `ApplyPowerLimit` and retaining stock limits)**; across all **116/116** `*_DEF_8M.bin` images, `Long Pwr Limit Ovrd` itself is still `1 (Enabled)` with `PL1/PL2 = 0` and `Tau = 1s` (115/116; `I9TGUIZH_DEF_8M.bin` is `0`), so once `OverClocking Feature` is manually enabled it defaults to **`1.2x / 1.4x TDP`** — set `Long Pwr Limit Ovrd = Disabled` if you want strict **`1.0x / 1.2x TDP`**.
> - **How to match or exceed S3-mod sustained clocks**: Choose your tier below — **(1) Daily Sweet-Spot**: Undervolt only (lower real temps & higher real clocks with accurate telemetry); **(2) Soft-Limit Unlock**: Undervolt + manual `PL1/PL2` + `Long Dur Time Window = 56s`; **(3) Enthusiast Fused-Wall Bypass** (strong VRM & airflow only): Set `SVID Support` to **`禁用` (Disabled)** to issue the exact same `PowerCut` via `A134C001` — toggleable anytime and cleared by CMOS reset.
> - **Note on `A134S3Pei`**: SnowMod's built-in `A134S3Pei` is a 32-bit PEI **S3 Sleep Resume restorer** (restoring clocks, undervolt, and power limits on wake), NOT `S3TurboTool`.

All SnowMod firmware standardizes the top-level `IntelRCSetup` tab as **`Intel 平台设置`** with **`[Original English Name]`** pinned on the first line of the right-hand Help pane. **Inside `Intel 平台设置`, the overclocking submenu entry itself is labeled `超频功能总开关` (`[OverClocking Feature]`), which opens `超频设置` whose first toggle is also `超频功能总开关`.** Tune in this order: **"Undervolt first → Raise power limits & Tau per VRM capability → Decide on SVID last"**:

> 🔓 **Unlocked-multiplier CPU users (`E5-1650/1660/1680 v3`, `i7-5xxx/6xxx`)**: Do **not** blindly apply the E5-2600 v3 `-50 ~ -65 mV` starting undervolt below. Expand the [**Unlocked-Multiplier CPU Overclocking Guide**](#step-2-unlocked-oc) directly.

| Exact Menu Path (`Intel 平台设置 → ...`) | Default | Recommended Start / Range | Purpose & Safety Notes |
| :--- | :--- | :--- | :--- |
| `超频功能总开关（超频设置） → 超频功能总开关`<br>`[OverClocking Feature]` | **`启用` (Enabled)** | Keep `启用` | Master gate for dynamic all-core turbo & 3-domain undervolt; set `禁用` to revert to stock scheduling for troubleshooting |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频`<br>`[Core Max OC Ratio]` | `0` (Auto Max) | `0` or manual cap (e.g. `36`) | `0` unlocks full all-core turbo; enter a lower multiplier anytime for quieter/cooler operation |
| `超频设置 → 处理器核心 (Core) → 核心电压偏移 / 偏移符号`<br>`[Core Voltage Offset]` | Sweet-spot **`30` / `[-]`** (`_DEF`: `0`) | E5-26xx v3: **`50` – `65`** / **`[-]`**<br>(`<= 1000 mV` OC Mailbox guard) | **Highest priority.** Directly cuts real power and heat; locked E5-26xx v3 only applies **`[-]`** (`[+]` skipped), while unlocked XE/16xx v3 (`ocBins == 7`) supports `[+]` & Fixed Override |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频`<br>`[CLR Max OC Ratio]` | `0` (Auto Max) | `0` or `28` / `29` | Stepping down 1–2 bins improves stability with large quad-channel RAM (or `27–28` if bandwidth drops after microcode bypass) |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号`<br>`[CLR Voltage Offset]` | Sweet-spot **`20` / `[-]`** (`_DEF`: `0`) | E5-26xx v3: **`35` – `45`** / **`[-]`**<br>(`<= 1000 mV` guard) | Cache/ring controller tolerates less undervolt than cores; keep `10–20 mV` more conservative than Core |
| `超频设置 → 非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移`<br>`[Uncore Voltage Offset]` | **`0` / `[-]`** | `0` or **`20` – `30`** / **`[-]`** | Optional; safely skipped if retail stepping locks SA domain; reset to `0` first if high-speed/quad-channel RAM is unstable |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗限制 (PL1) / 短期功耗限制 (PL2)`<br>`[SOCKET RAPL Config]` | Sweet-spot **`0` (`1.2x / 1.4x` TDP)**<br>`_DEF`: see notes | Keep `0` or set target watts<br>(clamped at **`300W / 350W`**) | Sweet-spot enables **`长期功耗限制手动指定`** (`[Long Pwr Limit Ovrd]`) by default (`1.2x / 1.4x TDP`); `_DEF` also has `1 (Enabled)` on 116/116 images (skipped while `OverClocking Feature = Disabled`; set `Disabled` after enabling OC for strict `1.0x / 1.2x TDP`) |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗时间窗口`<br>`[Long Dur Time Window]` | Sweet-spot **`56`** (`56s`)<br>`_DEF`: `1` (`1s`, 115/116) | **`1–56`** seconds<br>(weak VRMs: lower to `1`) | **Raising PL1/PL2 without raising Tau still throttles quickly**; `56s` boosts FPU/AVX2 clocks sharply and heats up fast (hardware clamps to SKU max) |
| `高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR`<br>`[MSR 0x601]` | Default unchanged | **`Enabled`** as needed (`0.125 A` step) | Unlocked CPUs can raise current limit (TDC) for heavy OC (driver-clamped `<= 2040` / `255 A` to prevent POST `92`); **ensure VRM cooling and never disable `FIVR Faults`!** |
| `超频设置 → SVID / FIVR 供电 → SVID 调压通信支持`<br>`[SVID Support]` | **`启用` (Enabled)** | Daily **`启用`**<br>Bypass fused wall: **`禁用`** | Setting **`禁用`** makes `A134C001` issue PowerCut (`0x8000079A`), masking SVID IMON telemetry to bypass E5 v3 fused TDP (software power readings become inaccurate and the power limit is bypassed, leaving only thermal throttling). When cold boot returns `CC=0x07` (`OC_MB_REBOOT_REQUIRED`), `A134C001` automatically performs **one extra warm reset** (an extra reboot right at or before the BIOS logo after saving & exiting BIOS is normal) via a readback-verified `SmSvidRst` NV guard so PowerCut latches in a single power-on without risking a reboot loop |
| `高级电源管理配置 → CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告`<br>`[CPU C State Control]` | Sweet-spot **`C0/C1`** / `Disabled` / `Disabled` | E5 v3: keep defaults; **E5 v4: set `C6 Report` to `Enabled`** | **Recommended disabled on E5 v3** (on a single-board test, `E5-2696 v3` froze with C6 enabled even under Windows High Performance; results may vary by CPU/board); **E5 v4 needs `CPU C6 Report = Enabled` so idle cores can park and single/dual-core turbo isn't capped at all-core frequency** (keep Package C State at `C0/C1`; disable again if unstable) |

> [!NOTE]
> **Vendor / Base Firmware Differences Across Boards**
> - **Power Management & RAPL Location**: On most HUANANZHI, JGINYUE, KOENAO, and JINGSHA boards, `高级电源管理配置` sits directly under **`Intel 平台设置`**; a few early bases (e.g., early ANGXUN `X99-XD3`) nest it under `处理器配置` (`[Processor Configuration]`) or name it `电源管理配置`. Use **`[Advanced Power Management Configuration]` / `[SOCKET RAPL Config]`** in the Help pane to locate it.
> - **ReBAR Toggle Variants (`高级 → PCI 子系统设置`)**:
>   - **Dual-switch native bases** (HUANANZHI TF V3.0 / TF V6.0 / T8 V6.0 / AD3 V3.0, JGINYUE TI D3 PLUS / X99M-PLUS D4 V5.X, ANGXUN XD3 / P3 / A3 V1.2, KOENAO ZX-X99D3 V2.0 / EV3 V2.0, etc.): Expose both `大于 4G 地址解码` (`[Above 4G Decoding]`) and `显存智取支持 (ReBAR)` (`[Re-Size BAR Support]`).
>   - **Single-switch bound native bases** (HUANANZHI AD3 10-phase / QD4 / F8 V5.0 / T8 V2.0, JGINYUE X99M-PLUS D3 V4.0 & V4.1 / D4 V4.1, ANGXUN DD41, KOENAO EV3 V1.51, JINGSHA 8D3 / D8I+, etc.): No separate ReBAR item exists; native ReBAR is bound directly to **`大于 4G 地址解码`**.
>   - **External `ReBarDxe` exceptions**: **`KOENAO X99-EV3 V1.23`**, **`HSGM X99-PF7` (non-NATIVE build)**, **`Supermicro X10DRi`**, **`PASN I9T V1.3`**, **`PASN GAMER I9T V1.3 GUI`**, **`ASRock X99 Extreme3`**, and **`Gigabyte GA-X99-UD4`** use `ReBarDxe + ReBarState.exe` (re-run the tool in OS after clearing CMOS; `PF7ZH_NATIVE` uses single-switch native ReBAR).
> - **C-States & S3 Resume Defaults**: v5.6 sweet-spot builds (incl. Gigabyte `v5.5`) unify `Package C State limit = C0/C1` with C3/C6 reports disabled for E5 v3 undervolt stability and low latency; **E5 v4 (Broadwell-EP) users should set `CPU C6 Report` to `Enabled`** (while keeping `Package C State limit = C0/C1`) so single/dual-core turbo is not capped at the all-core clock. S3-capable boards default `ACPI 睡眠状态` (`高级 → ACPI 电源设置` / `[ACPI Settings]` → `[ACPI Sleep State]`) to `S3 (挂起到内存)`, with `A134S3Pei` restoring turbo, undervolt, and power limits on wake.
> - **Dual-Socket Sync Scope**: Dual-socket boards (HUANANZHI F8D series / T8D V2.4, JGINYUE 8D3, ANGXUN DD31 / DD41, JINGSHA X99 V1.0) share the same BIOS menu — **configure once in BIOS** and `*MpAll` syncs **all-core turbo, Dynamic Uncore, IA/CLR/SA undervolts, and PL1/PL2/Tau** to both sockets. **Disabling SVID is not recommended on dual-socket boards** (`*MpAll` does not mirror SVID PowerCut, and `A134S3Pei` executes on Socket 0 only).
> - **Boards Retaining Stock `PpmInitialize`**: HUANANZHI `X99-QD3` / `X99-QD4`, KOENAO `X99D4M4` (`V1.11` / `V1.13`), and ANGXUN `X99M-DM3 V3.2` retain stock `PpmInitialize` to avoid `1.2 GHz` clock-lock bugs or reboot loops on those bases; verify effective power behavior in HWiNFO inside Windows.

<a id="step-2-unlocked-oc"></a>

<details>
<summary>🔓 <strong>Unlocked-Multiplier CPU Overclocking Guide (<code>E5-1600 v3</code> / <code>i7-5xxx</code> / <code>6xxx</code>)</strong> (click to expand)</summary>

Whether a specific board firmware unlocks the OC SuppressIf/GrayOutIf gates, bundles `A134C001 v5.6`, or syncs `PCU CSR` power limits depends on that board directory's README and the `[本固件]` note on the right-hand Help pane.

- **Supported (unlocked multiplier)**:
  - **Select Xeon E5-1600 v3 CPUs (Haswell-EP)**: e.g., `E5-1650 v3`, `E5-1660 v3`, `E5-1680 v3`.
  - **Desktop unlocked CPUs (Haswell-E / Broadwell-E)**: e.g., `Core i7-5820K`, `5930K`, `5960X`, and `6800K`, `6850K`, `6900K`, `6950X` (actual adjustable items and compatibility depend on the board firmware and microcode support).
- **Not supported (locked multiplier)**: `E5-1620 v3` / `E5-1630 v3` (locked by default), **`E5-1600 v4`** (Broadwell-EP native multiplier lock and closed OC Mailbox), and **`E5-2600 v3 / v4`** (all locked).

#### 1. Core Multiplier & Ring Bus (`Intel 平台设置 → ...`)

| Menu Path | Recommended Setting | Notes |
| :--- | :--- | :--- |
| `超频功能总开关（超频设置） → 超频功能总开关`<br>`[OverClocking Feature]` | Keep **`启用` (Enabled)** | Master gate for OC and voltage controls; normally enabled by default in Sweet-Spot builds |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频`<br>`[Core Max OC Ratio]` | Start **1–2 bins above stock all-core turbo** (e.g., `38`–`40`) | `0` uses auto turbo limit; enter your target multiplier directly and step up `+1` once stable |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频`<br>`[CLR Max OC Ratio]` | **`0`** (Auto) or slightly below Core (e.g., `28–30`) | Keeping Ring below Core improves stability; drop 1–2 bins on high-core CPUs or heavy quad-channel RAM loads |
| `XE 倍频限制` (if visible under power/CPU submenus)<br>`[XE Ratio Limit]` | Match target multiplier across all cores | Unlocked hidden item; if OS clocks stay capped after raising `Core Max OC Ratio`, verify `1-Core ~ N-Core` (4/6/8/10 cores) limits are also raised |

> Some board firmwares (e.g., KINGBOX `X99 Ultra D4` / `X99Ultra-D3`, SOYO `X99E-D3`, etc.) apply reverse **`Overclocking Lock = 1`** handling. If you see `[Overclocking Lock]`, read the `[本固件]` note on the right pane first and leave the firmware default untouched so the multiplier is not locked.

#### 2. Key Voltage & Power Limit Differences (vs. E5-2600 v3 Turbo Unlock)

1. **Start all voltage offsets at `0`**: Raising the multiplier above stock frequency means copying E5-2600 v3's `-50 ~ -65 mV` undervolt will likely crash or fail to POST. Keep `Core / CLR / Uncore` offsets at `0` (auto voltage) first to find your stable clock ceiling; if temps are high while stable, confirm the prefix is **`[-]`** and trim mildly (e.g., `-15 ~ -30 mV`). On `v5.6`, unlocked XE / E5-16xx v3 (`ocBins == 7`) supports **`[-]` undervolting, `[+]` positive offset (e.g., `+20 ~ +50 mV`), and fixed `Override` voltage** — watch CPU/VRM temps closely when adding voltage (locked CPUs or legacy `v5.5` builds safely skip `[+]`).
2. **Raise power limits & time window per core count**: Under `高级电源管理配置 → CPU 封装 RAPL 配置` (`[SOCKET RAPL Config]`), confirm `Long Pwr Limit Ovrd` and `Short Dur Pwr Limit En` remain **`启用` (Enabled)**, then raise **`PL1 / PL2`** per core count, cooling, and VRM capacity (e.g., **`160–220 W`** reference for 6-core parts; scale cautiously for 8/10-core CPUs; firmware clamps at `300W / 350W`). Raising PL1/PL2 alone still throttles quickly — adjust **`Long Dur Time Window`** (`[Long Dur Time Window]`) upward from `1` (`1s`) within `1–56` seconds (e.g., `32` or `56` for sustained loads) as cooling allows.
3. **`SVID` & C-States**: Usually keep `SVID Support` (`[SVID Support]`) **`启用` (Enabled)** once PL1/PL2 are raised (no need to blindly enable PowerCut). Leave `CPU C State Control` at Sweet-Spot defaults (`C0/C1`, C3/C6 disabled; if on `_DEF` with `C2`, switch to `C0/C1` as needed) to avoid transient-load freezes.

#### 3. Verification & Recovery

- On Haswell-EP (`E5-1600 v3`, etc.), **first check whether multipliers and offsets already apply inside Windows**: skip microcode bypass if working (to avoid higher RAM latency); only run [**Step 3 | Windows Microcode Bypass**](#step-3-windows-microcode) if confirmed inactive (check other generations as well before adjusting per board notes).
- For stability testing ([`鸡血超频检测.bat`](tools/鸡血超频检测.bat), [`运行态诊断.bat`](tools/运行态诊断.bat), Cinebench R23, AIDA64 FPU, VRM heatsink monitoring, and `WHEA = 0`) and instant CMOS-reset recovery, follow [**Step 4**](#step-4-stress-test) and the Caution box below. Include your board model, CPU model, and diagnostic report / HWiNFO load screenshot when asking for help.

</details>

<details>
<summary>🔥 <strong>Extreme Reference: E5-2696 v3 (18C/36T) w/ SVID Disabled (v5.6 — High Power &amp; Thermal Warning)</strong> (click to expand)</summary>

> [!CAUTION]
> **High Hardware Stress Warning**: Disabling `SVID Support` causes software power readings to become inaccurate (showing only a few watts). **The power limit is effectively bypassed, leaving only thermal throttling**, while system draw, heat output, and VRM MOSFET stress surge dramatically. **Only try this on boards with strong VRMs and direct cooling/airflow** — keep `SVID = Enabled` on older or entry-level boards, and do not copy blindly for sustained stress tests.

- **Test Setup**: `v5.6` Sweet-Spot + `E5-2696 v3` (18C/36T); after flashing, only mild undervolting and disabling SVID are needed to sustain FPU load.
- **Key Settings**: `Rev 0` (microcode bypass enabled) + `CPU C3 Report: Disabled` + `CPU C6 Report: Disabled` + `SVID Support: Disabled` + `Package C State Retention`.
- **About Auto Warm Reset**: On X99, disabling SVID requires one warm reset to latch. `v5.6` includes a single-shot anti-loop auto warm reset: **after saving &amp; exiting BIOS, an automatic second reboot right as the BIOS logo appears (or even before it appears) is normal behavior**.
- **Wall Power Measurement** (Mijia Smart Plug 3, full system incl. PSU conversion losses): Idle ~**`161 W`** → Stress FPU at ~`3.4 GHz` all-core peaks at **`505 W`** (**`+344 W`** delta). Theoretically, estimated **`E5-2696 v3` CPU package power is roughly `260–280 W`**.

| Metric | Stress CPU | Stress FPU |
| :--- | :---: | :---: |
| Peak Clock | **3400 MHz** | **3400 MHz** |
| Peak All-18-Core Clock | 3400 MHz | 3300 MHz |
| Median Effective Clock | 3400 MHz | 3384 MHz |
| Sustained Clock After 56 s | **3400 MHz** | **3390 MHz** |
| Peak Temperature | 55°C | 83°C |
| Thermal Throttling (thermal-wall limited only) | 0/129 | 107/129 |
| Power Limit Flags | 0/129 | 0/129 |
| 1.2 GHz Clock Locks / New WHEA | 0 / 0 | 0 / 0 |

*Note: Out of 129 full-load samples during Stress CPU, 128 samples held all 18 cores simultaneously at `3.4 GHz`.*

</details>

> [!CAUTION]
> **VRM Safety & Zero-Risk Recovery Rules**
> - **Never max out weak VRMs**: On boards with modest VRM phase counts, no direct VRM airflow, or aging MOSFETs, **keep `Long Dur Time Window = 1` and `SVID = Enabled`** (or manually cap `PL1 / PL2` wattage). Never combine `56s` Tau + `SVID = Disabled` for sustained stress loads — doing so risks burning out motherboard VRMs.
> - **If tuning prevents startup**, power off and clear CMOS first if you changed only offsets, ratios, power or SVID settings. For persistent POST hangs after flashing, follow the [SPI programmer recovery steps](#spi-recovery).

<a id="step-3-windows-microcode"></a>

### Step 3 | Windows Microcode Bypass (Optional: Check If Turbo Already Works First)

> [!NOTE]
> **Check whether all-core turbo is already active first**: After booting into Windows, open **CPU-Z / HWiNFO** to check if E5 v3 all-core turbo is working.
> - **Already active → Do NOT run** `微码开关工具.bat` (real-hardware testing by QQ group member **小手不要抖** and multiple players showed enabling the bypass can increase memory latency—e.g., from ~`71–71.9 ns` to `83 ns`, +`11–12 ns`—and reduce memory read/write speed).
> - **Not active → Run it**: Some Windows setups reload newer Haswell-EP microcode on boot via `System32\mcupdate_GenuineIntel.dll`, blocking all-core turbo and OC Mailbox undervolting. **E5 v4 (Broadwell-EP) users should skip this step.**

1. **Only if all-core turbo is not active**, right-click **`微码开关工具.bat`** in your board folder → **Run as Administrator**.
2. Press **`Y`** when prompted. The script safely overlays `mcupdate_GenuineIntel.dll` in-place with Microsoft WHQL-signed `mcupdate_AuthenticAMD.dll`, creates dual backups, and preserves `TrustedInstaller` ownership (press **`R`** anytime to restore losslessly).
3. **Reboot Windows** for the bypass to take effect. **NEVER manually delete or rename `mcupdate_GenuineIntel.dll`** — doing so triggers a BSOD boot-repair loop on Win10/11.

<a id="step-4-stress-test"></a>

### Step 4 | Verification & Full-Load / Idle Stability Testing

1. **Verify all 4 baseline checks in Windows**:
   - Run [`运行态诊断.bat`](tools/运行态诊断.bat) as Administrator (or [`鸡血超频检测.bat`](tools/鸡血超频检测.bat) to read `SmOcSnap`, plus CPU-Z / HWiNFO64 / GPU-Z) to confirm:
     1. **Microcode status**: CPU microcode revision remains `0x0`; keeping stock `mcupdate` is recommended if all-core turbo already works (enable bypass only if turbo fails);
     2. **All-core turbo active**: HWiNFO / CPU-Z reports expected multi-core turbo multipliers under load;
     3. **Undervolt applied**: `*A134D` / `*Dig` diagnostic flags look clean and HWiNFO shows `IA / Ring / SA Voltage Offset`;
     4. **ReBAR status**: GPU-Z shows `Resizable BAR: Enabled` (expected `Disabled` on `_DEF` builds or non-ReBAR GPUs).
   - `v5.6` kits also bundle [`性能模式切换.bat`](tools/性能模式切换.bat) (`SmPerfMode`: dynamic turbo / gaming / high performance) and [`分线程测试.bat`](tools/分线程测试.bat) (logs HWiNFO shared-memory sensors to CSV for before/after comparison).
2. **Full-load stress testing (thermals, VRM & sustained clocks)**:
   - Run **Cinebench R23 Multi-Core** (10 min), followed by **AIDA64 Stress FPU** (15–30 min).
   - Monitor **CPU package temps, motherboard VRM heatsink temperature/airflow, and sustained all-core frequencies**; if VRMs run too hot or throttle, lower `PL1/PL2`, shorten `Long Dur Time Window`, or re-enable `SVID Support`.
3. **Idle / transient / S3 sleep testing (most common X99 undervolt failure point)**:
   - **X99 undervolts often pass FPU stress tests yet freeze or reboot during idle, browser launches, or sudden load drops.** Use the PC normally for several hours across idle, light browsing, heavy switching, and S3 sleep/wake cycles (on S3-enabled boards), verifying **`Windows Hardware Errors (WHEA)` stays `0`** in HWiNFO.
   - If you hit a freeze, BSOD, or WHEA error, return to BIOS and **back off Core / CLR undervolt by `5–10 mV`** (e.g. `-65 mV → -55 mV`) and re-test.
4. **Submit a check-in**: Once verified stable, copy the anonymized summary from `运行态诊断.bat` and click **Check-in** in the table above to share your results.

---

<a id="warnings"></a>

### ⚠️ Notes & Warnings

> [!CAUTION]
> **1. Board Revision, PCB Markings & `$FID` Compatibility (Applies to All X99 Boards)**
> Chinese X99 motherboards with the same model name often change VRM PWMs, Super-I/O chips, LAN controllers, chipsets (C612 / X99 / B85 / H81 / Q87), or memory types (DDR3 / DDR4) across production revisions. **Before flashing, always verify your exact PCB silk-screen model & revision, memory type (DDR3 vs. DDR4), single vs. dual-socket layout, and stock `$FID` / BIOS date** — never cross-flash blindly by listing name:
> - **Incompatible hardware revisions under the same name**: e.g., HUANANZHI `X99-TF` (the V3.0 build is verified on V3.0 / V1.1 only, requires stock BIOS batch and `$FID` checks on V1.0 / V2.0 and must never be used on V6.0 / V7.0), `X99-T8` (`V2.0` vs. `V6.0`), and `X99-AD3` (10-phase `V1/V2` vs. 6-phase `V3.0`); KOENAO `X99-EV3` (`V1.23` / `V1.51` / `V2.0` use distinct bases) and `ZX-X99D3 V2.0` (distinguish `X99D3201` batches); JGINYUE `X99M-PLUS` (strictly separate `D3` vs. `D4` and `V3.1-V4.0` / `V4.1-V4.2` / `V5.X`).
> - **Different models sharing the same `$FID`**: Some same-vendor boards share an identical `$FID` (e.g., `G3X99916` on `F8 V5.0 / T8 V2.0 / TF V3.0`; `HN368001` on `T8 V6.0 / TF V6.0`; `X9MP2009` on JGINYUE `X99M-PLUS D3 V4.1 / D4 V4.1`). Always verify against the physical PCB silk-screen and each board directory's README.
>
> **2. Flashing & Backup Best Practices**
> - Flashing custom BIOS firmware carries inherent risk. **Always back up your original SPI flash first**; for `⚠️ Untested` boards, having an external SPI programmer (e.g., CH341A) on hand is strongly recommended.
> - **Use `一键刷写BIOS.bat` only on supported boards that boot normally** (flashes only the 8 MB BIOS region while preserving IFD / Intel ME / MAC, with read-only environment pre-check, 8 MB partition guard, and SHA-256 read-back verification). Clear CMOS or load Optimized Defaults in BIOS after cross-version upgrades.
>
> **3. ⚡ v5.6 Power Limit Defaults & VRM Safety Warning (Mandatory Read)**
> - `v5.6` **sweet-spot builds** (incl. Gigabyte `v5.5`) default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), **`PL1 Time Window (Tau) = 56 s`**, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`. **`*_DEF` companion builds keep `0 mV` and default `OverClocking Feature = Disabled` (114/116, skipping `ApplyPowerLimit` and retaining stock limits, with `Tau = 1 s` on 115/116).** Note that all 116/116 `*_DEF_8M.bin` images still have `Long Pwr Limit Ovrd = 1 (Enabled)` internally — after manually enabling `OverClocking Feature`, set it to `Disabled` if you want strict **`1.0x / 1.2x TDP`**. On X99 boards with weak VRM cooling, no direct VRM airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF` and leave OC off) and never blindly disable SVID for prolonged stress testing!

<a id="rebar-compat"></a>

### 🖥️ GPU Resizable BAR & Pure UEFI (CSM Disabled) Compatibility

> **Which Build Should You Flash?**:
> - **Only if your OS drive is confirmed GPT (pure-UEFI boot) and your GPU supports UEFI GOP + Above 4G/ReBAR**: Flash the **Sweet-Spot primary build** directly (ships ready with pure UEFI, native ReBAR, and tuned defaults).
> - **Legacy MBR OS drives MUST use `_DEF`!** If your OS uses MBR (Legacy boot), your GPU lacks UEFI GOP / ReBAR (e.g. R9 390, legacy/mining cards), or you are unsure about your partition style/GPU setup, **flash the "Stock Defaults Preserved" `_DEF` companion build first** (`*_DEF.ROM` / `*_DEF_8M.bin`, keeping stock CSM and 4G/ReBAR off) to guarantee safe boot, then adjust settings manually as needed.

If you encounter **no display / black screen at boot** or **GPU-Z reports Resizable BAR disabled**, check the two tables below before assuming a motherboard BIOS issue:

#### 1. Which GPUs Do NOT Support Resizable BAR?

> **Hard Prerequisites**: Resizable BAR requires **`CSM = Disabled`** + **`Above 4G Decoding = Enabled`** + **GPT pure-UEFI boot** + **GPU hardware & VBIOS support**. **If you manually enable CSM in BIOS, GPU-Z will always report `Resizable BAR: Disabled`** (click the `Resizable BAR` value in GPU-Z to inspect which requirement shows `No`).

| Vendor | Typical Models & Notes | Status |
| :--- | :--- | :--- |
| **NVIDIA** | **RTX 20 series and all older GPUs** (Turing `RTX 20xx / GTX 16xx`, Pascal `GTX 10xx`, Maxwell `GTX 9xx`, etc.); **mining / compute cards** (such as **CMP 30HX / 40HX / 50HX**, `P106 / P104 / P102`, `Tesla P40 / M40`, etc.) — their VBIOS lacks ReBAR capability, so GPU-Z reports a BIOS/VBIOS limitation | ❌ Unsupported |
| **NVIDIA** | **Early launch RTX 30 series cards** (certain early RTX 3060 Ti / 3070 / 3080 / 3090 units) require an official vendor VBIOS update; **RTX 3060 / 40 / 50 series** support ReBAR out of the box | ⚠️ VBIOS Update Needed |
| **AMD** | **RX 6000 / 7000 / 9000 series (RDNA 2+)** have full native support; **RX 5000 series (RDNA 1)** requires recent drivers and VBIOS | ✅ Native Support |
| **AMD** | **RX 400 / 500 series (Polaris, e.g. RX 580) & Vega** depend on vendor VBIOS (some retail cards work; many mining VBIOS mods do not); **R9 300 / HD 7000 and older** are unsupported | ⚠️ Card-Dependent / Unsupported |
| **Intel** | **Arc A / B series** natively support ReBAR and rely heavily on it for performance | ✅ Strongly Recommended |

#### 2. Which GPUs / Setups Often Boot to a Black Screen with CSM Disabled?

| Scenario | Typical Examples | Cause | Recommended Action |
| :--- | :--- | :--- | :--- |
| **Legacy GPUs without UEFI GOP** | GTX 600 / early GTX 700 (e.g. GTX 650/660/760), early HD 7000 / R7 / R9 | Legacy-only VBIOS has no UEFI GOP output when CSM is disabled | Use an [SPI programmer](#spi-recovery) with the matching full `*_DEF.ROM` or the original full-chip backup. |
| **Mining / Modded-VBIOS GPUs** | **CMP 30HX / 40HX / 50HX**, `P106 / P104`, RX 470/570/580/590 with mining/modded VBIOS | Missing, stripped, or broken UEFI GOP module (many compute/mining cards have no display outputs) | Check for a physical video output and try a GOP display card. If the board still fails to boot, use an [SPI programmer](#spi-recovery) with the full `*_DEF.ROM` or original full-chip backup. |
| **Mixed Dual-GPU (Display GPU + Compute Card)** | **AMD display GPU + CMP 40HX / P104 compute card** | If the compute card is in the primary PCIe x16 slot (initialized first), pure UEFI with CSM disabled may fail to find GOP output and boot to a black screen; once booted, GPU-Z showing **ReBAR `Enabled` on the AMD display GPU while the 40HX reports disabled due to BIOS** is normal | **Place the UEFI-GOP display GPU in the primary PCIe x16 slot and the 40HX/compute card in a secondary slot**; the 40HX warning is caused by the 40HX VBIOS itself lacking ReBAR, not a motherboard BIOS bug |
| **Older NVIDIA DP Firmware** | GTX 700 / 900 / 10 series (Maxwell / Pascal) and a few early 20-series cards over **DisplayPort 1.3/1.4** | Black screen over DP with CSM disabled (no BIOS logo), while **HDMI works** | Boot via **HDMI / DVI**, run NVIDIA's official [DisplayPort Firmware Update Tool](https://www.nvidia.com/en-us/drivers/nv-uefi-update-x64/), then switch back to DP; see the [portal troubleshooting guide](https://snow930.github.io/guides/04-troubleshooting-recovery/) for full steps |
| **Legacy MBR OS Drive** | Windows installation migrated from Legacy BIOS + MBR | No UEFI boot entry exists when CSM is disabled | If BIOS is accessible, disable 4G/ReBAR, enable CSM and set storage to Legacy. If startup still fails, follow the [SPI recovery steps](#spi-recovery). |

> **If the screen stays black or POST hangs after flashing**, follow the [full-chip recovery steps](#spi-recovery). Check the MD5, use an SPI programmer to write the matching full image or original full-chip backup, verify the readback and clear CMOS with power off.

> [!WARNING]
> **Prevent Garbled Chinese BIOS Text (Read if using `_DEF` or enabling CSM)**: **Never enable `Above 4G Decoding` while `Video = Legacy`**! Enabling `CSM + Video = Legacy + Above 4G` together maps modern GPUs' 64-bit VRAM BAR above 4 GB, causing Legacy VBE initialization to fail and fall back to 80×25 plain text mode (turning the localized Chinese BIOS UI into full-screen garbled characters). If your modern UEFI-GOP GPU needs 4G/ReBAR, flash the Sweet-Spot primary build and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep `Above 4G Decoding` disabled under `_DEF`. If garbled text has already occurred, power off and clear CMOS to recover.

---

## ❤️ Support This Project

If this project has been useful to you, you may optionally support its continued development. Contributions help with firmware research, hardware testing, compatibility verification, bilingual documentation, and maintenance.

<p align="center"><a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/Afdian-Support-946CE6?style=for-the-badge" alt="Afdian"/></a></p>

### WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="WeChat Pay donation QR code"/></p>
<p align="center"><sub>Scan to support voluntarily</sub></p>

**All BIOS files and project resources remain freely accessible. Donations are entirely voluntary and do not grant additional downloads, support guarantees, or special privileges.**

Details: [docs/SUPPORT.md](docs/SUPPORT.md).
