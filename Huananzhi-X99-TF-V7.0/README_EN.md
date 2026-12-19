# HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TFV70-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-TF V7.0
- **`$FID` / BIOS Date**: `HN368206` / `2026-09-11`
- **PCH / ME**: 8系拆机桥 (ME 9.1.40.1000, PCHSTRP0=0x20D483)
- **Super-I/O**: `NCT6796D`
- **`IntelSetup` / `Setup`**: `0x17A4` / `0x70`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/99tfv70.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TFV70ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `F5CEE0FAF81FBAB04AB5D80F0C65CD58` | `AE677EE7EC8B9B74FB2D93B01950C34CF4FD1DBAE51D21564DE03FFB3A8BB022` |
| `TFV70ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `FBD7AA3BFE3A18846E934E515036311A` | `369328B04D872D05FF2E4A353B5BBDDA3F8D275F978B464AAB7D47F2234C49D1` |
| `TFV70ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `9F53C9B07B6D1D51D459A208C6287130` | `498B63CC4E0090D5E3EDD965DDE6AEBDC2DDBA2C6D59F79E6F26740AC85362AB` |
| `TFV70ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `15B73010B1D25F35CBE2B1ED42F46F5F` | `B85CFB08C4DED826AC5E4F0FA97CCB4AA858CA14D12359A6A328563BA9CC691D` |
