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
| `BD4ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `E0EEA0E86942A968725B4DB11F976434` | `00621B6BBFF1A0AC8CE5B5DAE82EA0AE178F0D89EEADE46E626ED77A0C4D9919` |
| `BD4ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `DD0A2201CDBFFDC34681452989868407` | `A6D97C5193ECADC5A9A24A16EE05384B470A017525E1B8286FC357CE415EAAA6` |
| `BD4ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `61CBD38FCC5FD6D0BDD0E358904A4CD5` | `2657C08776AA78D634EB5811963BCCD8FB90B5ED8F9E443164339CB8E545FBAC` |
| `BD4ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `174227DCD2BD82D5CD99D3D2FF925DB5` | `02479DCE2A53B972C9728FA24E70B945A72B4A08A86EAFCF71F3AC26DE767506` |
