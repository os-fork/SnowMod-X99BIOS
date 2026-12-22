# JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MGD4A-v5.4`)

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
| `MGD4AZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `442A3FBB7D18E70425DE18266D576B65` | `22DCBD3EF3743CA9B42AEA307C7B8A01E33629B9DCEFE082E12F4F1B72FFF726` |
| `MGD4AZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `B77C9B7721D48E517C9237187CA7B8DB` | `36F0920D635F8D59BE899A0917D39477B4C46AFB6A4644DAEC5C37BBA066211D` |
| `MGD4AZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `CC0FC79DA89B6F7CDD74746EFAF9044E` | `5DF92C3CA0F4C9ECF98B212D61E482095EF0BB04604EAC72142210589E0DC2DC` |
| `MGD4AZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `12734FDE224D0C9F680E8E68719B6DDB` | `AE869228F8BA64126F22AAFE32CCF915C0F031A89E5064628D23C8EFB5E7D80A` |
