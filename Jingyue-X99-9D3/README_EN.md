# JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-J9D3-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `J9D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `J9D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
- **Archived Stock**: `原厂底包/X99D3003.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `J9D3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `B9E7A5E6616064D0DB2A49FDC0B45918` | `D14C7C22394871E1CF8979FD79AF160A0FC0F610478CF17413ED986742D068FF` |
| `J9D3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `E1D12AFF76F7F0A8BE3E5CB8CEEF7E0D` | `824420E40AA1DC0A974F9C74CCC217E7EF28DBA1AAA9F298FDEA51589DD66517` |
| `J9D3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `BD78DF922E34DCD6A65DE75904C6E21E` | `438E9EB883CBD9720CC006946F7039F67BB90F6F017347B47DBFB6C991B09A20` |
| `J9D3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `A4E0F5104831556852E874687940B0B4` | `185BCF3D0FDCB820E978792C881B2710385DBE41200C70D627B183C5F15A6433` |
