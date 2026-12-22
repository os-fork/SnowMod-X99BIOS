# JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-J9D3-v5.1`)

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
| `J9D3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `CCCCD1BCB7A593FAE1F0258E7C9301EE` | `1A41B2F9A8B1170F18C91401F313352073F17EE652824AC08D6D44B356D49E30` |
| `J9D3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `408CB7CDA4FD024DE3E8D8BC5BA02036` | `B98F46309872EB7710CB1C82677EF87C59F80F4F1BE81AE7E67113606472BF43` |
| `J9D3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `EABCC474886ADC49285B68AC10142A05` | `78C0084610CD00CFB52BD796A170297482FFEED89511928F5925D5492AE6BC4E` |
| `J9D3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `AF1B23402DEC17E098D8469F793210A2` | `6A88B87FDF9DCCA05087AE67F6E0135EEBEB28F4E4537378A1B6F6957BC9B29A` |
