# HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99CH8-v5.1`)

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
| `CH8ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `D4A61CEB37FD82EF51F354F09445B784` | `A30966EAD562A33FCE073D3BEDD97B93BD4686CFD6A78881D4E1109B5791AB7F` |
| `CH8ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `507524CE738782026D29202BA2C8B43F` | `6B7796C608F07FA32968C6C79998E64018FFF48462FE85D6840C6D56355581AE` |
| `CH8ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `68194C5806E5113D1DE1F68D67686B8D` | `024BC9B33DFAB16A236241216363A87DD328066FBC546269ACD1726FE03FFD8B` |
| `CH8ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `263429396A3E297F61FDAAB6B03DF774` | `12066D6C5F59EEA2AA39ED602E67E3981599D52B897CCEAE33D689E99CFEB682` |
