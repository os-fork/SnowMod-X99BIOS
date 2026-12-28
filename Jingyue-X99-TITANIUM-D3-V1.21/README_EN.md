# JGINYUE X99 TITANIUM D3 V1.21 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TID3-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TID3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `TID3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
| `TID3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `862491B5E637D882E5235714B6641E0F` | `737DF39F6A93AF84D1BB59D54176E44B7C2C2E20FCFB4695603DA11EBBB85398` |
| `TID3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `733D2C03B54AC5D11E5AC0BBCD14A78C` | `26A060F83EE4558F2831B635C83A44355CE9C87442859BE9E48D158C244D6119` |
| `TID3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `7104E9E2189D8A2E12DDD282652208DE` | `532B38CDA08D5B92DB3261BDFFDDE9EF2D8125B3D7D2223752C1F637867AAE5B` |
| `TID3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `083CFB8F587F1BADCAEB33907D2F0C37` | `4448BC353ACFA0BB65376408E3B12C3C64DFECD7A97DAA6886E4D5B78C090CF8` |
