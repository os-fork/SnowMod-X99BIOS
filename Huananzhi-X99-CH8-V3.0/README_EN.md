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
| `CH8ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `3886669F03287ED79E52A42F6810031D` | `8E614E644A0D63D470EC619233CC62633A0534855DD172CA68BA7C3023DFB992` |
| `CH8ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `EE2C7F3250125D55142A53F0385D27E2` | `6861AE0DD7F5DE551E4EEFF5E81E34E74E18BE1C01C1223FA5313E4C47262CC6` |
| `CH8ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `A27247497F2B86016AE21CDAE5FBF18A` | `CC2C522997A893B1B693614D7277484D1DBE9266DCCDD15C7B5C8E3439634042` |
| `CH8ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `C0AC6F87E23DB281A458489906DE2BA4` | `00C40E4BBBF4300B571ABE2A0ECC77CD0B360541DA6E1CFD107056A7EA4B093D` |
