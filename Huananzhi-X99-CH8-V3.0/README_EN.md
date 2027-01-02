# HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99CH8-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `原厂底包/99CH8.bin` (16 MB, `MD5=883D45E515E0943243C78C9124ADD022`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CH8ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `622BBC596A87238217A4B360A0CFF551` | `6111BAE8E7858D5DC8DCCB7D84A40BA662AB0E990E691F04E5219C971E585BBD` |
| `CH8ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `00258AE1DC4872F0EB62232982EF26BE` | `736EC5517128C998F2C2D1A26E24EFA942E2A1E4F0F7F76A69A8C6C9A4E9A47B` |
| `CH8ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `433EDB88F9F2CE27ADBA9E7AEABBF4FA` | `2FBA492ABEFF2CD6530BD7A3CE508B3A800C8AE0121EE60CE7A7BBC08BA713E6` |
| `CH8ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `A010A7EAF71A7CB7B651A1FAEDAA80CA` | `0EF93050780362620B48CE0DD641314F4A7C7122035C9B061BE26CCA63866DED` |
