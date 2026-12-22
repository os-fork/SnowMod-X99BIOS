# Koenao X99E3 V1.4 (`X99P3003`) — SnowMod-X99BIOS v5.4

> ⚠️ **Untested on physical hardware** | Modded from the 16 MB programmer dump `Koenao_X99E3_V1_4_MX25L12833F.BIN` (`$FID = X99P3003`, `02/22/2024`, SMBIOS `INTEL / X99E / V1.0`). **All 1,505 runtime dirty NVARs in the stock dump have been wiped**, rebuilding `FV[0]` cleanly from the factory `9221315B` template.

## 1. Board & Stock Baseline

| Item | Value |
| :--- | :--- |
| Brand / Model | Koenao X99E3 V1.4 (`$FID = X99P3003`, single-socket, DDR3, `NCT5532D`) |
| `$FID` | `X99P3003` (unique FID, SMBIOS `INTEL / X99E / V1.0`) |
| Stock BIOS Date | `02/22/2024` (8-series PCH `ME 6.0.30.1199` / `PCHSTRP0 = 0x0020D7A2`) |
| Stock Archive | [`bak/Koenao_X99E3_V1_4_MX25L12833F.BIN`](bak/Koenao_X99E3_V1_4_MX25L12833F.BIN) (16 MB, `MD5=9819999b95dea97babdd32b1b6e68a8f`) |
| First 8 MB (`IFD+ME`) | Preserved byte-for-byte |

## 2. Highlights

- **Dirty NVRAM Wipe**: Stock `FV[0]` (`0x800000..0x840000`) contained 1,505 runtime NVAR markers (~250 KB used). Rebuilt cleanly from factory `9221315B` `StdDefaults`, leaving `0x840000..0x880000` erased (`0xFF`).
- **Targeted `0x000306F2` Microcode Removal + `FIT`/`MPDT` Sync**: Removed only `0x000306F2 (rev 0x3D)` from `FV[2]` microcode FFS (`17088572`); kept `0x000306F1 (0x80000013)`, `0x000406F0 (0x14)`, and Broadwell-EP `0x000406F1 (0x0B000038)` with `MPDT` pinned at its original offset. Updated `FIT` pointers (4→3 active slots) and checksum.
- **Native Resizable BAR (`PciBus`)**: Stock `PciBus` (`69,152 B`, byte-identical to `Soyo-X99E-D3`) natively supports ReBAR (`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR). Kept untouched and enabled by default in the sweetspot build (no `ReBarState.exe` needed).
- **`A134C001` v5.4 + `PpmInitialize` 3-site Patch + `A134S3Pei`**: Injected `A134C001` v5-C (`IntelSetup = 0x17CB`, 3-rail independent `[-]` undervolt), patched `PpmInitialize` (`3FFCAE95`), and injected `A134S3Pei` in `FV[2]` (stock `Setup` IFR only exposes `Suspend Disabled` for `ACPI Sleep State`, kept at `0`).
- **Form `0x0081` & `$SPF` Sync**: Inserted an `EFI_IFR_REF` (`QID=0x2852`) in `Form 0x0004` pointing to **`Form 0x0081` (Memory Timings & Voltage Override)**, shifted 2,110 `$SPF` pointers, and synced `CONTROL_INFO` / `PageParentID` (`0x25→0x92`).
- **4-Way Defaults + `_DEF` Companion + Branding & Localization**: Sweetspot disables CSM, sets Boot option filter to `UEFI only`, sets Storage/Video/Other OpROM to UEFI (stock Network OpROM has no UEFI option, kept at `0 = Do not launch`), enables Above 4G/ReBAR/C2 Package C-State, defaults `Core/CLR/SA` Offset Prefix to `[-]` (`0 mV`), and sets inverted `Overclocking Lock = 1` (Disable). `X99E3ZH_DEF` restores factory defaults for legacy non-GOP GPUs. Includes `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese localization (899 glyphs, 0 missing).

> [!CAUTION]
> **Avoid garbled Chinese BIOS UI**: When using `_DEF` or with CSM enabled, **do NOT enable `Above 4G Decoding` while `Video OpROM` is set to `Legacy`**. Clear CMOS with AC unplugged if this occurs.

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`X99E3ZH.ROM`** | `16,777,216 B` | `2e8449750d4ceba219420288ae021737` | `ca47c7889087d3617135a4d32013ea8ce6ce3c9f1209917ea025f7826f086917` |
| **`X99E3ZH_8M.bin`** | `8,388,608 B` | `df58922482802430feb77861d461249e` | `ac8e544598321ec45c28955d30e5d824c97a81da602a73b23740598679f45da5` |
| **`X99E3ZH_DEF.ROM`** | `16,777,216 B` | `cc3ee8ac739f5c65f340d75b63b3fa5a` | `5963f92fcfba070f962920f5069ff65c8583c56ee6efe2e2cd5c7bbdcceaa68f` |
| **`X99E3ZH_DEF_8M.bin`** | `8,388,608 B` | `edffddce3c864f0c2b76dd73eb26e7fd` | `73fe259172f61fadfd95e508135f85da9f8ab9b931d817dff1d3d5b8c660968f` |
| [`bak/Koenao_X99E3_V1_4_MX25L12833F.BIN`](bak/Koenao_X99E3_V1_4_MX25L12833F.BIN) | `16,777,216 B` | `9819999b95dea97babdd32b1b6e68a8f` | `54bf9c50777f4f78644236cb0c834b67a5c750f6333a338df7445aa76ea54de8` |

## 4. Flashing

- **Cross-flash warning**: Verify `$FID = X99P3003` (`02/22/2024`, 8-series PCH `ME 6.0.30.1199`, `NCT5532D`, SPI `MX25L12833F`). Do NOT cross-flash with `Soyo X99E-D3 (X9P31003)`, `Angxun X99-P3 (X99P3005)`, `KLX99115`, etc.
- **Windows**: Run `FLASH_WINDOWS_X99E3_BIOS_ONLY.bat` (recommended) or `FLASH_WINDOWS_X99E3_FULL.bat` as Administrator. Use `_DEF` for legacy non-GOP GPUs.
- **DOS**: Use `X_X99E3.bat` or `X_X99E3_NOBACKUP.bat`.
- **SPI Programmer**: Write the full 16 MB `X99E3ZH.ROM` (or `X99E3ZH_DEF.ROM`), then unplug AC and clear CMOS.
