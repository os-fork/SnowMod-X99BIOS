# JGINYUE X99 GAMING9 ATX (V2.0) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-GM9-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `GM9ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `GM9ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: Confirm the board is a JGINYUE X99 GAMING9 ATX (V2.0) ($FID=X9GM9001, 2023-02-10, Intel C612, PCHSTRP0=0x41209783, 16MB SPI); do NOT cross-flash with JGINYUE X99M/9D3/8D3/8D4/TITANIUM/X99I-SERVER series!

## Stock Baseline
- **Model**: JGINYUE X99 GAMING9 ATX (V2.0)
- **Official Source**: [JGINYUE official site](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/64); built from the clean stock restore image `JGINYUE_X99M.bin` inside the `2024-06-22` official package (not `JX_BIOS.bin`, which carries the legacy fixed-undervolt module; the other two official links dated `2023-03-28` / `2022-11-02` now return 404)
- **Memory Type**: `DDR3/DDR4` mixed (2*DDR4 + 4*DDR3; simultaneous mixing is not supported — refer to the official documentation)
- **`$FID` / BIOS Date**: `X9GM9001` / `2023-02-10`
- **PCH / `PCHSTRP0` / ME**: Genuine Intel `C612` (`PCHSTRP0=0x41209783`, `SPS 3.1.3.72`)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Stock `PciBus` (`0x7F79`) has no native ReBAR; transplanted `F8D-V2.0` native `PciBus` ReBAR and bound to `Above 4G Decoding` offset `0x48`
- **S3 Sleep**: Sweetspot defaults enable S3 (`ACPI Sleep State = S3`)
- **Archived Stock**: `bak/JGINYUE_X99M.bin` (`16,777,216` B) — MD5 `60C349F284706A233C881C1EB0563DFB` / SHA-256 `1C356FFACBFCC7287B9B0FDF8804BEF8B4392B6F81AAE7D298FC8221761AB1A1`

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and retains `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038` (full E5 v4 Broadwell-EP support retained, with `MPDT` tail marker and `FIT` pointer synchronized); the official note that "chicken-blood BIOS does not support E5 v4" applies only to the old official fixed-undervolt package — this mod keeps the complete E5 v4 microcode set and `A134C001` v5.5 auto-detects the CPU
- Injects `A134C001` v5.5 (`Gm9A134Dig`) for dynamic all-core turbo and voltage control, paired with the 3-site `PpmInitialize` anti-override patch (`sigB`) and `A134S3Pei` (S3 resume restore); default offset `0 mV`, offset prefix `[-]`
- Stock `PciBus` (`0x7F79`) has no native ReBAR (byte-identical to `Juxieshi-X99-MR9D-PLUS-V2.1` stock); the `F8D-V2.0` native `PciBus` ReBAR has been transplanted from the same source and bound to `Above 4G Decoding` offset `0x48`, taking effect directly after clearing CMOS with **no need to run `ReBarState.exe`**
- Unlocks hidden `Platform` IFR menus (`OverClocking Feature` / `XE Ratio Limit`, etc.; 2 suppress/grayout sites)
- Sweetspot 4-store default sync (`FV[0] StdDefaults` + `9221315B` + `$SPF` + `IFR`): `Above 4G Decoding = Enabled (0x48=1)` (ReBAR-linked), `CSM Support = Disabled (0x74=0)`, `Storage/Video/Other PCI OpROM = UEFI (0x7A/0x7B/0x7C=1)`, `ACPI Sleep State = S3 (0x2A=2)`, `OverClocking Feature = Enabled (0x161E=1)`, `Overclocking Lock = Disabled (0x13DC=1, inverted logic)`, `Core/CLR/SA Offset Prefix = [-] (0x1646/0x1681/0x1686=1)` (offset `0 mV`), `Package C State limit = C2`, `CPU C3/C6 report = Disabled`, `PCH DMI ASPM = Disabled`, `MemTest = Disabled`; a stock-defaults `*_DEF` companion is provided (legacy non-GOP GPU compatible)
- Three-layer branding (`AMITSE` top/bottom bar `SnowMod-GM9-v5.5`, `SnowModBrandDxe` `5A90D301`, `SnowModGopLogoDxe` `5A90D302`); professional bilingual Chinese localization + `SimSun 16px` bitmap font (915 glyphs, `0` missing, `0` machine-translation blacklist)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM9ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `1731BBED521C0EA5A91EF3D4E2F1A4F2` | `3AAF4F937DBFC0C13F646351ACAD9420A992056FE4DAD210577B0D621C4D84CE` |
| `GM9ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `7894212F9CC2C347B1EACCA53586D57E` | `D3687D8201D7F38D7B5B3ABD26127B4170AA9B5ED9552BF55F380727F4C0F2A0` |
| `GM9ZH_DEF.ROM` | Stock-defaults companion 16MB (black-screen/legacy GPU protection) | `16,777,216` | `3247EA5AF68962B4F06EAFCC019FE109` | `CC5AE0255FC37CFD6010A35F66B8318E75AE402D91802613559F1B6F23BC3789` |
| `GM9ZH_DEF_8M.bin` | Stock-defaults companion 8MB (black-screen/legacy GPU protection) | `8,388,608` | `C3FB36A2197EDEEF0A406B810A52999F` | `D6E0AB51B75286863F9E9C87E462A3C3A8D4915B29EDD6916C24EFA040C1ECC9` |

> **Garbled-text warning**: When using `*_DEF` or entering BIOS with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese UI will show garbled characters.
