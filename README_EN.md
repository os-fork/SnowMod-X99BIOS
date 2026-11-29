# HUANANZHI X99-TF Bilingual Modded BIOS Flash Kits (`V3.0` / `V3R` / more boards)

> 中文说明: [README.md](README.md)

> [!NOTE]
> **⭐ Top recommendation: [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md) (`V3R`) — hardware-verified on a real HUANANZHI X99-TF V3.0 board**
> Resizable BAR is **enabled automatically at boot** with no `ReBarState.exe` needed; V3.0's Realtek UNDI LAN, NVMe, and NCT5532D fan/temperature telemetry all work normally. X99-TF V3.0 owners should pick this build first.

This repository provides standalone modded BIOS flash kits for **X99-TF / X99-T8 / X99-XD3 / X99-2D3 / X99-DD31 / HSGM 火神革命 X99 (PF7)** motherboards, each in its own directory.

> **Naming convention**: `V3R` = proven `V3.0` base + transplanted V6.0 **Native ReBAR** (R = ReBAR Native), located in [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md), with image prefix `TFZH_V3R_*`.

## At a glance

| Kit | Target board | ReBAR | Tested |
|:--|:--|:--|:--|
| ⭐ **[V3R](X99-TF-V3.0-ReBAR-Native/README_EN.md)** | X99-TF V3.0 | Native (no tool) | ✅ Hardware-verified |
| **[V3.0](V3.0/README_EN.md)** | X99-TF V3.0 | ReBarDxe + tool | ✅ Hardware-verified |
| **[X99-T8](x99-t/README.md)** | X99-T8 GAMING V6.0 | Native (no tool) | ⚠️ Untested |
| **[X99-XD3](X99-XD3/README.md)** | X99-XD3 | Native (no tool) | ✅ Community-tested |
| **[X99-2D3](X99-2D3/README.md)** | X99-2D3 V1.02 | Native (no tool) | ⚠️ Untested |
| **[X99-DD31](X99-DD31/README.md)** | X99-DD31 V1.1 | Native (no tool) | ✅ Community-tested |
| **[HSGM X99](火神革命X99/README.md)** | PF7 | ReBarDxe + tool | ✅ Community-tested |

> **Test status legend**: `Hardware-verified` = flashed and validated by the author on real hardware; `Community-tested` = confirmed by Bilibili / community members on real hardware; `Untested` = no hardware feedback yet.

### Kit details

**⭐ V3R** — [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md), images `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- Base: `TFV30JX.bin` + `PciBus` transplanted from stock `TFV60`; E5 v4 microcode kept at `0x0B000038`
- ReBAR: native engine, active at boot; dedicated toggle under `Advanced → PCI Subsystem Settings`, no `ReBarState.exe`
- Highlights: keeps V3.0's UNDI LAN / NVMe / NCT5532D fan-and-temperature stack and syncs V6.0's PCIe L1/ASPM and memory stability defaults

**V3.0** — [`V3.0/`](V3.0/README_EN.md), images `TFZH.ROM` / `TFZH_8M.bin`
- Base: stock `TFV30JX.bin` (2022-09-16, same-generation base); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `ReBarDxe` + `ReBarState.exe` (re-run the tool after clearing CMOS)
- Status: long-term stability verified; Bilibili feedback reports HUANANZHI X99-8M boots this BIOS fine

**X99-T8** — [`x99-t/`](x99-t/README.md), images `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- Base: stock `T8V60.bin` (2026-04-17); E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: X99-T8 V6.0 specific kit, ships the updated `fparts.txt`, keeps stock `X99-T8` DMI

**X99-XD3** — [`X99-XD3/`](X99-XD3/README.md), image `XD3ZH.ROM`
- Base: localized `X9XD3003_ZH_16M.bin` (V2.11); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full dynamic `A134C001` (`IntelSetup=0x17EC`) + IA/CLR undervolt + native ReBAR

**X99-2D3 V1.02** — [`X99-2D3/`](X99-2D3/README.md), image `2D3ZH.ROM`
- Base: stock `X92D3006.bin` (V1.02 TPM, 2026-07-08); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17EC`) + hidden OC/Memory menus unhidden

**X99-DD31 V1.1** — [`X99-DD31/`](X99-DD31/README.md), image `DD31ZH.ROM`
- Base: stock `X9D31005.bin` (V1.1, 2026-01-23); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full bilingual UI + 16px bitmap font (0 missing glyphs) + `A134C001` (`IntelSetup=0x17EC`) + hidden OC/Memory menus unhidden

**HSGM X99 (PF7)** — [`火神革命X99/`](火神革命X99/README.md), image `PF7ZH.ROM`
- Base: localized `火神革命X99_PF7_ZH_16M.rom` (2021-06-28); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `ReBarDxe` + `ReBarState.exe` (re-run the tool after clearing CMOS)
- Highlights: TF V3.0-style mod set (`A134C001` dynamic turbo + IA/CLR undervolt + ReBAR)

---

> **Warning**: Always back up your SPI flash before flashing and verify your exact board model (16 MB SPI flash). On X99-TF V3.0 boards prefer **`V3R`** ([`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat), 8 MB BIOS region only); on X99-T8 V6.0 / X99-XD3 / X99-2D3 / X99-DD31 / HSGM PF7 boards, prefer the `*_BIOS_ONLY.bat` in the matching directory.


---

## ❤️ Support This Project

If this project has been useful to you, you may optionally support its continued development. Contributions help with firmware research, hardware testing, compatibility verification, bilingual documentation, and maintenance.

**All BIOS files and project resources remain freely accessible. Donations are entirely voluntary and do not grant additional downloads, support guarantees, or special privileges.**

Details: [Support the project](docs/SUPPORT.md).
