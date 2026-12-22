# JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-J9D3-v5.4`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-9D3/Jingyue-X99-9D3-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99-9D3 V1.0
- **`$FID` / BIOS Date**: `X99D3003` / `2025-04-15`
- **PCH / ME**: C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/X99D3003.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `J9D3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `3E3CDE85FA99C41D34559147512FF369` | `431ECDB9F8E4CA62CFFFC3F95A7148B2032A5D7ADFC596E91EADBFD94E82C6A9` |
| `J9D3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `B95A372A8AB47754C5B260ACBCA25C58` | `3DC529EE6972B9658204DB93E2E508524DE2AA70F9CFAFEB96AAE22E640191CA` |
| `J9D3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `55F9A230C5C108E814E9F4965C849781` | `588C9672E7B175D6DA0A4E828C29472D3E7F7C3D961C370AEE5103205147F553` |
| `J9D3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `3A914543FF9746C8694C9330B8635089` | `2B589FB16C910675809C12C7C6E694B0FD7B3B35417410F27D45866D611FF5C4` |
