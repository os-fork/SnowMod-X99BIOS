<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 Custom BIOS (SnowMod-X99BIOS)</h1>

  <p>🌐 <strong>Bilingual Chinese/English UI</strong> · ⚡ <strong>Dynamic All-Core Turbo &amp; IA/CLR/SA 3-Rail Undervolt</strong> · 🔓 <strong>Hidden Menus Unlocked</strong> · 🚀 <strong>Native ReBAR Out-of-the-Box</strong> · 🛠️ <strong>One-Click Flash Kits</strong></p>

  <p>
    <strong>Series</strong>: <strong>Snow X99</strong> ｜ <strong>GitHub</strong>: <a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>Portal</strong>: <a href="https://snow930.github.io/">snow930.github.io</a> (<a href="https://snow930.github.io/boards/">Boards</a> · <a href="https://snow930.github.io/guides/">Guides</a> · <a href="https://snow930.github.io/changelog/">Changelog</a>)<br>
    中文说明: <a href="README.md">README.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20Verify%20%26%20Feedback-Check--in%20Wall-2EA043?style=flat-square" alt="Community Check-in"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20Support-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

**Snow X99** (`SnowMod-X99BIOS`) is a deeply customized open-source BIOS series for Intel LGA2011-3 (X99) motherboards. Built on top of stock or localized vendor BIOS bases, it **eliminates manual external EFI turbo-unlock patching**, allowing you to tune CPU core/ring voltage offsets and overclocking/memory parameters directly in the BIOS Setup UI with one-click flash kits.

---

### ✨ Key Features

* 🌐 **Bilingual Chinese/English UI**: Full bilingual Setup menus; newer and flagship builds (AD3, 2D3, DD31, JGINYUE, KOENAO, etc.) embed a SimSun 16px bitmap font with zero missing glyphs.
* ⚡ **Dynamic Turbo Unlock + 3-Rail IA/CLR/SA Undervolt**: **31 builds** (including all untested boards plus hardware-validated `TF V3R` / `BD3` / `F8`, etc.) default to **`A134C001` v5** (with dual-socket boards `Angxun-X99-DD41-V1.0`, `Jingyue-X99-8D3-2.5G`, `Jingsha-X99-8D3`, `Jingsha-X99-V1.0` pairing `Dd41MpAll` / `J8d3MpAll` / `Js8d3MpAll` companion drivers), enabling direct BIOS-level **IA (Core)**, **CLR (Ring/Cache)**, and **Uncore (SA)** `[-]` negative voltage offsets (`5–110 mV`) plus IFR PL1/PL2 & PCU CSR `0x0A0040E8/EC` power-limit sync. The **8 previously hardware/community-verified boards** (`X99-TF V3.0` initial build, `X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) keep their proven classic **`A134C001`** (`IA/CLR` undervolt) as the primary build to avoid regressions like [Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5); except `X99-QD4` (classic only), the other 7 also provide optional `*_V5_8M.bin` / `*_V5.ROM` variants (⚠️ untested on real hardware).
* 🔓 **Hidden OC & Memory Menus Unlocked**: Exposes `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`, with PCIe ASPM/L1 and memory stability defaults tuned on supported boards.
* 🚀 **Native ReBAR First**: Most builds keep or transplant the native `PciBus` engine linked to `Above 4G Decoding` (no `ReBarState.exe` needed, survives CMOS clear); legacy bases (`X99-TF V3.0` initial build, `X99-PF7`) use `ReBarDxe + ReBarState.exe`.
* 🛠️ **Microcode Cleanup & One-Click Flash Kits**: Newer builds clean redundant Haswell-EP (`0x306F2`) microcode and update the FIT table (preserving Broadwell-EP V4 microcode). Every board directory bundles both 16MB `.ROM` and 8MB `*_8M.bin` images, FPT tools, `*_BIOS_ONLY.bat` / `*_FULL.bat`, `WIN11_MCUPDATE_TOGGLE.bat`, and a `bak/` folder with the stock/base image.

---

### 🚀 3-Step Quick Start

1. **Verify your board**: Click your motherboard model in the table below to check hardware revision notes (**HUANANZHI X99-TF V1/V2/V3 must NEVER cross-flash with V6.0**).
2. **Download the kit**: Click **[Flash Kit]** for your board to download `*-flash-kit.zip` (includes 8MB/16MB images, FPT tools, and the Win11 microcode toggle).
3. **One-click flash**: Extract the archive, **run `*_BIOS_ONLY.bat` as Administrator** (flashes only the 8MB BIOS region — safest, preserves ME/MAC), reboot into BIOS, and load Optimized Defaults.

> ✅ **Player Verification & Feedback**: Flashed successfully or hit an issue? Share your hardware setup, boot status, and test results to help upgrade `⚠️ Untested` boards to `✅ Community-tested`!
> - **Untested Board Check-in Wall (pre-filled templates)**: [https://snow930.github.io/community/#untested-boards-title](https://snow930.github.io/community/#untested-boards-title)
> - **Verification Report / Screenshots & `.zip` Logs (GitHub Discussions)**: [Submit a Check-in Post ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&title=%5BX99+Check-in%5D+Motherboard+Brand+%26+Model+%28%24FID%29&body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A%0A-+FID%3A%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload)
> - **Request New Board Support (attach stock BIOS)**: [Submit Stock BIOS Request ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=ideas&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+Board+Information%0A-+Brand+%26+Model%3A%0A-+FID+%28if+known%29%3A%0A-+PCB+revision+%26+markings+%28please+attach+clear+photos%29%3A%0A-+CPU+%2F+RAM+%2F+GPU+setup%3A%0A%0A%23%23+Stock+BIOS%0A-+Stock+BIOS+version+%26+download+URL%3A%0A-+Stock+BIOS+dump+%28package+as+.zip+and+upload%29%3A%0A-+Current+issues+with+stock+BIOS%3A%0A%0A%23%23+Backup+%26+Adaptation+Request%0A-+Full+SPI+programmer+backup+ready%3F%3A%0A-+Backup+archive+%28.zip%2C+always+keep+a+stock+backup+before+flashing%29%3A%0A-+Requested+features%3A%0A-+Additional+notes+%26+logs%3A) ｜ **Bug Reports**: [Open a GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **Interactive Firmware Hub & Guides**: [Board Catalog](https://snow930.github.io/boards/) · [Flashing Guides](https://snow930.github.io/guides/) · [Changelog](https://snow930.github.io/changelog/)

---

### 🏷️ Naming & Conventions

All version labels in this repository (`V3.0` / `V3R` / …) refer to **this repository's modded builds**, not factory vendor revisions:

* **Firmware images**: `<BoardCode>ZH[_Ver].ROM` (full 16MB) and `<BoardCode>ZH[_Ver]_8M.bin` (8MB BIOS region only, recommended), e.g., `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`.
  * **Stock-Defaults Variant (`*_DEF.ROM` / `*_DEF_8M.bin`)**: All 38 boards also ship a companion **`_DEF`** variant — preserving 100% of modded features (bilingual UI + SimSun 16px font, `A134C001`/dual-socket undervolt, `0x306F2` microcode cleanup, native ReBAR, hidden menu unlocks) while **restoring all 4 default storages to stock defaults** (CSM Enabled, Above 4G/ReBAR Disabled, etc.) for **legacy GPUs without UEFI GOP** that fail to display when CSM is disabled. Both Windows and DOS flash scripts provide interactive variant selection.
* **Flash kits**: `X99-<Model>-flash-kit.zip` (`*_BIOS_ONLY.bat` flashes the 8MB BIOS region; `*_FULL.bat` / `FLASH_WINDOWS.bat` flashes full 16MB).
* **ReBAR modes**:
  * **Native (no tool)**: Native `PciBus` engine, automatically active when `Above 4G Decoding` is enabled.
  * **ReBarDxe + tool**: External DXE driver; re-run `ReBarState.exe` after clearing CMOS.
* **Stock / Base BIOS (`bak/`)**: Every board directory's `bak/` folder stores the stock/base BIOS used for IFD/ME verification and rollback.

---

### 📋 Supported Motherboards (10 Brands / 38 Models)

#### HUANANZHI (9)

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
      <td>⭐ <a href="Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md"><strong>X99-TF V3.0</strong> (V3R Native · recommended for TF V1/V2/V3 · ported V6.0 native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Hardware-verified</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-TF+V3.0+%28Huananzhi-X99-TF-V3.0-ReBAR-Native%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-TF+V3.0%0A-+FID%3A+Huananzhi-X99-TF-V3.0-ReBAR-Native%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-tf-v3-0-rebar-native%2F%0A-+Notes%3A+%E5%8D%8E%E5%8D%97+X99-TF+V1%2FV2%2FV3+%E4%B8%8E+V6.0+%E7%A1%AC%E4%BB%B6%E8%AE%BE%E8%AE%A1%E4%B8%8D%E5%90%8C%EF%BC%8C%E4%B8%A5%E7%A6%81%E4%BA%92%E5%88%B7%EF%BC%9B%E8%AF%B7%E6%8C%89+PCB+%E7%89%88%E6%9C%AC%E9%80%89%E6%8B%A9%E4%B8%93%E7%94%A8%E6%96%B9%E6%A1%88%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-T8+GAMING+V6.0+%28Huananzhi-X99-T8-V6.0%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-T8+GAMING+V6.0%0A-+FID%3A+Huananzhi-X99-T8-V6.0%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-t8-v6-0%2F%0A-+Notes%3A+%E5%8D%8E%E5%8D%97+X99-TF+V1%2FV2%2FV3+%E4%B8%8E+V6.0+%E7%A1%AC%E4%BB%B6%E8%AE%BE%E8%AE%A1%E4%B8%8D%E5%90%8C%EF%BC%8C%E4%B8%A5%E7%A6%81%E4%BA%92%E5%88%B7%EF%BC%9B%E8%AF%B7%E6%8C%89+PCB+%E7%89%88%E6%9C%AC%E9%80%89%E6%8B%A9%E4%B8%93%E7%94%A8%E6%96%B9%E6%A1%88%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README.md"><strong>X99-T8 GAMING V2.0</strong> (Legacy initial build · <code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-T8+GAMING+V2.0+%28G3X99916%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-T8+GAMING+V2.0%0A-+FID%3A+G3X99916%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-t8-v2-0%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README.md"><strong>X99-AD3</strong> (10-phase VRM, V1/V2/V4.4 · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-AD3+%28X9AD3008%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-AD3%0A-+FID%3A+X9AD3008%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-ad3%2F%0A-+Notes%3A+X99-AD3+V1%2FV2%EF%BC%8810+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8E+V3.0%EF%BC%886+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8D%E5%8F%AF%E4%BA%92%E5%88%B7%EF%BC%8C%E8%AF%B7%E6%A0%B8%E5%AF%B9+PCB+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%BE%9B%E7%94%B5%E8%A7%84%E6%A0%BC%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README.md"><strong>X99-AD3 V3.0</strong> (6-phase VRM · <code>X9AD3010</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-AD3+V3.0+%28X9AD3010%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-AD3+V3.0%0A-+FID%3A+X9AD3010%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-ad3-v3-0%2F%0A-+Notes%3A+X99-AD3+V1%2FV2%EF%BC%8810+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8E+V3.0%EF%BC%886+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8D%E5%8F%AF%E4%BA%92%E5%88%B7%EF%BC%8C%E8%AF%B7%E6%A0%B8%E5%AF%B9+PCB+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%BE%9B%E7%94%B5%E8%A7%84%E6%A0%BC%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README.md"><strong>X99-BD3</strong> (<code>V1.35</code> / <code>X9BD3011</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-BD3+%28X9BD3011%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-BD3%0A-+FID%3A+X9BD3011%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-bd3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4/README.md"><strong>X99-QD4 V1.0</strong> (<code>H81X9903</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-QD4+V1.0+%28H81X9903%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-QD4+V1.0%0A-+FID%3A+H81X9903%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-qd4%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README.md"><strong>X99-F8 V5.0</strong> (<code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-F8+V5.0+%28G3X99916%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-F8+V5.0%0A-+FID%3A+G3X99916%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-f8-v5-0%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README.md"><strong>X99-CD4 GAMING V1.0</strong> (<code>X9CD4002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Huananzhi+X99-CD4+GAMING+V1.0+%28X9CD4002%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Huananzhi+X99-CD4+GAMING+V1.0%0A-+FID%3A+X9CD4002%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-cd4-gaming%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JGINYUE (9)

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
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README.md"><strong>X99M-PLUS D4 V4.1</strong> (<code>X9MP2009</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M-PLUS+D4+V4.1+%28X9MP2009%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M-PLUS+D4+V4.1%0A-+FID%3A+X9MP2009%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d4-v4-1%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M-PLUS+D4+V5.X+%28X9MP2014%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M-PLUS+D4+V5.X%0A-+FID%3A+X9MP2014%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d4-v5-x%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong> (<code>X9MP2004</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M-PLUS+D3+V3.1+%2F+V4.0+%28X9MP2004%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M-PLUS+D3+V3.1+%2F+V4.0%0A-+FID%3A+X9MP2004%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d3-v4-0%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong> (<code>X9MP2009</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M-PLUS+D3+V4.1+%2F+V4.2+%28X9MP2009%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M-PLUS+D3+V4.1+%2F+V4.2%0A-+FID%3A+X9MP2009%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d3-v4-1%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README.md"><strong>X99-8D3 / 2.5G</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99-8D3+%2F+2.5G+%28Jingyue-X99-8D3-2.5G%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99-8D3+%2F+2.5G%0A-+FID%3A+Jingyue-X99-8D3-2.5G%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99-8d3-2-5g%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong> (D4 compatible)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99-TI+D3+PLUS+%2F+TI+D4+PLUS+%28Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99-TI+D3+PLUS+%2F+TI+D4+PLUS%0A-+FID%3A+Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99-ti-d3-plus-ti-d4-plus%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M+GAMING+D3%2FARGB+%28X9MPS007%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M+GAMING+D3%2FARGB%0A-+FID%3A+X9MPS007%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-gaming-d3-argb%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README.md"><strong>X99M GAMING D4</strong> (<code>X9MPA002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M+GAMING+D4+%28X9MPA002%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M+GAMING+D4%0A-+FID%3A+X9MPA002%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-gaming-d4%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README.md"><strong>X99M-H D3</strong> (<code>X99H8816</code> · relocated native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Jingyue+X99M-H+D3+%28X99H8816%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Jingyue+X99M-H+D3%0A-+FID%3A+X99H8816%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-h-d3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### ANGXUN (7)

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
      <td><a href="Angxun-X99-XD3/README.md"><strong>X99-XD3</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-XD3+%28X9XD3003%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-XD3%0A-+FID%3A+X9XD3003%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-xd3%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.02/README.md"><strong>X99-2D3 V1.02</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-2D3+V1.02+%28X92D3006%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-2D3+V1.02%0A-+FID%3A+X92D3006%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-2d3-v1-02%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README.md"><strong>X99-DD31 V1.1</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-DD31+V1.1+%28X9D31005%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-DD31+V1.1%0A-+FID%3A+X9D31005%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-dd31-v1-1%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README.md"><strong>X99-DD41 V1.0</strong> (Dual-Socket / <code>X9D41005</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Not hardware-validated</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-DD41+V1.0+%28X9D41005%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-DD41+V1.0%0A-+FID%3A+X9D41005%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-dd41-v1-0%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README.md"><strong>X99-P8D3</strong> (<code>V2.2</code> / <code>XP8D3005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-P8D3+%28XP8D3005%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-P8D3%0A-+FID%3A+XP8D3005%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-p8d3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3/README.md"><strong>X99-P3</strong> (<code>V5.23</code> / <code>X99P3005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99-P3+%28X99P3005%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99-P3%0A-+FID%3A+X99P3005%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-p3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README.md"><strong>X99M-DM3 V3.2</strong> (<code>X9DM3008</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+Angxun+X99M-DM3+V3.2+%28X9DM3008%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+Angxun+X99M-DM3+V3.2%0A-+FID%3A+X9DM3008%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99m-dm3-v3-2%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### KOENAO (3)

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
      <td><a href="Koenao-X99D4M4/README.md"><strong>X99D4M4</strong> (<code>ZX-X99D4M4 V1.13</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+KOENAO+X99D4M4+%28X99M4004%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+KOENAO+X99D4M4%0A-+FID%3A+X99M4004%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99d4m4%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README.md"><strong>X99-EV3</strong> (<code>ZX-99EV3 V1.51</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+KOENAO+X99-EV3+%28A9EV3403%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+KOENAO+X99-EV3%0A-+FID%3A+A9EV3403%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99-ev3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README.md"><strong>X99-D3M4</strong> (<code>X99M4005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+KOENAO+X99-D3M4+%28X99M4005%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+KOENAO+X99-D3M4%0A-+FID%3A+X99M4005%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99-d3m4%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JINGSHA (3)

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
      <td><a href="Jingsha-X99-8D3/README.md"><strong>X99-8D3</strong> (Dual-Socket / <code>KLX99017</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+JINGSHA+X99-8D3+%28KLX99017%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+JINGSHA+X99-8D3%0A-+FID%3A+KLX99017%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-8d3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README.md"><strong>X99-D8I+</strong> (<code>X99-D007</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+JINGSHA+X99-D8I%2B+%28X99-D007%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+JINGSHA+X99-D8I%2B%0A-+FID%3A+X99-D007%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-d8i-plus%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README.md"><strong>X99 V1.0</strong> (<code>KLX99018</code> · same-source ReBAR + <code>Js8d3MpAll</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+JINGSHA+X99+V1.0+%28KLX99018%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+JINGSHA+X99+V1.0%0A-+FID%3A+KLX99018%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-v1-0%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### HSGM (1)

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
      <td><a href="HSGM-X99-PF7/README.md"><strong>X99-PF7</strong> (NATIVE build, same-source ReBAR)</a></td>
      <td>Native (no tool) / ReBarDxe</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+HSGM+X99-PF7+%28HSGM-X99-PF7%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+HSGM+X99-PF7%0A-+FID%3A+HSGM-X99-PF7%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fhsgm-x99-pf7%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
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
      <td><a href="Kingbox-X99-Ultra-D4/README.md"><strong>X99 Ultra D4</strong> (<code>X9UD4001</code> · 8MB BIOS Region only)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+KINGBOX+X99+Ultra+D4+%28X9UD4001%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+KINGBOX+X99+Ultra+D4%0A-+FID%3A+X9UD4001%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fkingbox-x99-ultra-d4%2F%0A-+Notes%3A+%E6%9C%AC%E6%96%B9%E6%A1%88%E4%BB%85%E6%8F%90%E4%BE%9B+8MB+%E7%BA%AF+BIOS+%E5%8C%BA%EF%BC%8C%E6%97%A0+16MB+%E6%95%B4%E7%89%87+ROM%EF%BC%9B%E8%AF%B7%E4%BB%85%E4%BD%BF%E7%94%A8+*_BIOS_ONLY.bat%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-D3/README.md"><strong>X99 D3</strong> (<code>X9UD3001</code> · 8MB BIOS Region only)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/Kingbox-X99-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+KINGBOX+X99+D3+%28X9UD3001%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+KINGBOX+X99+D3%0A-+FID%3A+X9UD3001%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fkingbox-x99-d3%2F%0A-+Notes%3A+%E6%9C%AC%E6%96%B9%E6%A1%88%E4%BB%85%E6%8F%90%E4%BE%9B+8MB+%E7%BA%AF+BIOS+%E5%8C%BA%EF%BC%8C%E6%97%A0+16MB+%E6%95%B4%E7%89%87+ROM%EF%BC%9B%E8%AF%B7%E4%BB%85%E4%BD%BF%E7%94%A8+*_BIOS_ONLY.bat%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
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
      <td><a href="Soyo-X99E-D3/README.md"><strong>SY-X99E-D3</strong> (<code>X9P31003</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+SOYO+SY-X99E-D3+%28X9P31003%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+SOYO+SY-X99E-D3%0A-+FID%3A+X9P31003%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fsoyo-x99e-d3%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### MACHINIST (2)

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
      <td><a href="Juxieshi-X99-K9/README.md"><strong>X99-K9 D4</strong> (<code>X9XK9008</code> / <code>V5.2</code> · FIT pointer fix)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+MACHINIST+X99-K9+D4+%28X9XK9008%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+MACHINIST+X99-K9+D4%0A-+FID%3A+X9XK9008%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjuxieshi-x99-k9%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README.md"><strong>F-X9D-D4</strong> (<code>FX9D1001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+MACHINIST+F-X9D-D4+%28FX9D1001%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+MACHINIST+F-X9D-D4%0A-+FID%3A+FX9D1001%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Fjuxieshi-f-x9d-d4%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### aigo (1)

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
      <td><a href="Aigo-X99-D3MAX/README.md"><strong>X99-D3MAX</strong> (<code>X9MD3001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+Check-in%5D+aigo+X99-D3MAX+%28X9MD3001%29&amp;body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A+aigo+X99-D3MAX%0A-+FID%3A+X9MD3001%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2Faigo-x99-d3max%2F%0A-+Notes%3A+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload">Check-in</a></td>
    </tr>
  </tbody>
</table>

> **Test status legend**: `Hardware-verified` = flashed and validated by the author on real hardware; `Community-tested` = confirmed by Bilibili / community members on real hardware; `Untested` = no hardware feedback yet.  
> 📢 **Community Check-in Welcome**: If you flashed any `⚠️ Untested` (or other) build on real hardware, please report your CPU/RAM/GPU setup and results (boot, turbo, undervolt, ReBAR) on the **[Check-in Wall](https://snow930.github.io/community/#untested-boards-title)** or **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** so we can mark it as `✅ Community-tested`!

<details>
<summary>🔍 Expand: Detailed base images, microcode, direct image links, and tuning notes</summary>

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native** (`V3R`) — [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md), images `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- Board: HUANANZHI X99-TF V3.0 Motherboard
- Download: [8MB image][V3R-8M] · [16MB image][V3R-16M] · [Flash Kit][V3R-KIT]
- Base: `TFV30JX.bin` + `PciBus` transplanted from stock `TFV60`; E5 v4 microcode kept at `0x0B000038`
- ReBAR: native engine, active at boot; dedicated toggle under `Advanced → PCI Subsystem Settings`, no `ReBarState.exe`
- Highlights: keeps V3.0's UNDI LAN / NVMe / NCT5532D fan-and-temperature stack, upgraded to **SnowMod v5** (`A134C001` v5 IA/CLR/SA 3-domain `5–110 mV` undervolt with `[-]` default prefix, IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` sync, `PpmInitialize` 3-site bypass, `Form 0x3C0`/`CPU C State` unlocked; hardware-verified `TFV3RA134Dg = 0x000013BE`), and syncs V6.0's PCIe L1/ASPM and memory stability defaults

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md), images `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V6.0 Motherboard
- Download: [8MB image][T8-8M] · [16MB image][T8-16M] · [Flash Kit][T8-KIT] (⚠️ untested on real hardware)
- Base: stock `T8V60.bin` (2026-04-17); E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: X99-T8 V6.0 specific kit, ships the updated `fparts.txt`, keeps stock `X99-T8` DMI, `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched), hidden OC/Memory menus unhidden

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md), images `AD3ZH.ROM` / `AD3ZH_8M.bin`
- Board: HUANANZHI X99-AD3 (10-phase VRM, V1/V2/V4.4) Motherboard
- Download: [8MB image][AD3-8M] · [16MB image][AD3-16M] · [Flash Kit][AD3-KIT] (✅ community-tested: OC/turbo, native ReBAR & memory timing override verified)
- Base: stock `AD3V44.bin` (2023-03-01, `$FID = X9AD3008`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `AD3V44.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CB`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md), images `XD3ZH.ROM` / `XD3ZH_8M.bin`
- Board: ANGXUN X99-XD3 Motherboard
- Download: [8MB image][XD3-8M] · [16MB image][XD3-16M] · [Flash Kit][XD3-KIT]
- Base: localized `X9XD3003_ZH_16M.bin` (V2.11); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17EC`, IA/CLR undervolt) + native ReBAR + hidden OC/Memory menus unhidden; optional `XD3ZH_V5.ROM` / `XD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README.md), images `2D3ZH.ROM` / `2D3ZH_8M.bin`
- Board: ANGXUN X99-2D3 V1.02 Motherboard
- Download: [8MB image][2D3-8M] · [16MB image][2D3-16M] · [Flash Kit][2D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X92D3006.bin` (V1.02 TPM, 2026-07-08); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory menus unhidden

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md), images `DD31ZH.ROM` / `DD31ZH_8M.bin`
- Board: ANGXUN X99-DD31 V1.1 Dual-Socket Motherboard
- Download: [8MB image][DD31-8M] · [16MB image][DD31-16M] · [Flash Kit][DD31-KIT]
- Base: stock `X9D31005.bin` (V1.1, 2026-01-23); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + primary image keeps community-tested classic `A134C001` & `Dd31MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; community dual E5-2696 v3 with 3 cores disabled & -70 mV verified at all-core ~3.6 GHz on both sockets in Proxmox VE) + hidden OC/Memory menus unhidden; optional `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin` (`A134C001` v5 + `Dd31MpAll_v5` 3-rail IA/CLR/SA undervolt & dual-socket PCU CSR, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README.md), images `DD41ZH.ROM` / `DD41ZH_8M.bin`
- Board: ANGXUN X99-DD41 V1.0 Dual-Socket Motherboard (`$FID = X9D41005`)
- Download: [8MB image][DD41-8M] · [16MB image][DD41-16M] · [Flash Kit][DD41-KIT] (⚠️ not yet hardware-validated)
- Base: stock `X9D41005.bin` (V1.0, 2024-06-02); `0x306F2 rev 0x3D` removed with forward-compaction and `FIT` update (`MPDT` preserved); E5 v4 microcode kept at `0x0B000038`
- ReBAR: same-source port of the ANGXUN X99-DD31 native `PciBus` (`GetPolicy` relocated for `Setup` `0x7E→0x7D` plus 33 field offsets shifted by `-1`; ReBAR bound to `Above 4G Decoding` — no separate ReBAR item in the menu is by design, no `ReBarState.exe` needed)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` v5 & `Dd41MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; IA/CLR/SA three-rail `[-]` offsets 5–110 mV + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC/Memory menus unhidden + four-way default sync

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md), images `PF7ZH.ROM` / `PF7ZH_8M.bin` (`ReBarDxe`) & `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin` (native `PciBus`)
- Board: HSGM X99-PF7 Motherboard
- Download: [8MB image][PF7-8M] · [16MB image][PF7-16M] · [Flash Kit][PF7-KIT]
- Base: localized `火神革命X99_PF7_ZH_16M.rom` (2021-06-28); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `PF7ZH_NATIVE` transplants same-source native `PciBus` bound to `Above 4G` (no `ReBarState.exe`, ⚠️ untested on real hardware); `PF7ZH` retains `ReBarDxe` + `ReBarState.exe` (re-run after clearing CMOS)
- Highlights: TF V3.0 / V3R-style mod set (primary images keep community-tested classic `A134C001` `IntelSetup=0x17CB` with IA/CLR undervolt + dual ReBAR options); optional `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md), images `X99MZH.ROM` / `X99MZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V5.X Motherboard
- Download: [8MB image][X99M-8M] · [16MB image][X99M-16M] · [Flash Kit][X99M-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-06-14 package (`$FID = X9MP2014`, microcode/FIT cleanup synced from `JX_BIOS.bin`); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed -30 mV driver + hidden OC/Memory menus unhidden + ASPM/L1 disabled by default

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README.md), images `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V3.1 / V4.0 Motherboard (`$FID = X9MP2004`)
- Download: [8MB image][X99MD3-V40-8M] · [16MB image][X99MD3-V40-16M] · [Flash Kit][X99MD3-V40-KIT] (⚠️ untested on real hardware)
- Base: stock `X9D33104.bin` (2022-02-23, `$FID = X9MP2004`, SMBIOS `V3.1`); fixed stale `FIT[3..4]` pointers while preserving `MPDT` and E5 v4 `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (918 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, replacing `XFModE5-30Dxe`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + unlocked hidden OC & `0x0081` memory timings (`$SPF` `+15` shifted) + 4-store defaults synced

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md), images `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V4.1/V4.2 Motherboard
- Download: [8MB image][X99MD3-8M] · [16MB image][X99MD3-16M] · [Flash Kit][X99MD3-KIT] (✅ community-tested: V4.2 verified out-of-the-box native ReBAR)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-07-03 package (`$FID = X9MP2009`, SMBIOS `V4.2`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `JGINYUE_X99M.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CB`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `X99MD3ZH_V5.ROM` / `X99MD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md), images `8D3ZH.ROM` / `8D3ZH_8M.bin`
- Board: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard
- Download: [8MB image][8D3-8M] · [16MB image][8D3-16M] · [Flash Kit][8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `J9984301.bin` (2024-09-20); `0x306F2` microcode removed with FIT updated, E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` v5 & `J8d3MpAll` v5 dual-socket dynamic turbo/undervolt (`IntelSetup=0x17C5`, 3-rail IA/CLR/SA `[-]` undervolt + dual-socket PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory menus unhidden

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md), images `TID3ZH.ROM` / `TID3ZH_8M.bin`
- Board: JGINYUE X99-TI D3 PLUS Motherboard (compatible with X99-TI D4 PLUS: the D4 PLUS can flash this D3 PLUS build and run normally)
- Download: [8MB image][TID3-8M] · [16MB image][TID3-16M] · [Flash Kit][TID3-KIT] (✅ community-tested: verified on TI D3 PLUS; community also reports TI D4 PLUS boots normally with this build)
- Base: stock `J99TI302.bin` (2025-08-14, with Secure Boot); `0x306F2 rev 0x43` microcode & `FIT[5]` cleaned, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CA`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README.md), images `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- Board: JGINYUE X99M GAMING D3/ARGB Motherboard (`X9MPS007` / `V3.1`)
- Download: [8MB image][MGD3-8M] · [16MB image][MGD3-16M] · [Flash Kit][MGD3-KIT] (⚠️ untested on real hardware)
- Base: stock `X9MPS007.bin` (2026-03-18, `V3.1`); `0x306F2 rev 0x3D` microcode removed with `FIT` updated (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarDxe` or `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed `Ser8989_DXETurboHack` + unlocked `OverClocking Feature`/`XE Ratio Limit` + 4-store defaults synced

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README.md), images `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- Board: KOENAO X99D4M4 (`ZX-X99D4M4 V1.13` / `X99M4004`) Motherboard
- Download: [8MB image][D4M4-8M] · [16MB image][D4M4-16M] · [Flash Kit][D4M4-KIT] (⚠️ untested on real hardware)
- Base: stock `X99D4M4.ROM` (2023-10-30); `0x306F2 rev 0x43` microcode removed, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README.md), images `EV3ZH.ROM` / `EV3ZH_8M.bin`
- Board: KOENAO / PlexHD X99-EV3 (`ZX-99EV3 V1.51` / `A9EV3403`) Motherboard
- Download: [8MB image][EV3-8M] · [16MB image][EV3-16M] · [Flash Kit][EV3-KIT] (⚠️ untested on real hardware)
- Base: stock `ZX-99EV3_V1.51.rom` (2023-03-31); `0x306F2 rev 0x43` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: native `PciBus` transplanted from `TF_V3R` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `ZX-99EV3_V1.51.rom` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README.md), images `BD3ZH.ROM` / `BD3ZH_8M.bin`
- Board: HUANANZHI X99-BD3 (`V1.35` / `X9BD3011`) Motherboard
- Download: [8MB image][BD3-8M] · [16MB image][BD3-16M] · [Flash Kit][BD3-KIT] (⚠️ untested on real hardware)
- Base: stock `X9BD3011.bin` (2023-11-18); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (915 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked & 4-store defaults synced

**Huananzhi-X99-QD4** — [`Huananzhi-X99-QD4/`](Huananzhi-X99-QD4/README.md), images `QD4ZH.ROM` / `QD4ZH_8M.bin` (`SnowMod-QD4-12`, ✅ Community Tested)
- Board: HUANANZHI X99-QD4 V1.0 (`H81X9903`) Motherboard
- Download: [8MB image][QD4-8M] · [16MB image][QD4-16M] · [Flash Kit][QD4-KIT] (✅ community-verified on `E5-2660 v3` with full turbo & native ReBAR)
- Base: stock `QD4V10.bin` from vendor `X99-QD4V1.022-10-10.rar` (2022-10-10); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: same-source native `PciBus` transplanted from `TF V3R` (the stock `PciBus` is byte-identical to `TF V3.0`/`PF7` and lacks PCIe ExtCap `0x15`, so path B was used); ReBAR policy is bound to `Above 4G Decoding` (`0x1E`) — no separate ReBAR switch in Setup is expected, default enabled with CSM disabled, verify via GPU-Z, no `ReBarState.exe`
- Highlights: full bilingual UI + SimSun 16px bitmap font (918 glyphs, 0 missing) + classic `A134C001` dynamic turbo & IA/CLR `[-]` undervolt + unmodified stock `PpmInitialize` (avoids 1.2 GHz lock) + hidden OC menus unlocked (`0x0081` already open, `$SPF` untouched) & 4-store defaults synced

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README.md), images `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- Board: ANGXUN X99-P8D3 (`V2.2` / `XP8D3005`) Motherboard
- Download: [8MB image][P8D3-8M] · [16MB image][P8D3-16M] · [Flash Kit][P8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `XP8D3005.bin` (2025-12-30); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (919 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked (stock memory timings already accessible)

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README.md), images `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- Board: KOENAO X99-D3M4 (`X99M4005`) Motherboard
- Download: [8MB image][D3M4-8M] · [16MB image][D3M4-16M] · [Flash Kit][D3M4-KIT] (⚠️ untested on real hardware)
- Base: stock `X99D3M4_dump.bin` (2024-03-06); trailing `0x306F2` microcode removed with `FIT`/`MPDT` updated, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (888 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CA`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,187 pointers shifted `+15`)

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README.md), images `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin`
- Board: JINGSHA X99-8D3 Dual-Socket (`KLX99017`) Motherboard
- Download: [8MB image][JS8D3-8M] · [16MB image][JS8D3-16M] · [Flash Kit][JS8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99-8D3.rom` (2019-09-10); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (909 glyphs, 0 missing) + `A134C001` v5 + `Js8d3MpAll` dual-socket companion driver (AP MSR + BSP dual-socket PCU CSR `0x0A0040E8/EC` sync + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,110 pointers shifted `+15`)

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README.md), images `D8IZH.ROM` / `D8IZH_8M.bin`
- Board: JINGSHA X99-D8I+ (`X99-D007`) Motherboard
- Download: [8MB image][D8I-8M] · [16MB image][D8I-16M] · [Flash Kit][D8I-KIT] (⚠️ untested on real hardware)
- Base: stock `Jingsha_X99-D8I-PLUS_orig.rom` (2020-10-17); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (906 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17A4`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,028 pointers shifted `+15`)

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README.md), images `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- Board: HUANANZHI X99-F8 V5.0 (`G3X99916`) Motherboard
- Download: [8MB image][F8V50-8M] · [16MB image][F8V50-16M] · [Flash Kit][F8V50-KIT] (⚠️ untested on real hardware)
- Base: stock `99F8V50.bin` (`G3X99916`, SMBIOS `HUANANZHI / X99-F8 GAMING`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: native `PciBus` transplanted from `TF V3R` and relocated to `Setup[0x1E]` (`Above 4G Decoding`, Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (906 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + 3-layer SnowMod branding + hidden OC menus unlocked & 4-store defaults synced

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README.md), image `KBUD4ZH_8M.bin`
- Board: KINGBOX X99 Ultra D4 (`X9UD4001`, 8MB BIOS Region only)
- Download: [8MB image][KBUD4-8M] · [Flash Kit][KBUD4-KIT] (⚠️ untested on real hardware)
- Base: stock 8MB BIOS-region dump `X9UD4001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D4`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (917 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Kingbox-X99-D3** — [`Kingbox-X99-D3/`](Kingbox-X99-D3/README.md), image `KBD3ZH_8M.bin`
- Board: KINGBOX X99 D3 (`X9UD3001`, 8MB BIOS Region only)
- Download: [8MB image][KBD3-8M] · [Flash Kit][KBD3-KIT] (⚠️ untested on real hardware)
- Base: stock 8MB BIOS-region image `X9UD3001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (913 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README.md), images `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- Board: SOYO SY-X99E-D3 (`X9P31003`)
- Download: [8MB image][X99ED3-8M] · [16MB image][X99ED3-16M] · [Flash Kit][X99ED3-KIT] (⚠️ untested on real hardware)
- Base: stock `x9p31003-soyo.bin` (2025-03-26, SMBIOS `SOYO / X99E-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` both enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (907 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + hidden OC/Memory/RAPL menus unlocked + reverse `Overclocking Lock = 1` + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`1920×1080 8bpp` grayscale logo)

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README.md), images `CD4ZH.ROM` / `CD4ZH_8M.bin`
- Board: HUANANZHI X99-CD4 GAMING V1.0 (`X9CD4002`, 2025-02-12)
- Download: [8MB image][CD4-8M] · [16MB image][CD4-16M] · [Flash Kit][CD4-KIT] (⚠️ untested on real hardware)
- Base: stock production `X9CD4002.bin` (SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (906 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README.md), images `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin`
- Board: HUANANZHI X99-AD3 V3.0 (6-phase VRM, `X9AD3010`, 2023-11-21)
- Download: [8MB image][AD3V3-8M] · [16MB image][AD3V3-16M] · [Flash Kit][AD3V3-KIT] (⚠️ untested on real hardware)
- Base: official `X99AD3-V4.52023-11-21.rar` (`X9AD3010.bin`, SMBIOS `HUANANZHI / X99-AD3 / V4.5`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (907 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README.md), images `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V4.1 (`X9MP2009`, 2022-06-15)
- Download: [8MB image][MD4V41-8M] · [16MB image][MD4V41-16M] · [Flash Kit][MD4V41-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `X9MP2009` native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (910 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + `Platform` IFR OC menu injection & `$SPF` offset shift (+15B, 2,110 entries) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99-P3** — [`Angxun-X99-P3/`](Angxun-X99-P3/README.md), images `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- Board: ANGXUN X99-P3 V5.23 (DDR4, `X99P3005`, 2025-11-05)
- Download: [8MB image][AXP3-8M] · [16MB image][AXP3-16M] · [Flash Kit][AXP3-KIT] (⚠️ untested on real hardware)
- Base: official `X99-P3V5.23_X99_005_2025-11-5.rar` (`X99P3005.bin`, SMBIOS `INTEL / X99-P3 / V5.23`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (910 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README.md), images `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- Board: ANGXUN X99M-DM3 V3.2 (DDR3, `X9DM3008`, 2024-07-19)
- Download: [8MB image][AXDM3-8M] · [16MB image][AXDM3-16M] · [Flash Kit][AXDM3-KIT] (⚠️ untested on real hardware)
- Base: official `X99M_DM3V3.2_008_2024-7-19.rar` (`X9DM3008.bin`, SMBIOS `INTEL / X99-DM3 / V3.2`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (912 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README.md), images `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- Board: MACHINIST X99-K9 D4 (`X9XK9008`, `V5.2`, 2025-05-05)
- Download: [8MB image][K9D4-8M] · [16MB image][K9D4-16M] · [Flash Kit][K9D4-KIT] (⚠️ untested on real hardware)
- Base: stock `X99K9D450.bin` (SMBIOS `MACHINST / X99-K9 / V5.2`); fixed stock `FIT` Type 0x01 `-0x110` pointer offset while preserving `MPDT`
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (911 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README.md), images `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- Board: MACHINIST F-X9D-D4 (`FX9D1001`, `V1.0`, 2026-06-02)
- Download: [8MB image][FX9D4-8M] · [16MB image][FX9D4-16M] · [Flash Kit][FX9D4-KIT] (⚠️ untested on real hardware)
- Base: stock `YBIOS.rom` (SMBIOS `MACHINIST / F-X9D / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (910 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README.md), images `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- Board: aigo X99-D3MAX (DDR3, `X9MD3001`, 2024-11-05)
- Download: [8MB image][D3MAX-8M] · [16MB image][D3MAX-16M] · [Flash Kit][D3MAX-KIT] (⚠️ untested on real hardware)
- Base: stock `fullbackup_020826_115501.bin` (SMBIOS `aigo / X99M D3 MAX / V1.1`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (910 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README.md), images `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V2.0 (Legacy initial DDR3 revision, `G3X99916`, 2022-10-29)
- Download: [8MB image][T8V20-8M] · [16MB image][T8V20-16M] · [Flash Kit][T8V20-KIT] (⚠️ untested on real hardware)
- Base: official `X99-T8V2.022-10-29.rar` (`99T8V20.bin`, SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `G3X99916` (`X99-F8 V5.0`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (921 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README.md), images `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- Board: JGINYUE X99M GAMING D4 (DDR4, `X9MPA002`, 2024-10-09)
- Download: [8MB image][MGD4-8M] · [16MB image][MGD4-16M] · [Flash Kit][MGD4-KIT] (⚠️ untested on real hardware)
- Base: official `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (911 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README.md), images `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- Board: JGINYUE X99M-H D3 (DDR3, `X99H8816`, 2023-07-21)
- Download: [8MB image][MHD3-8M] · [16MB image][MHD3-16M] · [Flash Kit][MHD3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99MHD3HY.rom` (SMBIOS `JGINYUE / X99M-H D3`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: `capstone`-relocated native `PciBus` (`+0x16` offset shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (903 glyphs, 0 missing) + `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README.md), images `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- Board: JINGSHA X99 V1.0 (DDR3/ECC, `KLX99018` 2023 rev, 2023-04-21)
- Download: [8MB image][JSV10-8M] · [16MB image][JSV10-16M] · [Flash Kit][JSV10-KIT] (⚠️ untested on real hardware)
- Base: stock `jingsha_x99_orig.bin` (SMBIOS `X99-D3 / 1.0`); all 3 `0x306F2` microcodes removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `KLX99017` (`Jingsha-X99-8D3`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (914 glyphs, 0 missing) + `A134C001` v5 + `Js8d3MpAll` (1S/2S safe, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

</details>

<!-- Release download links -->
[V3R-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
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
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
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
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/Kingbox-X99-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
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

---

### ⚠️ Notes & Warnings

> **X99-TF Revision Compatibility (Community Practice)**: Based on established community experience, HUANANZHI **X99-TF V1.0 / V2.0 / V3.0** share the same legacy hardware lineage — **V1 and V2 boards can flash V3.0 (and V3.0-based `V3R`) BIOS images** (back up your SPI flash first and prefer the 8 MB BIOS-region script). However, **V1 / V2 / V3 boards must NEVER flash later `V6.0` BIOS images** (and vice versa), as hardware differences will cause no-POST bricks or device loss.

> **Warning**: Always back up your SPI flash before flashing and verify your exact board model (16 MB SPI flash). On X99-TF V3.0 (and legacy V1/V2) boards prefer **`V3R`** ([`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](Huananzhi-X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat), 8 MB BIOS region only); on all other boards, prefer the `*_BIOS_ONLY.bat` in the matching directory.

### 🖥️ GPU Resizable BAR & Pure UEFI (CSM Disabled) Compatibility

> **Which Build Should You Flash?**:
> - **GPU confirmed to support UEFI GOP (with GPT pure-UEFI OS boot)**: Flash the **default primary build** directly (ships ready with pure UEFI, native ReBAR, and tuned defaults).
> - **GPU lacks UEFI GOP (legacy/mining cards), OS uses Legacy MBR, or you are unsure about your GPU/boot setup**: **Prefer the "Stock Defaults Preserved" `_DEF` companion build** (`*_DEF.ROM` / `*_DEF_8M.bin`, keeping stock CSM and factory defaults) to guarantee safe POST first, then adjust settings manually in BIOS as needed.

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
| **Legacy GPUs without UEFI GOP** | GTX 600 / early GTX 700 (e.g. GTX 650/660/760), early HD 7000 / R7 / R9 | Legacy-only VBIOS has no UEFI GOP output when CSM is disabled | Flash the **`_DEF` companion build** (stock defaults preserved), or enable `CSM Support` in the primary build (and disable `Above 4G Decoding` if needed), or flash a GOP-enabled VBIOS |
| **Mining / Modded-VBIOS GPUs** | **CMP 30HX / 40HX / 50HX**, `P106 / P104`, RX 470/570/580/590 with mining/modded VBIOS | Missing, stripped, or broken UEFI GOP module (many compute/mining cards have no display outputs) | Flash the **`_DEF` companion build**, or enable `CSM Support` to POST, or pair with a UEFI GOP display card; note that enabling CSM automatically disables ReBAR |
| **Mixed Dual-GPU (Display GPU + Compute Card)** | **AMD display GPU + CMP 40HX / P104 compute card** | If the compute card is in the primary PCIe x16 slot (initialized first), pure UEFI with CSM disabled may fail to find GOP output and boot to a black screen; once booted, GPU-Z showing **ReBAR `Enabled` on the AMD display GPU while the 40HX reports disabled due to BIOS** is normal | **Place the UEFI-GOP display GPU in the primary PCIe x16 slot and the 40HX/compute card in a secondary slot**; the 40HX warning is caused by the 40HX VBIOS itself lacking ReBAR, not a motherboard BIOS bug |
| **Older NVIDIA DP Firmware** | GTX 700 / 900 / 10 series (Maxwell / Pascal) and a few early 20-series cards over **DisplayPort 1.3/1.4** | Black screen over DP with CSM disabled (no BIOS logo), while **HDMI works** | Boot via **HDMI**, run NVIDIA's official `DisplayPort Firmware Update Tool`, then switch back to DP |
| **Legacy MBR OS Drive** | Windows installation migrated from Legacy BIOS + MBR | No UEFI boot entry exists when CSM is disabled | Flash the **`_DEF` companion build** to keep stock boot compatibility; or boot with CSM enabled, convert the disk losslessly using Windows `mbr2gpt`, then disable CSM |

> **Tip**: In short, **flash the default primary build if your GPU supports UEFI; if your GPU lacks UEFI support or you are unsure of your hardware/boot setup, flash the "Stock Defaults Preserved" `_DEF` companion build (`*_DEF.ROM` / `*_DEF_8M.bin`) first and adjust settings manually in BIOS**. If you already flashed the primary build and get a black screen, try **switching to HDMI** (or moving the GOP display GPU to the primary slot in dual-GPU setups), or enable `CSM Support` in BIOS.

---

## ❤️ Support This Project

If this project has been useful to you, you may optionally support its continued development. Contributions help with firmware research, hardware testing, compatibility verification, bilingual documentation, and maintenance.

<p align="center"><a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/Afdian-Support-946CE6?style=for-the-badge" alt="Afdian"/></a></p>

### WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="WeChat Pay donation QR code"/></p>
<p align="center"><sub>Scan to support voluntarily</sub></p>

**All BIOS files and project resources remain freely accessible. Donations are entirely voluntary and do not grant additional downloads, support guarantees, or special privileges.**

Details: [docs/SUPPORT.md](docs/SUPPORT.md).
