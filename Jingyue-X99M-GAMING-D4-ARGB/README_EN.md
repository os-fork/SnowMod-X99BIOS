# JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MGD4A-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MGD4AZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MGD4AZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **✅ Community-tested**: GitHub user [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) check-in (`E5-2690 v3` + 2×8GB DDR4-2400 (DIMM_B1 / D1) + Intel Arc A770, Windows 11 26200 UEFI, Sweet-Spot Default / `_DEF` Stock Defaults): booted normally, full-load all-core 3.5 GHz (% Processor Performance 134.6%), GPU-Z Resizable BAR enabled; post-flash side effects: abnormal RAPL power readings (PKG 1.5W / DRAM 7.7W) and PawnIO MSR read `0xC0000096`. Also thanks to QQ community tester **精粤X99 GAMING D4/ARGB E5 1650V3** for assisting with real-hardware **`E5-1650 v3` unlocked multiplier overclocking** testing! Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99M GAMING D4/ARGB V3.1
- **`$FID` / BIOS Date**: `X9MPA005` / `2026-01-13`
- **PCH / ME**: C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `原厂底包/X9MPA005.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MGD4AZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `C3AA60BF25BB7A414C98808662090029` | `60A2DABD5294CF6A5789E3238F94060E4DF37FC0B9A06877922FA3BD186B5B21` |
| `MGD4AZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `86BC990F2B53096CA16CA541D564AB2F` | `6391F4E19BDDACB4A5EBFE9D256DF6B10B690C46E921926337F454C08B532DA2` |
| `MGD4AZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5F286FF210A78FCCE8611DEB4A5B55DF` | `D92C0227E0F768065607877303AD43A342C6423A508290146644A7277081D59C` |
| `MGD4AZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `79C95B3F1661A1792260ECA7E7761FFA` | `B0FD7A532D50CE60EDCAB777F2EFE883F0336358F557FB15F13440165A71F186` |
