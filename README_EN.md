# HUANANZHI X99-TF Bilingual Modded BIOS Flash Kits (`V3.0` / `V3R` / more boards)

> 中文说明: [README.md](README.md)　[![Latest Release](https://img.shields.io/github/v/release/snow930/X99-Bilingual-Modded-BIOS?style=flat-square&label=release)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/latest) [![Downloads](https://img.shields.io/github/downloads/snow930/X99-Bilingual-Modded-BIOS/total?style=flat-square&label=downloads)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases) [![Last Commit](https://img.shields.io/github/last-commit/snow930/X99-Bilingual-Modded-BIOS?style=flat-square&label=last%20commit)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/commits/main)

> [!NOTE]
> **⭐ Top recommendation: [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md) (`V3R`) — hardware-verified on a real HUANANZHI X99-TF V3.0 board**
> Resizable BAR is **enabled automatically at boot** with no `ReBarState.exe` needed; V3.0's Realtek UNDI LAN, NVMe, and NCT5532D fan/temperature telemetry all work normally. X99-TF V3.0 owners should pick this build first.

This repository provides standalone modded BIOS flash kits for **HUANANZHI X99-TF / X99-T8 / X99-AD3, ANGXUN X99-XD3 / X99-2D3 / X99-DD31, HSGM X99-PF7, JGINYUE X99M-PLUS D4 V5.X / X99M-PLUS D3 V4.1 / X99-8D3/2.5G / X99-TI D3 PLUS, Envinda X99D4M4 / X99-EV3** motherboards, each in its own directory.

> **Naming convention**: every version number in this repository (`V3.0` / `V3R` / …) refers to **this repository's bilingual modded build**, NOT the HUANANZHI factory original (the X99-TF V3.0 factory base image is kept at [`Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin`](Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin)). `V3R` = this repo's **modded `V3.0`** (already carrying localization / all-core OC unlock / voltage offsets / ReBAR) + transplanted V6.0 **Native ReBAR** (R = ReBAR Native), located in [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md), with image prefix `TFZH_V3R_*` — it is **not** "the factory V3.0 with only V6 ReBAR added".

> **Stock / Base BIOS Location (`bak/` folder)**: Except for `Huananzhi-X99-TF-V3.0-ReBAR-Native` (which shares [`Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin`](Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin) as its stock base), **each motherboard directory's `bak/` folder contains the stock (or initial localized base) BIOS file for that specific board used as the base for its modded build**, preserved for byte-level IFD/ME verification and factory rollback recovery.

## At a glance

| Kit | Target board | ReBAR | Tested | Download |
|:--|:--|:--|:--|:--|
| ⭐ **[Huananzhi-X99-TF-V3.0-ReBAR-Native](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md)** | HUANANZHI X99-TF V3.0 Motherboard (`V3R`, community-compatible with V1/V2; NO V6) | Native (no tool) | ✅ Hardware-verified | [Flash Kit][V3R-KIT] |
| **[Huananzhi-X99-TF-V3.0](Huananzhi-X99-TF-V3.0/README_EN.md)** | HUANANZHI X99-TF V3.0 Motherboard (community-compatible with V1/V2; NO V6) | ReBarDxe + tool | ✅ Hardware-verified | [Flash Kit][V30-KIT] |
| **[Huananzhi-X99-T8-V6.0](Huananzhi-X99-T8-V6.0/README.md)** | HUANANZHI X99-T8 GAMING V6.0 Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][T8-KIT] |
| **[Huananzhi-X99-AD3](Huananzhi-X99-AD3/README.md)** | HUANANZHI X99-AD3 (10-phase VRM, V1/V2/V4.4) Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][AD3-KIT] |
| **[Angxun-X99-XD3](Angxun-X99-XD3/README.md)** | ANGXUN X99-XD3 Motherboard | Native (no tool) | ✅ Community-tested | [Flash Kit][XD3-KIT] |
| **[Angxun-X99-2D3-V1.02](Angxun-X99-2D3-V1.02/README.md)** | ANGXUN X99-2D3 V1.02 Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][2D3-KIT] |
| **[Angxun-X99-DD31-V1.1](Angxun-X99-DD31-V1.1/README.md)** | ANGXUN X99-DD31 V1.1 Dual-Socket Motherboard | Native (no tool) | ✅ Community-tested | [Flash Kit][DD31-KIT] |
| **[HSGM-X99-PF7](HSGM-X99-PF7/README.md)** | HSGM X99-PF7 Motherboard | ReBarDxe + tool | ✅ Community-tested | [Flash Kit][PF7-KIT] |
| **[Jingyue-X99M-PLUS-D4-V5.X](Jingyue-X99M-PLUS-D4-V5.X/README.md)** | JGINYUE X99M-PLUS D4 V5.X Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][X99M-KIT] |
| **[Jingyue-X99M-PLUS-D3-V4.1](Jingyue-X99M-PLUS-D3-V4.1/README.md)** | JGINYUE X99M-PLUS D3 V4.1/V4.2 Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][X99MD3-KIT] |
| **[Jingyue-X99-8D3-2.5G](Jingyue-X99-8D3-2.5G/README.md)** | JGINYUE X99-8D3/2.5G Dual-Socket Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][8D3-KIT] |
| **[Jingyue-X99-TI-D3-PLUS](Jingyue-X99-TI-D3-PLUS/README.md)** | JGINYUE X99-TI D3 PLUS Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][TID3-KIT] |
| **[Envinda-X99D4M4](Envinda-X99D4M4/README.md)** | Envinda X99D4M4 (`ZX-X99D4M4 V1.13`) Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][D4M4-KIT] |
| **[Envinda-X99-EV3](Envinda-X99-EV3/README.md)** | Envinda / PlexHD X99-EV3 (`ZX-99EV3 V1.51`) Motherboard | Native (no tool) | ⚠️ Untested | [Flash Kit][EV3-KIT] |

> **One-click flashing**: Download the matching **`*-flash-kit.zip` (complete flash kit, already bundling both 16MB `.ROM` and 8MB `_8M.bin` images, FPT tools, 16MB/8MB flash scripts, and docs)**, extract it, and run the matching `*_BIOS_ONLY.bat` (recommended, 8MB BIOS region only) or `*_FULL.bat` / `FLASH_WINDOWS.bat` (full 16MB) as Administrator — no separate image download required.

> **Test status legend**: `Hardware-verified` = flashed and validated by the author on real hardware; `Community-tested` = confirmed by Bilibili / community members on real hardware; `Untested` = no hardware feedback yet.

<!-- Release download links -->
[V3R-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[V30-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/TFZH_8M.bin
[V30-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/TFZH.ROM
[V30-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/X99-TF-V3.0-flash-kit.zip
[T8-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[PF7-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[X99M-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip

### Kit details

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native** (`V3R`) — [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md), images `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- Board: HUANANZHI X99-TF V3.0 Motherboard
- Base: `TFV30JX.bin` + `PciBus` transplanted from stock `TFV60`; E5 v4 microcode kept at `0x0B000038`
- ReBAR: native engine, active at boot; dedicated toggle under `Advanced → PCI Subsystem Settings`, no `ReBarState.exe`
- Highlights: keeps V3.0's UNDI LAN / NVMe / NCT5532D fan-and-temperature stack and syncs V6.0's PCIe L1/ASPM and memory stability defaults

**Huananzhi-X99-TF-V3.0** — [`Huananzhi-X99-TF-V3.0/`](Huananzhi-X99-TF-V3.0/README_EN.md), images `TFZH.ROM` / `TFZH_8M.bin`
- Board: HUANANZHI X99-TF V3.0 Motherboard
- Base: stock `TFV30JX.bin` (2022-09-16, same-generation base); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `ReBarDxe` + `ReBarState.exe` (re-run the tool after clearing CMOS)
- Status: long-term stability verified; Bilibili feedback reports HUANANZHI X99-8M boots this BIOS fine

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md), images `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V6.0 Motherboard
- Download: [8MB image][T8-8M] · [16MB image][T8-16M] · [Flash Kit][T8-KIT] (⚠️ untested on real hardware)
- Base: stock `T8V60.bin` (2026-04-17); E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: X99-T8 V6.0 specific kit, ships the updated `fparts.txt`, keeps stock `X99-T8` DMI, hidden OC/Memory menus unhidden

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md), images `AD3ZH.ROM` / `AD3ZH_8M.bin`
- Board: HUANANZHI X99-AD3 (10-phase VRM, V1/V2/V4.4) Motherboard
- Download: [8MB image][AD3-8M] · [16MB image][AD3-16M] · [Flash Kit][AD3-KIT] (⚠️ untested on real hardware)
- Base: stock `AD3V44.bin` (2023-03-01, `$FID = X9AD3008`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted (`Above 4G Decoding` linked out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CB`) dynamic turbo/undervolt + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md), images `XD3ZH.ROM` / `XD3ZH_8M.bin`
- Board: ANGXUN X99-XD3 Motherboard
- Base: localized `X9XD3003_ZH_16M.bin` (V2.11); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full dynamic `A134C001` (`IntelSetup=0x17EC`) + IA/CLR undervolt + native ReBAR + hidden OC/Memory menus unhidden

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README.md), images `2D3ZH.ROM` / `2D3ZH_8M.bin`
- Board: ANGXUN X99-2D3 V1.02 Motherboard
- Download: [8MB image][2D3-8M] · [16MB image][2D3-16M] · [Flash Kit][2D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X92D3006.bin` (V1.02 TPM, 2026-07-08); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17EC`) + hidden OC/Memory menus unhidden

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md), images `DD31ZH.ROM` / `DD31ZH_8M.bin`
- Board: ANGXUN X99-DD31 V1.1 Dual-Socket Motherboard
- Base: stock `X9D31005.bin` (V1.1, 2026-01-23); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` & `Dd31MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; community dual E5-2696 v3 with 3 cores disabled & -70 mV verified at all-core ~3.6 GHz on both sockets in Proxmox VE) + hidden OC/Memory menus unhidden

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md), images `PF7ZH.ROM` / `PF7ZH_8M.bin`
- Board: HSGM X99-PF7 Motherboard
- Base: localized `火神革命X99_PF7_ZH_16M.rom` (2021-06-28); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `ReBarDxe` + `ReBarState.exe` (re-run the tool after clearing CMOS)
- Highlights: TF V3.0-style mod set (`A134C001` dynamic turbo + IA/CLR undervolt + ReBAR)

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md), images `X99MZH.ROM` / `X99MZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V5.X Motherboard
- Download: [8MB image][X99M-8M] · [16MB image][X99M-16M] · [Flash Kit][X99M-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-06-14 package (`$FID = X9MP2014`, microcode/FIT cleanup synced from `JX_BIOS.bin`); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CB`) replacing fixed -30 mV driver + hidden OC/Memory menus unhidden + ASPM/L1 disabled by default

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md), images `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V4.1/V4.2 Motherboard
- Download: [8MB image][X99MD3-8M] · [16MB image][X99MD3-16M] · [Flash Kit][X99MD3-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-07-03 package (`$FID = X9MP2009`, SMBIOS `V4.2`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` (linked to `Above 4G Decoding` out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CB`) dynamic turbo/undervolt + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md), images `8D3ZH.ROM` / `8D3ZH_8M.bin`
- Board: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard
- Download: [8MB image][8D3-8M] · [16MB image][8D3-16M] · [Flash Kit][8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `J9984301.bin` (2024-09-20); `0x306F2` microcode removed with FIT updated, E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` & `J8d3MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17C5`) + hidden OC/Memory menus unhidden

**Jingyue-X99-TI-D3-PLUS** — [`Jingyue-X99-TI-D3-PLUS/`](Jingyue-X99-TI-D3-PLUS/README.md), images `TID3ZH.ROM` / `TID3ZH_8M.bin`
- Board: JGINYUE X99-TI D3 PLUS Motherboard
- Download: [8MB image][TID3-8M] · [16MB image][TID3-16M] · [Flash Kit][TID3-KIT] (⚠️ untested on real hardware)
- Base: stock `J99TI302.bin` (2025-08-14, with Secure Boot); `0x306F2 rev 0x43` microcode & `FIT[5]` cleaned, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CA`) dynamic turbo/undervolt + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced

**Envinda-X99D4M4** — [`Envinda-X99D4M4/`](Envinda-X99D4M4/README.md), images `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- Board: Envinda X99D4M4 (`ZX-X99D4M4 V1.13` / `X99M4004`) Motherboard
- Download: [8MB image][D4M4-8M] · [16MB image][D4M4-16M] · [Flash Kit][D4M4-KIT] (⚠️ untested on real hardware)
- Base: stock `X99D4M4.ROM` (2023-10-30); `0x306F2 rev 0x43` microcode removed, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CA`) dynamic turbo/undervolt + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Envinda-X99-EV3** — [`Envinda-X99-EV3/`](Envinda-X99-EV3/README.md), images `EV3ZH.ROM` / `EV3ZH_8M.bin`
- Board: Envinda / PlexHD X99-EV3 (`ZX-99EV3 V1.51` / `A9EV3403`) Motherboard
- Download: [8MB image][EV3-8M] · [16MB image][EV3-16M] · [Flash Kit][EV3-KIT] (⚠️ untested on real hardware)
- Base: stock `ZX-99EV3_V1.51.rom` (2023-03-31); `0x306F2 rev 0x43` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: native `PciBus` transplanted from `TF_V3R` (linked to `Above 4G Decoding` out-of-the-box, no `ReBarState.exe`)
- Highlights: full bilingual UI + SimSun 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17CA`) dynamic turbo/undervolt + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

---

> **X99-TF Revision Compatibility (Community Practice)**: Based on established community experience, HUANANZHI **X99-TF V1.0 / V2.0 / V3.0** share the same legacy hardware lineage — **V1 and V2 boards can flash V3.0 (and V3.0-based `V3R`) BIOS images** (back up your SPI flash first and prefer the 8 MB BIOS-region script). However, **V1 / V2 / V3 boards must NEVER flash later `V6.0` BIOS images** (and vice versa), as hardware differences will cause no-POST bricks or device loss.

> **Warning**: Always back up your SPI flash before flashing and verify your exact board model (16 MB SPI flash). On X99-TF V3.0 (and legacy V1/V2) boards prefer **`V3R`** ([`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](Huananzhi-X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat), 8 MB BIOS region only); on `X99-T8 V6.0 / X99-AD3 / X99-XD3 / X99-2D3 / X99-DD31 / HSGM PF7 / JGINYUE X99M-PLUS D4 / JGINYUE X99M-PLUS D3 / JGINYUE X99-8D3/2.5G / JGINYUE X99-TI D3 PLUS / Envinda X99D4M4 / Envinda X99-EV3` boards, prefer the `*_BIOS_ONLY.bat` in the matching directory.


---

## ❤️ Support This Project

If this project has been useful to you, you may optionally support its continued development. Contributions help with firmware research, hardware testing, compatibility verification, bilingual documentation, and maintenance.

<p align="center"><a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/Afdian-Support-946CE6?style=for-the-badge" alt="Afdian"/></a></p>

### WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="WeChat Pay donation QR code"/></p>
<p align="center"><sub>Scan to support voluntarily</sub></p>

**All BIOS files and project resources remain freely accessible. Donations are entirely voluntary and do not grant additional downloads, support guarantees, or special privileges.**

Details: [docs/SUPPORT.md](docs/SUPPORT.md).
