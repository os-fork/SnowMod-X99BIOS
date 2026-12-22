# JGINYUE X99 TITANIUM D3 V1.21 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TID3-v5.4`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99 TITANIUM D3 V1.21
- **`$FID` / BIOS Date**: `X99H8816` / `2023-10-16`
- **PCH / ME**: 8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**: `未知/原厂默认`
- **`IntelSetup` / `Setup`**: `0x17A4` / `0x6C`
- **ReBAR**: Transplanted native `PciBus` Resizable BAR (old module replaced with `PAD`, new module appended in `FV[2]`)
- **Archived Stock**: `bak/JGINYUE_X99TD3.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TID3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `656DC695F77B7BC1B7B709932BFDD529` | `6469752A446A2C9A07B2841B10FDB3A21F96B8BAF628B5BC225BFE66B1C9C5C6` |
| `TID3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `4430CB2CDA5B973F1EDC83338B90C151` | `6464BA69B6B03452025181345D801EF7A7122002C754C6FB31DEE2B10A5C7CF0` |
| `TID3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `8DAF8E0F3535890AEC2843361936C8AF` | `7F4AD8701B686D29944F66AD71F4FDC8C510430195E6C3BFBBB90D0AEE1FF8CF` |
| `TID3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `43A193843C7F8BD4369ED8E1C7969112` | `DC5FC0BCCE6A061505AFF1279180FB8264F9B971BA3AD042CA3FAB341B57B2E8` |
