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
- **ReBAR**: Transplanted native `PciBus` Resizable BAR (old module replaced with `PAD`, new module appended in `FV[2]`)
- **Archived Stock**: `bak/JGINYUE_X99TD3.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TID3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `0BF7946319D3BDC3BE7F5CC4E753E3CD` | `87B5E7005F68D9A261D6CE379A48EB869E1CAFFF7E6B9757E210E8E6FB3B2291` |
| `TID3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `BB31B64D5C51D95BCC1ED9A47BC8C293` | `558747B3BFCBAE7D2B2D931F86BEE200480680F0F8E24CB4AF08C7DAD0D56DB0` |
| `TID3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `19D7105A47B8858DF2C6F72E0F52EAC6` | `D01C702C326E99B8A8367AA94BB4EE7C68D9799B4F98442DA9D49B1B98B57376` |
| `TID3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `44C3BDB3C0195FA2466B93A3AB19A01A` | `7CA33D67DE77428FAEF6C8B4125D7AC9E2303FEC55ABA183A6643A38568A60AE` |
