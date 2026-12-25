# JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MGD4A-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `bak/X9MPA005.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MGD4AZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `AC27C4B4C6B13E2F2D5E6B6C3D5127E3` | `33A0263E367E6BC3C90CB4867797C1F5E0D19FD40C1B35B148156B01884AC131` |
| `MGD4AZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `C6D97AAF8EDC2EC103BA2C8EE53BED70` | `4857C3D90F2AACF7632AAAE1991F98A0C825D9E8D4735058058495136710D2A7` |
| `MGD4AZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `02020BD956C6D707BC1DF831E8D5AD1D` | `E0A2D33D4E1C0EFC0972F34491F9640BE0BEE1D72E770CB4732DCE6B669FD329` |
| `MGD4AZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `065F6A59BF6AFDAB9E0F72F801CE9144` | `37A917A24921FF4A56FEAC8D18BA8117A658B39500F0B637779D3C470DCCF724` |
