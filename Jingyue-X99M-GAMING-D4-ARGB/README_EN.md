# JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MGD4A-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **✅ Community-tested**: GitHub user [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) check-in (`E5-2690 v3` + 2×8GB DDR4-2400 (DIMM_B1 / D1) + Intel Arc A770, Windows 11 26200 UEFI, Sweet-Spot Default / `_DEF` Stock Defaults): booted normally, full-load all-core 3.5 GHz (% Processor Performance 134.6%), GPU-Z Resizable BAR enabled; post-flash side effects: abnormal RAPL power readings (PKG 1.5W / DRAM 7.7W) and PawnIO MSR read `0xC0000096`. Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99M GAMING D4/ARGB V3.1
- **`$FID` / BIOS Date**: `X9MPA005` / `2026-01-13`
- **PCH / ME**: C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/X9MPA005.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MGD4AZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `4144ABF24B605561CD77A8A379C878FB` | `3548E9C84025BAB4DA4962159A360DA7EDE2960FD8210B846BC172EF847A5464` |
| `MGD4AZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `F1787C5929F95751507C2407CE58927A` | `58CFDB76787014B7ED3512D915CBC58B4B633844CD60C6463685811070D8074A` |
| `MGD4AZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5BAC4D0B40582CF1A7C41CE195ED535C` | `15068ED7440680B5187573707C11277139DFE4DC09402B1D6485F26DFB85425E` |
| `MGD4AZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `DA2C4E562B121C38EEC3959972D7E61D` | `3E001E3E9424078F7F9F6C86D98CB7B4CBC07D802214859BBEC19DA7F87811DB` |
