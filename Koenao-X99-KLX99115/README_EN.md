# Koenao-Family X99 (`KLX99115`) — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `KL115ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `KL115ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ⚠️ **Untested on hardware** | Adapted from a user-provided 16 MB full dump `YBIOS.rom` (`$FID = KLX99115`, `12/03/2024`, SMBIOS `INTEL / X99`). Deduplicated against the entire repo with no match; shares the Koenao `KLX99` OEM lineage (`ZX-X99D3 V1.5` / `EV3 V2.0` / `D3M4`). **All 904+856 live runtime NVRAM variables were wiped**, rebuilding `FV[0]` from the clean factory `9221315B` template and erasing `FV[1]`.

## 1. Board & Stock Baseline

| Item | Value |
| :--- | :--- |
| Brand / Model | Koenao-family X99 (PCB silkscreen TBD, `$FID = KLX99115`, single-socket, `NCT5532D`) |
| `$FID` | `KLX99115` (unique FID, SMBIOS `INTEL / X99`) |
| Stock BIOS Date | `12/03/2024` (8-series PCH ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783`) |
| Stock Archive | [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) (16 MB, `MD5=2818862936a6b2146e517bb0e3387fcd`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte |

## 2. Key Modifications

- **Live NVRAM Wipe**: Erased all 904 (`FV[0]`) + 856 (`FV[1]`) runtime variables; rebuilt `FV[0]` as a clean single `StdDefaults` volume from `9221315B` and erased `FV[1]` to `0xFF`.
- **Stock `FIT` Microcode Pointer Repair (`+0x210`)**: Stock `YBIOS.rom` already lacked `0x000306F2` (keeping `0x406F0`, `0x406F1 rev 0x0B000036`, `0x306F0`, `0x306F1`, and `MPDT`), but `FIT[1..4]` were shifted `-0x210` bytes early; all 4 `Type=0x01` entries were repaired and the `FIT` checksum recomputed.
- **Native Resizable BAR (`PciBus`) Preserved**: Disassembly confirmed stock `PciBus` (`69,216 B`) natively reads `Setup[0x1D]` (Above 4G) and `Setup[0x1E]` (Re-Size BAR); enabled by default in the sweetspot build with no `ReBarState.exe` required.
- **`A134C001` v5.6 + `PpmInitialize` 3-Site Patch + `A134S3Pei`**: Injected `A134C001` v5.6 (`IntelSetup = 0x17CA`), patched `PpmInitialize` (`3FFCAE95`), and injected `A134S3Pei` in `FV[3]` (`ACPI Sleep State` kept at `0` per stock IFR options).
- **Hidden Menus, `Form 0x0081` + `.rsrc` Expansion & `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`; expanded `Platform` `.rsrc` by `+0x20` (shifting `.reloc`), inserted `Form 0x0081` `EFI_IFR_REF` (`QID=0x2852`) in `Form 0x0004`, and shifted 2,111 `$SPF` offsets plus `CONTROL_INFO` and `PageParentID`.
- **Display Alignment, 4-Store Sync, `_DEF` Variant & Bilingual Localization**: `GraphicsConsole` / `CsmVideo` Mode 0 aligned to `800×600`; sweetspot disables CSM, sets UEFI OpROM, enables Above 4G/ReBAR/C2 Package C-State, defaults `Core/CLR/SA` offset sign to `[-]` (`0 mV`), and sets inverted `Overclocking Lock = 1` (Disable). `KL115ZH_DEF` restores factory defaults for legacy non-GOP GPUs. Includes `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese localization (890 glyphs, 0 missing).

> [!CAUTION]
> **Avoid Garbled Chinese BIOS**: When using `_DEF` or with CSM enabled, **do NOT enable `Above 4G Decoding` while `Video OpROM = Legacy`**. Clear CMOS if garbled text occurs.

## 3. Image Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`KL115ZH.ROM`** | `16,777,216 B` | `00b95e8e6db34a9ec61372daeff5f1f2` | `d586e288418d325faf8c0ae96932570427f2e34ea1657072f18c75eba6831a32` |
| **`KL115ZH_8M.bin`** | `8,388,608 B` | `2a58d1cc675faaa4c278b1f4042efe6b` | `dbf1082fce6293082505ba612fdd172fbde47ff15f6aab5d20f666f7aed127b3` |
| **`KL115ZH_DEF.ROM`** | `16,777,216 B` | `a8f94c2fe2b4b4e3573ebda7f960c1d6` | `3b9d2a67e200b614e1e46b10d74e35817916930065740a32220a7d9e19061a55` |
| **`KL115ZH_DEF_8M.bin`** | `8,388,608 B` | `197e3203a31c2b3525b1180e11d3640f` | `2d52b6342fee1be6ad677ee39c962ddb7b5022f730fca7b655d54fe01b1bfe1d` |
| [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) | `16,777,216 B` | `2818862936a6b2146e517bb0e3387fcd` | `4415c9d866c51d49f17517bf50217358dc1512f74daec78ced698d47a0573867` |

## 4. Flashing Instructions

- **Anti-Cross-Flash Notice**: Verify `$FID = KLX99115` (`12/03/2024`, 8-series PCH `ME 9.1.37.1002`, `NCT5532D`). Do NOT cross-flash with `KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat`.
- **SPI Programmer**: Flash the full 16 MB `KL115ZH.ROM` (or `KL115ZH_DEF.ROM`) and clear CMOS afterwards.
