# HUANANZHI X99-BD4 V1.35 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99BD4-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `BD4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `BD4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
| `BD4ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `298ED2011896B834EF47649A91B82CB2` | `46878D17420D5C8F6A49F17E4343DC183FC391BA7613D63F044CE8DF5BA5A392` |
| `BD4ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `D87B13653493782FB894FD3C2312BEE6` | `D03F150D3BB1B3A7AC90BB244A7B0472E8C1DDD333887754986A192DF197CCBC` |
| `BD4ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `AA18F18B7A4FBCE6FE37908BF9585A52` | `7F495AE8D34FCEADCBAED776AD3DA57D6BC48237A2BB8C682282E352BF80DD0F` |
| `BD4ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `A8D265A939F11F4D8793CB3DE5CFC6B0` | `652222EC0505ED82B86701A9E85D17E9B04B83B9A11A48BD171E8BCB1534EA8F` |
