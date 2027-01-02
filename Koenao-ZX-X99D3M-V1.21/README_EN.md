# KOENAO ZX-X99D3M V1.21 (`99D3M006` 8MB BIOS-Only SnowMod v5.6)

> `兼容性体检.bat` is read-only and never runs FPT. Press C after review to copy the report. Share only the compatibility JSON—never raw logs or backups.

> **Windows Flash Kit v6.5**: Run `一键刷写BIOS.bat`. Menu numbers follow `board.json` and the actual files present. `B` = backup only, `R` = restore backup, `I` = info. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore).

### Variant Selection Guide (MBR Systems MUST Use `_DEF`)

| Variant | Image File | Default Preset | Recommended For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D3M121ZH_DEF_8M.bin` | All mods kept; CSM On, Above 4G/ReBAR Off, `0 mV` | **MBR system drives (Legacy boot)**, legacy GPUs (`R9 390`, `HD 6850`, non-GOP cards), or uncertain compatibility |
| **Sweet-Spot Defaults** | `D3M121ZH_8M.bin` | CSM Off, Above 4G/ReBAR On, v5.5 sweet-spot preset | Confirmed **GPT (UEFI boot)** systems with UEFI/GOP GPUs supporting Above 4G/ReBAR |

> **Board**: KOENAO `ZX-X99D3M V1.21` (`$FID = 99D3M006`, BIOS date `2024-03-05`, DDR3, Nuvoton `NCT5532D`, Realtek `ALC892`, **8 MB pure BIOS region**)
> **Verification**: ✅ Community-tested ([Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79): `@TigerShota`, `E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G`, `_DEF` build `D3M121ZH_DEF_8M.bin` booted cleanly, bilingual BIOS menu, `SmOcSnap` diagnostics, and 10-core full-load all-core turbo `3.39–3.40 GHz` verified)
> **Source**: [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) (`@TigerShota`) | [中文说明](README.md)

> [!IMPORTANT]
> **8 MB Pure BIOS Region Only**: The stock dump contains only the 8 MB BIOS region (no IFD/ME prefix). This kit ships **ONLY 8 MB images (`D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin`) and `-bios` scripts**. Prefer matching your board's native `$FID = 99D3M006` first. Community testing confirmed 8 MB cross-flash compatibility with KOENAO `ZX-D3M V1.2 (99D3M005)` (see note below). **Never cross-flash with `Yingjie ZX-X99D3M V2.1 (9D3MR202)` or other `ZX-X99D3` revisions (`JX9D3205` / `X99D3201` / `KLX99109` / `KLX99117`).**

> [!TIP]
> **Community Cross-Flash Notes (2026-12-30 · Bilibili user 风挽寄遥舟)**
> 1. **8 MB Cross-Flash with `V1.2`**: Confirmed on real hardware that this board (`ZX-X99D3M V1.21 / 99D3M006`, newer `2024-03-05` base) and [KOENAO ZX-D3M V1.2](../Koenao-ZX-D3M-V1.2/README_EN.md) (`99D3M005`) are 8 MB BIOS-region cross-flashable with all functions working normally.
> 2. **Fix for `SYSFAN` Speed Control & Missing `EFI Shell`**: If `SYSFAN` cannot adjust fan speed or `EFI Shell` is missing, cross-flashing [KINGBOX X99Ultra-D3](../Kingbox-X99-Ultra-D3/README_EN.md) (`$FID = X9UD3001`, **8 MB `-bios` region only**) resolved both issues.
> 3. **Safety Caveat**: Cross-flashing is community-tested on specific batches and hardware revisions may vary — always back up your stock BIOS first, flash only the 8 MB BIOS region (`-bios`), keep an SPI programmer handy, and clear CMOS afterward.

## Key Features
- Removes `0x000306F2 rev 0x43` microcode while keeping E5 v4 `0x0406F1:0x0B000036`, `MPDT`, and `FIT`; injects `A134C001` v5.6 (`D3m121A134Dg`), `A134S3Pei` v5.6, and 3-site `PpmInitialize` anti-overwrite (`sigB`).
- Keeps stock native `PciBus` Resizable BAR (`3C1DE39F`, 69,216 B, untouched).
- Unlocks `OverClocking Feature` (`0x03F0`), `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), `XE Ratio Limit` (`0x0381`), `PP0_CURT_CFG_CTRL_MSR` (`0x03A3` / `MSR 0x601`), and adds `Form 0x0081` (`Memory Timings & Voltage Override`) under `Form 0x0004` with full `$SPF` synchronization.
- Aligns `GraphicsConsole` / `CsmVideo` Mode 0 to `800×600`; rebuilds clean `FV[0]` StdDefaults; syncs 4 default stores (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd=Enabled/Auto (1.2x/1.4x TDP)`, `Tau=56s`, `C0/C1`, `CSM=Disabled`, `Above 4G/ReBAR=Enabled`, `OpROM=UEFI`) in the sweet-spot image, while `*_DEF` restores clean stock defaults.
- Bilingual localization with `SimSun 16px` SimpleFont (894 glyphs, 0 missing), `SnowModBrandDxe` (`SnowMod-D3M121-v5.6`), and `SnowModGopLogoDxe`.

> [!CAUTION]
> **Anti-Garbled Warning**: Never enable `Above 4G Decoding` while `CSM = Enabled` and `Video OpROM = Legacy`. First set `Video OpROM = UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`. Clear CMOS if the BIOS menu becomes garbled.

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
| :--- | :--- | ---: | :--- | :--- |
| `D3M121ZH_8M.bin` | Sweet-spot 8MB BIOS region (`-bios`) | `8,388,608` | `F4548602F9C6F183BDAF60E5C5F0B6CD` | `12D5022E9A083EBFB95947CE08661614C226D6765335CA8AD26BA35CAB995A0F` |
| `D3M121ZH_DEF_8M.bin` | Stock-default companion 8MB (`-bios`) | `8,388,608` | `4A03D7DBAEB9AD888681F24BF1421CD0` | `6FB58A0B2F1D953ADCB99086F0667C2B8BD7FFCDB3F09B528DBCF3D474F8C467` |
| `原厂底包/ZX-X99D3M_V1.21.rom` | Stock 8MB BIOS backup | `8,388,608` | `49938E149BEA409BEC7BC66718FC17F3` | `6FD101B367CF487F2FD5E3D7D09D4C0881BA6F6CA256F2EF0139DF70BB969EB2` |
