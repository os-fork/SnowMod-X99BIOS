# HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99CH8-v5.4`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CH8-V3.0/Huananzhi-X99-CH8-V3.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-CH8 V3.0 (AST2300/2400 compatible)
- **`$FID` / BIOS Date**: `G3X99018` / `2022-08-27`
- **PCH / ME**: 8-series (`ME 9.1.40.1000`, `PCHSTRP0=0x20D483`)
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x53`
- **Archived Stock**: `bak/99CH8.bin` (16 MB, `MD5=883D45E515E0943243C78C9124ADD022`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CH8ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `F1ABEBA4C17E85484D990B601FF4AF50` | `09A959907500EFF659F0E4AC8A1B7B9D462857838D41DA718ED482F8C31EB7E3` |
| `CH8ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `21728FDFFED2DD38B2037552B9F729C1` | `0832CA90EFA586764535BF0DA97695796E66D4401E70F53FD46C5B5A0AFACE6A` |
| `CH8ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `FB5F84AB72C5CB220143D03AA13CE2AF` | `E0AECC0C6DE8D4177F83003706ED0F17E7B7776F792C9651A2C8A6E909C6EA51` |
| `CH8ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `B3EEA7F3EC20C91A4DF449D597CCBE51` | `3A6AEA2D14D2D116434AC4A283512C872A25553B463A8F429A8591958FE805D3` |
