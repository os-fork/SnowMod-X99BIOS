# Koenao-Family X99 (`KLX99115`) — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
| Stock Archive | [`bak/YBIOS.rom`](bak/YBIOS.rom) (16 MB, `MD5=2818862936a6b2146e517bb0e3387fcd`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte |

## 2. Key Modifications

- **Live NVRAM Wipe**: Erased all 904 (`FV[0]`) + 856 (`FV[1]`) runtime variables; rebuilt `FV[0]` as a clean single `StdDefaults` volume from `9221315B` and erased `FV[1]` to `0xFF`.
- **Stock `FIT` Microcode Pointer Repair (`+0x210`)**: Stock `YBIOS.rom` already lacked `0x000306F2` (keeping `0x406F0`, `0x406F1 rev 0x0B000036`, `0x306F0`, `0x306F1`, and `MPDT`), but `FIT[1..4]` were shifted `-0x210` bytes early; all 4 `Type=0x01` entries were repaired and the `FIT` checksum recomputed.
- **Native Resizable BAR (`PciBus`) Preserved**: Disassembly confirmed stock `PciBus` (`69,216 B`) natively reads `Setup[0x1D]` (Above 4G) and `Setup[0x1E]` (Re-Size BAR); enabled by default in the sweetspot build with no `ReBarState.exe` required.
- **`A134C001` v5.5 + `PpmInitialize` 3-Site Patch + `A134S3Pei`**: Injected `A134C001` v5.5 (`IntelSetup = 0x17CA`), patched `PpmInitialize` (`3FFCAE95`), and injected `A134S3Pei` in `FV[3]` (`ACPI Sleep State` kept at `0` per stock IFR options).
- **Hidden Menus, `Form 0x0081` + `.rsrc` Expansion & `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`; expanded `Platform` `.rsrc` by `+0x20` (shifting `.reloc`), inserted `Form 0x0081` `EFI_IFR_REF` (`QID=0x2852`) in `Form 0x0004`, and shifted 2,111 `$SPF` offsets plus `CONTROL_INFO` and `PageParentID`.
- **Display Alignment, 4-Store Sync, `_DEF` Variant & Bilingual Localization**: `GraphicsConsole` / `CsmVideo` Mode 0 aligned to `800×600`; sweetspot disables CSM, sets UEFI OpROM, enables Above 4G/ReBAR/C2 Package C-State, defaults `Core/CLR/SA` offset sign to `[-]` (`0 mV`), and sets inverted `Overclocking Lock = 1` (Disable). `KL115ZH_DEF` restores factory defaults for legacy non-GOP GPUs. Includes `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese localization (890 glyphs, 0 missing).

> [!CAUTION]
> **Avoid Garbled Chinese BIOS**: When using `_DEF` or with CSM enabled, **do NOT enable `Above 4G Decoding` while `Video OpROM = Legacy`**. Clear CMOS if garbled text occurs.

## 3. Image Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`KL115ZH.ROM`** | `16,777,216 B` | `601f767ca6100982df25312737b18b26` | `6398c851496f1b7d91883a45d5efc2a2651d539ccc09c1edc5bbab182d692017` |
| **`KL115ZH_8M.bin`** | `8,388,608 B` | `f9f76863316b25beff4127457288803f` | `ea2d353304b2cac72de2b614f0f69a5de5049220532a38a17e2167e65dae22fa` |
| **`KL115ZH_DEF.ROM`** | `16,777,216 B` | `7d101157f4cfa68bf08228670549961a` | `e8ee66b82cb4856795a6e9e7c33c220c3daf9521693e3a596b4b39f3c66ae1ad` |
| **`KL115ZH_DEF_8M.bin`** | `8,388,608 B` | `3342f64003093b0b5f908bc51d215940` | `3c7f432fd0275850a707c4bf51f0390e40eb78a2d2a52fe41bf27aad6ab935ed` |
| [`bak/YBIOS.rom`](bak/YBIOS.rom) | `16,777,216 B` | `2818862936a6b2146e517bb0e3387fcd` | `4415c9d866c51d49f17517bf50217358dc1512f74daec78ced698d47a0573867` |

## 4. Flashing Instructions

- **Anti-Cross-Flash Notice**: Verify `$FID = KLX99115` (`12/03/2024`, 8-series PCH `ME 9.1.37.1002`, `NCT5532D`). Do NOT cross-flash with `KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat`.
- **SPI Programmer**: Flash the full 16 MB `KL115ZH.ROM` (or `KL115ZH_DEF.ROM`) and clear CMOS afterwards.
