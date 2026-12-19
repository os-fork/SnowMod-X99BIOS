# JGINYUE X99 TITANIUM D3 V1.21 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TID3-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99 TITANIUM D3 V1.21
- **`$FID` / BIOS Date**: `X99H8816` / `2023-10-16`
- **PCH / ME**: 8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**: `未知/原厂默认`
- **`IntelSetup` / `Setup`**: `0x17A4` / `0x6C`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/JGINYUE_X99TD3.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TID3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `601F95E07BB189CE43107E6E11A5A06E` | `8CA32403CD0F4D12D676E545470A747623DDE4C684129AF976CF187B7E5C57B3` |
| `TID3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `EB9D994E3E069968292112FF0A7917F5` | `383D15BEB840A25B5CE47DFF1D53B9006776DCDBD6453E9501CA56ED0D7A1667` |
| `TID3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `9370EEDC48650A186B8B39323D5A3200` | `EFF9E20B78619EFDCA10CD1111836E09959D00742FC53B7E3066ECD12CC226E5` |
| `TID3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `3BF24355690F893B2EE8A377694913E2` | `6FA3E16CFE5FCB150CAAB29FF476AC1330873F2C7E2AEDDAC3BFBC2487E82CAC` |
