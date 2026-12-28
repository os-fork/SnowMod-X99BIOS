# HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99CH8-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `CH8ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `CH8ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CH8-V3.0/Huananzhi-X99-CH8-V3.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-CH8 V3.0 (AST2300/2400 compatible)
- **`$FID` / BIOS Date**: `G3X99018` / `2022-08-27`
- **PCH / ME**: 8-series (`ME 9.1.40.1000`, `PCHSTRP0=0x20D483`)
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x53`
- **Archived Stock**: `bak/99CH8.bin` (16 MB, `MD5=883D45E515E0943243C78C9124ADD022`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CH8ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `75D77B53BC8B2802B36157D9A902734A` | `18AFDBFB80A35D1029CC6D23DA3CB5C282C9CE5EBC890D5D59A35ADEEA93D0A6` |
| `CH8ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `3E6982DB130426BE09256C7C97AA9EC6` | `CDE2B1DAF338FF35B3D1AB0C27699937D1CDC1170CF1BFB7D39C06299F558095` |
| `CH8ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `A335D2E8A78F31A28A2B046B28C7AC24` | `CC37521194D77DDA814CE33ADF2B6A7A12BF2154EA2D63E081B7C4D0D7D16BE8` |
| `CH8ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `D1B2CBE08BE4F9C8BEF7FB9204508D69` | `2B3E5F0DF066F49527B9869E07ECCA3F6774757726F53004A9B482EF0AD1BF95` |
