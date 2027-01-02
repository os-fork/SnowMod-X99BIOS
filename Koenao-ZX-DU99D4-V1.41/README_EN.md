# Koenao ZX-DU99D4 Dual-Socket V1.41 (SnowMod-X99BIOS v5.6 Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `DU99D4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `DU99D4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Board**: Koenao ZX-DU99D4 Dual-Socket V1.41 (Dual LGA2011-3, **DDR4**, Intel C612 PCH `SPS 3.1.3.38`, `PCHSTRP0=0x4120D783`, `$FID = DU994400`, BIOS date `2024-09-11`, 16 MB SPI Flash) | **Status**: ⚠️ **Untested on real hardware** — always back up the full 16 MB SPI chip before flashing
> **Quick Links**: [📥 Download Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-DU99D4-V1.41/Koenao-ZX-DU99D4-V1.41-flash-kit.zip) | [中文说明](README.md)

Built on the CH341 full backup [`原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom`](原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom) (`(09/11/2024)ZX-DU99D4 V1.4`, `$FID = DU994400`). The first 8 MB IFD / C612 `SPS 3.1.3.38` region is preserved byte-identically.

## Key Features

- **Bilingual Chinese/English UI + `SimSun 16px` SimpleFont (`900` glyphs, 0 missing)** across `Setup`, `Platform`, and `AMITSE` (`AMITSE` `.rsrc` banner preserved untouched to protect resource directory integrity).
- **Dual-Socket Dynamic E5 v3 Turbo + IA/CLR/SA Undervolt (`SnowMod v5.6`)**: `A134C001` v5.6 (`IntelSetup = 0x17C5`, diag `Du99A134Dig`) + `Du99MpAll` v5 (`425CA10D`, `MP_ENABLE_SA_CSR=1`) + `PpmInitialize` 3-site `sigB` patch + `A134S3Pei` v5.6. Sweet-spot defaults: `Core -30 mV / CLR -20 mV / SA 0 mV`, `Offset Prefix = [-]`, `PL1/PL2 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Package C State = C0/C1`. (`_DEF` restores stock defaults.)
- **Stock Native Resizable BAR**: Stock `PciBus` (`68,736 B`) kept byte-identical (`Setup[0x15]` Above 4G, `Setup[0x16]` Re-Size BAR). Sweet-spot enables both and disables CSM out of the box — no `ReBarState.exe` needed.
- **Microcode Cleanup & Branding**: Removes only `0x000306F2` (rev `0x3D`) from `FV[3]` while keeping E5 v4 `0x0406F1` (`0xB00002E`) and pinned `MPDT` + synced `FIT`. Includes `SnowModBrandDxe` v5.6 (`5A90D301`) and `SnowModGopLogoDxe` (`5A90D302`, `7BB28B99` replaced with equal-length `PAD`).

## Checksums

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom` | `16,777,216` B | `f6ee82c0b0103d819a47ac4cfc9d0e49` | `0c464a94ccc9077b5a30f9d9d08a67299d5564138234042f814877ebc9dbbec6` |
| `DU99D4ZH.ROM` | `16,777,216` B | `ea40fdc991ea3768f493cf8dc0f8405d` | `dd65beabf5db8eed7cb4c98f9122ae9a0aa84b394673369684317f485522f931` |
| `DU99D4ZH_8M.bin` | `8,388,608` B | `2a8ee32b8a3d3d9eb85eb95bcc5a2dad` | `e660c78bcb889998e605cefdf148d8f0b3b825f773a73413a101d556bf3f0f05` |
| `DU99D4ZH_DEF.ROM` | `16,777,216` B | `8cde077a3460f4551651c1508f4bfdbd` | `849cd139e66aee9dab885db879d45e010427315077320b54f2dd6c88614771e3` |
| `DU99D4ZH_DEF_8M.bin` | `8,388,608` B | `5d12b0a00cbf71820ed05c46cfdc134c` | `a23be95a835704b09bda9661db1b881a49dd7c54c14dc2118d193a6949a32539` |
