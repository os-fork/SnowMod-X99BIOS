# ANGXUN X99-2D3 V1.0 (Dual-Socket · Early Revision) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-2D3V10-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static & dual-socket audits (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs 425CA10D/5A90D301/5A90D302`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.
>
> **Relation to `Angxun-X99-2D3` (V1.02)**: Earlier revision (`$FID=X92D3002`, `2025-05-06`) of the same dual-socket X99-2D3 motherboard as [`Angxun-X99-2D3`](../Angxun-X99-2D3/README_EN.md) (V1.02, `$FID=X92D3006`, `2026-07-08` clean factory release). Both share an identical 8 MB IFD/ME region, but please still match your PCB silkscreen / stock `$FID` before flashing.

## Stock Baseline
- **Model**: X99-2D3 V1.0 (Dual-Socket)
- **`$FID` / BIOS Date**: `X92D3002` / `2025-05-06`
- **PCH / ME**: C612 (`SPS 3.1.3.72`, `PCHSTRP0=0x41209783`)
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E` (Dual NVRAM `FV[0]`/`FV[1]`)
- **Dual-Socket Companion**: `X99MpAll` v5.1 (`425CA10D`)
- **Archived Stock**: `bak/X92D3002.bin` (16 MB, `MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `2B2CB434AD1F455EC3470A374669DEBE` | `09E441BE8F0C4AC2685FDE241FAEF522F889911060239C23C65A3DFC510B11CA` |
| `2D3V10ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `EA6970BCA75BC1042D1DCFDDD9A4E26C` | `B25E6BDFB9646F2F5C7D7F8DC4FFCF3A71AC40B80BF256488994D831558A12AA` |
| `2D3V10ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `E1A4F0185632AE3F5108D5177A43C442` | `BF4ABE8AAB86EAD57F2B4248402D70C88FFB94947043596F9B0FC2F28B4E3AB3` |
| `2D3V10ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `20DB15CC82BC5E7A6C34C1D051BA8C5E` | `1FF098AD69B9BF464DCD46523B3FA7FA2B11B09ECD8256AECDC7F61122D83B85` |
