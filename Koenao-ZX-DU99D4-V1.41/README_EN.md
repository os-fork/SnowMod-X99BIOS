# Koenao ZX-DU99D4 Dual-Socket V1.41 (SnowMod-X99BIOS v5.5 Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `DU99D4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `DU99D4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Koenao ZX-DU99D4 Dual-Socket V1.41 (Dual LGA2011-3, **DDR4**, Intel C612 PCH `SPS 3.1.3.38`, `PCHSTRP0=0x4120D783`, `$FID = DU994400`, BIOS date `2024-09-11`, 16 MB SPI Flash) | **Status**: ⚠️ **Untested on real hardware** — always back up the full 16 MB SPI chip before flashing
> **Quick Links**: [📥 Download Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-DU99D4-V1.41/Koenao-ZX-DU99D4-V1.41-flash-kit.zip) | [中文说明](README.md)

Built on the CH341 full backup [`bak/zxdu99d4-1.41-ch341-ftp-fullbackup.rom`](bak/zxdu99d4-1.41-ch341-ftp-fullbackup.rom) (`(09/11/2024)ZX-DU99D4 V1.4`, `$FID = DU994400`). The first 8 MB IFD / C612 `SPS 3.1.3.38` region is preserved byte-identically.

## Key Features

- **Bilingual Chinese/English UI + `SimSun 16px` SimpleFont (`900` glyphs, 0 missing)** across `Setup`, `Platform`, and `AMITSE` (`AMITSE` `.rsrc` banner preserved untouched to protect resource directory integrity).
- **Dual-Socket Dynamic E5 v3 Turbo + IA/CLR/SA Undervolt (`SnowMod v5.5`)**: `A134C001` v5.5 (`IntelSetup = 0x17C5`, diag `Du99A134Dig`) + `Du99MpAll` v5 (`425CA10D`, `MP_ENABLE_SA_CSR=1`) + `PpmInitialize` 3-site `sigB` patch + `A134S3Pei` v5.5. Sweet-spot defaults: `Core -30 mV / CLR -20 mV / SA 0 mV`, `Offset Prefix = [-]`, `PL1/PL2 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Package C State = C0/C1`. (`_DEF` restores stock defaults.)
- **Stock Native Resizable BAR**: Stock `PciBus` (`68,736 B`) kept byte-identical (`Setup[0x15]` Above 4G, `Setup[0x16]` Re-Size BAR). Sweet-spot enables both and disables CSM out of the box — no `ReBarState.exe` needed.
- **Microcode Cleanup & Branding**: Removes only `0x000306F2` (rev `0x3D`) from `FV[3]` while keeping E5 v4 `0x0406F1` (`0xB00002E`) and pinned `MPDT` + synced `FIT`. Includes `SnowModBrandDxe` v5.5 (`5A90D301`) and `SnowModGopLogoDxe` (`5A90D302`, `7BB28B99` replaced with equal-length `PAD`).

## Checksums

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `bak/zxdu99d4-1.41-ch341-ftp-fullbackup.rom` | `16,777,216` B | `f6ee82c0b0103d819a47ac4cfc9d0e49` | `0c464a94ccc9077b5a30f9d9d08a67299d5564138234042f814877ebc9dbbec6` |
| `DU99D4ZH.ROM` | `16,777,216` B | `6f07b43825dd18e6a2d85b68a4b4ffa8` | `6babd5ebb0b9ac88ee84f146e717eecb3a43cc8859b14f93f0ce6ae6aca9913a` |
| `DU99D4ZH_8M.bin` | `8,388,608` B | `151f92b50f875341447923a353b1e66a` | `0ad3c3d5eaed32a316b63cbeb45ec32e9d3a93472fca1647ae785b70ceaab38d` |
| `DU99D4ZH_DEF.ROM` | `16,777,216` B | `abb8094413bb8237003b719443f80110` | `faf737d63d9ee64cb6bc4a08f902eda9e227de1917a88a68e29559719251fc0f` |
| `DU99D4ZH_DEF_8M.bin` | `8,388,608` B | `035f575a3e89d26b1238b96e8af14162` | `f81007fde605cac8cb79b2bc84151c1f0129111280bc49a230a782879b71ddd8` |
