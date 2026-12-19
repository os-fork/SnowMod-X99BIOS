# HUANANZHI X99-BD4 V1.35 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99BD4-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD4-V1.35/Huananzhi-X99-BD4-V1.35-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-BD4 V1.35
- **`$FID` / BIOS Date**: `X9BD4006` / `2023-11-18`
- **PCH / ME**: 8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/X9BD4006.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `BD4ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `A7074171EAFAE29532C8EC62B71C6396` | `FD78E398E702A114A1BBE996DF0E137DEA27F279871C04D95602333554844013` |
| `BD4ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `33FE7F96E84A39FC439510BA26CF033D` | `8331EB6B3654BFADFF11F79E8E21EFC08C5D8FA2B981B7B5E7458A7D440C8708` |
| `BD4ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `048BE09A70F9AD492754A8918423FDFD` | `AAC15D8FD865D51D5BB843D1896C73B0BEADC9C445F8495402DEB9224DE55F1F` |
| `BD4ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `A14F9BA72F22B6AC8FED6009D31394E4` | `AEE2EA0179F8FD8B611CFCB789D0AA87B58D28BFC3D9D1F7646A6E5066315B8F` |
