# Koenao X99E3 V1.4 (`X99P3003`) — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99E3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99E3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ⚠️ **Untested on physical hardware** | Modded from the 16 MB programmer dump `Koenao_X99E3_V1_4_MX25L12833F.BIN` (`$FID = X99P3003`, `02/22/2024`, SMBIOS `INTEL / X99E / V1.0`). **All 1,505 runtime dirty NVARs in the stock dump have been wiped**, rebuilding `FV[0]` cleanly from the factory `9221315B` template.
>
> **Same-Base Dedup Compatibility (verified 2026-12-30)**: Byte-by-byte comparison confirms **`科脑X99E V1.3 DDR3版本原BIOS.rom`** (`16,777,216 B`, `MD5=619ac038d2e025a68118b42925ef9525`, `SHA-256=52a0548f92d8ca32829fd72a5a36934ad49f19d2baac7f9133f662b25a946649`, `$FID = X99P3003`, `02/22/2024`, `ME 6.0.30.1199`) has **0-byte difference** across `IFD+ME`, `FV_MAIN`, `FIT`, `FV_BB`, and `StdDefaults` (`6,400 B`) — differing only in runtime NVRAM. **Koenao X99E V1.3 DDR3 uses this exact firmware; no duplicate board folder is needed.**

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
- **`A134C001` v5.5 + `PpmInitialize` 3-site Patch + `A134S3Pei`**: Injected `A134C001` v5.5 (`IntelSetup = 0x17CB`, 3-rail independent `[-]` undervolt), patched `PpmInitialize` (`3FFCAE95`), and injected `A134S3Pei` in `FV[2]` (stock `Setup` IFR only exposes `Suspend Disabled` for `ACPI Sleep State`, kept at `0`).
- **Form `0x0081` & `$SPF` Sync**: Inserted an `EFI_IFR_REF` (`QID=0x2852`) in `Form 0x0004` pointing to **`Form 0x0081` (Memory Timings & Voltage Override)**, shifted 2,110 `$SPF` pointers, and synced `CONTROL_INFO` / `PageParentID` (`0x25→0x92`).
- **4-Way Defaults + `_DEF` Companion + Branding & Localization**: Sweetspot disables CSM, sets Boot option filter to `UEFI only`, sets Storage/Video/Other OpROM to UEFI (stock Network OpROM has no UEFI option, kept at `0 = Do not launch`), enables Above 4G/ReBAR/C2 Package C-State, defaults `Core/CLR/SA` Offset Prefix to `[-]` (`0 mV`), and sets inverted `Overclocking Lock = 1` (Disable). `X99E3ZH_DEF` restores factory defaults for legacy non-GOP GPUs. Includes `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese localization (899 glyphs, 0 missing).

> [!CAUTION]
> **Avoid garbled Chinese BIOS UI**: When using `_DEF` or with CSM enabled, **do NOT enable `Above 4G Decoding` while `Video OpROM` is set to `Legacy`**. Clear CMOS with AC unplugged if this occurs.

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`X99E3ZH.ROM`** | `16,777,216 B` | `49178aa8f46201fcc2dedb4a935add7b` | `4f6acbdc1a1995a2a6886f2a700f405bf5b653461d2963cb80c38b27af620a56` |
| **`X99E3ZH_8M.bin`** | `8,388,608 B` | `4942043e4fdd1bd3ad59d676d7ef442c` | `f540848e7ef116eda69739bc960300b8cefb806d55ebac57d177f17b22dcd75f` |
| **`X99E3ZH_DEF.ROM`** | `16,777,216 B` | `60d4ec1f8cb6d043eb5988c8df899567` | `f383a4d1ea20f5a9433b5254708e55c9cf7b083aa3a8cdd803f4706241c64ccc` |
| **`X99E3ZH_DEF_8M.bin`** | `8,388,608 B` | `cd474010638b31f49965c59c8fc0a602` | `4a0e1f704683425bf7817f7fab6bdd6f549a5921ac82ebc23421cd52eb8fd464` |
| [`bak/Koenao_X99E3_V1_4_MX25L12833F.BIN`](bak/Koenao_X99E3_V1_4_MX25L12833F.BIN) | `16,777,216 B` | `9819999b95dea97babdd32b1b6e68a8f` | `54bf9c50777f4f78644236cb0c834b67a5c750f6333a338df7445aa76ea54de8` |

## 4. Flashing

- **Cross-flash warning**: Verify `$FID = X99P3003` (`02/22/2024`, 8-series PCH `ME 6.0.30.1199`, `NCT5532D`, SPI `MX25L12833F`). Do NOT cross-flash with `Soyo X99E-D3 (X9P31003)`, `Angxun X99-P3 (X99P3005)`, `KLX99115`, etc.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat`.
- **SPI Programmer**: Write the full 16 MB `X99E3ZH.ROM` (or `X99E3ZH_DEF.ROM`), then unplug AC and clear CMOS.
