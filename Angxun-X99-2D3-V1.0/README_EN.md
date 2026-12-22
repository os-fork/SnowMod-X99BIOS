# ANGXUN X99-2D3 V1.0 (Dual-Socket · Early Revision) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-2D3V10-v5.4`)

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
- **Dual-Socket Companion**: `X99MpAll` v5.4 (`425CA10D`)
- **Archived Stock**: `bak/X92D3002.bin` (16 MB, `MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `82E69B581FEF0D7022F61AF26437B068` | `73F10999A8B6ECB41C28DA73E9E66AD441C30A2395059272494305DC0A375547` |
| `2D3V10ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `A7507759E7E76F99AE696E71364B9FA1` | `8807FDE30F7D64654763E1F3D8FEFAA68A4C2B1B0AD63CE32B72A2F8BF08C448` |
| `2D3V10ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5D656256F13153F9F1B5A04401EF2274` | `923A29D60561DBF094DE43892994674C02B6E396265D4A7EB5A0CA35153B104D` |
| `2D3V10ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `94D66B984E8FF9988787514115E7890D` | `6DC618E6F1D2A376E0C73AC81E3730051D42FFFC5D5A86F568CB9B5F9E56A0B5` |
