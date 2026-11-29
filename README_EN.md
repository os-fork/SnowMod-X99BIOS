# HUANANZHI X99-TF Bilingual Modded BIOS Flash Kits (`V3.0` / `V3R`)

> 中文说明: [README.md](README.md)

> [!NOTE]
> **⭐ Top recommendation: [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md) (`V3R`) — hardware-verified on a real HUANANZHI X99-TF V3.0 board**
> Resizable BAR is **enabled automatically at boot** with no `ReBarState.exe` needed; V3.0's Realtek UNDI LAN, NVMe, and NCT5532D fan/temperature telemetry all work normally. X99-TF V3.0 owners should pick this build first.

This repository provides standalone modded BIOS flash kits for **X99-TF / X99-T8 / X99-XD3 / X99-2D3 / X99-DD31 / HSGM 火神革命 X99 (PF7)** motherboards, organized into separate directories:

> **Naming convention**: `V3R` = proven `V3.0` base + transplanted V6.0 **Native ReBAR** (R = ReBAR Native), located in [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md), with image prefix `TFZH_V3R_*`.

| Directory | Stock Base | Target / Architecture | Resizable BAR | Hardware Tested | Compatible | Highlights |
|---|---|---|---|---|---|---|
| ⭐ **[`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README_EN.md)**<br>**(Recommended)** | `TFV30JX.bin` + transplanted `TFV60` `PciBus` | X99-TF V3.0 upgraded kit (**V3R**: proven V3.0 hardware stack + V6.0 Native ReBAR) | **Native V6.0 `PciBus` ReBAR (no `ReBarState.exe`)** | ✅ Tested | — | ReBAR enabled automatically at boot (no `ReBarState.exe`) + preserves V3.0 UNDI LAN, NVMe & NCT5532D fan/temp sensors + dedicated ReBAR Setup toggle + synced V6.0 PCIe L1/ASPM & memory stability defaults |
| **[`V3.0/`](V3.0/README_EN.md)** | `TFV30JX.bin` (X99-TF V3.0 JX, 2022-09-16) | Native X99-TF V3.0 full kit | `ReBarDxe` + `ReBarState.exe` | ✅ Tested | HUANANZHI X99-8M (Bilibili community feedback) | Real-hardware verified, `A134C001` dynamic Haswell-EP turbo + IA/CLR undervolt, bilingual UI + 16px bitmap font |
| **[`x99-t/`](x99-t/README.md)** | `T8V60.bin` (X99-T8 V6.0 Stock, 2026-04-17) | **Native X99-T8 GAMING V6.0** (stock V6.0 IFD/ME + stock `X99-T8` DMI) | **Native AMI `PciBus` ReBAR (default Enabled)** | ⚠️ Untested | — | Full TF-style mod set (`A134C001` dynamic turbo + IA/CLR undervolt, `0x306F2` removed / `0x406F1` kept, bilingual UI 0 missing glyphs, updated `fparts.txt`) |
| **[`X99-XD3/`](X99-XD3/README.md)** | `X9XD3003_ZH_16M.bin` (X99-XD3 V2.11 Localized) | **Native X99-XD3** (stock IFD/ME + stock `X99-XD3` DMI) | **Native AMI `PciBus` ReBAR (default Enabled)** | ⚠️ Untested | — | Relocated `A134C001` (`IntelSetup=0x17EC`) dynamic turbo + IA/CLR undervolt, `0x306F2` removed / `0x406F1` (`0x0B000038`) kept, 4-store synced defaults, 0 missing glyphs |
| **[`X99-2D3/`](X99-2D3/README.md)** | `X92D3006.bin` (X99-2D3 V1.02 TPM, 2026-07-08) | **Native X99-2D3 V1.02** (stock IFD/ME + stock `X99-2D3` DMI) | **Native AMI `PciBus` ReBAR (default Enabled)** | ⚠️ Untested | — | Full bilingual UI + 16px bitmap font (0 missing glyphs), `A134C001` (`IntelSetup=0x17EC`) dynamic turbo + IA/CLR undervolt, hidden OC/Memory/XE menus unhidden, `0x306F2` removed / `0x406F1` (`0x0B000038`) kept, 4-store synced defaults |
| **[`X99-DD31/`](X99-DD31/README.md)** | `X9D31005.bin` (X99-DD31 V1.1 2026-01-23) | **Native X99-DD31 V1.1** (stock IFD/ME + stock `X99-DD31` DMI) | **Native AMI `PciBus` ReBAR (default Enabled)** | ✅ Tested (Bilibili community) | — | Full bilingual UI + 16px bitmap font (0 missing glyphs), `A134C001` (`IntelSetup=0x17EC`) dynamic turbo + IA/CLR undervolt, hidden OC/Memory/XE menus unhidden, `0x306F2` removed / `0x406F1` (`0x0B000038`) kept, 4-store synced defaults |
| **[`火神革命X99/`](火神革命X99/README.md)** | `火神革命X99_PF7_ZH_16M.rom` (HSGM X99 PF7 ZH, 2021-06-28) | **Native HSGM X99 (PF7)** (stock IFD/ME + `HSGM` DMI + existing Chinese UI/font) | `ReBarDxe` + `ReBarState.exe` | ⚠️ Untested | — | TF V3.0-style mod set (`A134C001` dynamic turbo + IA/CLR undervolt, `0x306F2` removed / `0x406F1` `0x0B000038` kept, hidden OC/Memory/XE menus unhidden, factory-clean NVRAM, 0 missing glyphs) |

> **Warning**: Always back up your SPI flash before flashing and verify your exact board model. On X99-TF V3.0 boards prefer **`V3R`** (`X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat`, 8 MB BIOS region only) for the upgraded native-ReBAR build, or `V3.0/FLASH_WINDOWS_BIOS_ONLY.bat` for the classic build; on X99-T8 V6.0 / X99-XD3 / X99-2D3 / X99-DD31 / HSGM PF7 boards, prefer the corresponding `*_BIOS_ONLY.bat`.
