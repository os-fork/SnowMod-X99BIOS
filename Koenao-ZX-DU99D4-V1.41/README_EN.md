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
| `DU99D4ZH.ROM` | `16,777,216` B | `1e52084584425234212d6c0e2151e89d` | `1649250c4348d05e16988804d5a8a3ddf5c795ae2d6ead22c4bd8f67fe79c447` |
| `DU99D4ZH_8M.bin` | `8,388,608` B | `fe5ebf197806292e395a4376c6589f7a` | `92886eb6a2b8b28d71eb91ec5e5b3f196c6ee436f864476b368db69aa98e6ea5` |
| `DU99D4ZH_DEF.ROM` | `16,777,216` B | `0e49273598a071825c942b2c024b398e` | `ea4913bbe99bb04c782f4f04230f350a3ae30678bd9907cb8bfc3cf7262f219a` |
| `DU99D4ZH_DEF_8M.bin` | `8,388,608` B | `a668ae65f168a38b3d1dfb979bb40ea0` | `2a62f2a2c975c8df4a646d636511fbe2b388cf4268e521413c344a8d6cc55db4` |
