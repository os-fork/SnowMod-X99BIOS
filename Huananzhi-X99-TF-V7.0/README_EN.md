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
| `TFV70ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `B4C3A118B6A3FD91F1FF2D8B15592F08` | `4A9AE63CD1238D128AE7951CBEF355D816A2D5E24C1272BCE34E0448556A009A` |
| `TFV70ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `A7BD82FA1F55272119221EF0A5768791` | `5FF7E225FCD919208471EA05FF3F5AEB9523A621586B4E91A6566F7B55E1C351` |
| `TFV70ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `4F9E8AE81B719A88F7FE33883124E9F0` | `E52FD690862FB94A3AA4AA46B08E1F8247A961F0C622D277BB1B4B48B4C4BDF0` |
| `TFV70ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `0FD579D9AB68987EEAD0BEAB51089FAA` | `2A3AE98329D6A6E7502958CC61BEB4F152E86800ABF8509119BD5AA8657E8362` |
