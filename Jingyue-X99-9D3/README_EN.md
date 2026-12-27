# JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-J9D3-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `bak/X99D3003.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `J9D3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `8D463122B8AE737E9796AADCDA8C45C3` | `55B6BCD7CBD6ADCCB47527B8AD4AAB6CB42C1FD4259F5C908A91C8F314A12CD0` |
| `J9D3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `5686EA7ACB1CEDE7C024939847A1470E` | `2D371D8744A1E921CF64D26256CAC8A6F44C401AE141A58A97F85F7A81331BEA` |
| `J9D3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `AA728C2862EBF7CDE1E21F985152F9AC` | `B2E4DD9803E82B27D70D29D7AB25A38BC760F2F40B1977D4D1E66D755D5E4819` |
| `J9D3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `6848A154AE9EB88B111EA677080E0F4A` | `FDE65D748E09A41D2992F417918295E5AA1BA13A68C6B6D6E2E522039C996AB4` |
