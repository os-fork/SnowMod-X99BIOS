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
| `BD4ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `E490D5F7027804464D5479E8E26CE5DE` | `2E676E6CF10CA7A1ABA5389651FC2E68C983C3657E48ECA0FB96F92B5DCDB98D` |
| `BD4ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `769E95E54ABFB0F58D687B7C219FB112` | `ED7E8880E45B7418C16C3CE35787BF72D5CA868BDFD495BE3F74A459245E2A99` |
| `BD4ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5160A4441AD0FEF7FD344A8C6DC0C4FD` | `4E0DA75A8DE628BFC5C26E46DFC205FD7B6F8937E6264E8192CCA23C1B01C1A2` |
| `BD4ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `406A8791AF5AE4176958B22ECC201B24` | `BA70907DB3D4671A601490F1E32744A01E81DD64FCA9EBA61917625D067EC099` |
