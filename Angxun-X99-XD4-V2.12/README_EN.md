# ANGXUN X99-XD4 V2.12 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-XD4V212-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为昂迅 X99-XD4 V2.12（DDR4，$FID=X9XD4006，2026-06-05，C612，16MB SPI）；严禁与旧版 X99-XD4 V2.0 (X9XD4001, 2025-01-04) 或 DDR3 版 X99-XD3 混刷！

## Stock Baseline
- **Model**: ANGXUN X99-XD4 V2.12
- **Memory Type**: `DDR4`
- **`$FID` / BIOS Date**: `X9XD4006` / `2026-06-05`
- **PCH / `PCHSTRP0`**: C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `bak/X9XD4006.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `XD4V2ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `8DA83A7A443BFA7780230DB7777FB2A6` | `1CBB949D0A0A2B56E67A17886193E8EB582427AD5B5623D9ADE3844742F9A809` |
| `XD4V2ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `BEB701C7B1AA325EB98FF455280FDE62` | `F9122424F959C9434DB730E15930F943E03EF4DD61DD3BE006C36EF30BB408CD` |
| `XD4V2ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `A1C6BCE83890F74D11A26262408D39C7` | `8A670C69E155C5385A7DD01815ED870D289AD8D5F1D8590798A4A7E3063AE07A` |
| `XD4V2ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `B63D15FA3703DA0BA924915DB07FC2C1` | `44A43F35112C6DA74A22025969B7583DCD7EF05A4BA9669538F45E8A4593F8B1` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
