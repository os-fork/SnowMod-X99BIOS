# HUANANZHI X99-CD3 GAMING V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-CD3G10-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为华南金牌 X99-CD3 GAMING V1.0（DDR3，$FID=X9CDG002，2025-02-12，C612，16MB SPI）；严禁与同日期的 DDR4 版 X99-CD4 GAMING (X9CD4002) 混刷！

## Stock Baseline
- **Model**: HUANANZHI X99-CD3 GAMING V1.0
- **Memory Type**: `DDR3`
- **`$FID` / BIOS Date**: `X9CDG002` / `2025-02-12`
- **PCH / `PCHSTRP0`**: C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `bak/X9CDG002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CD3GZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `9BEB2625C96E5818F72F34F5C538D2A5` | `EEDC701C2A512424E9A557388DADBCAD820D10FEC289DCA7010AE63B0B1396B0` |
| `CD3GZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `5D8E90AFD07FB4964B9CA9E3D1D70970` | `3C9F897AFCFC19EAB74F2350F95ED9FCF1587303D6D6A97018923CAAE976A371` |
| `CD3GZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `CB99F48856030F70F9718CB862BD3D11` | `61C9995CF676F89DCC9F816EA3EB8846428042AF7AD3057DAD9B5432306062BE` |
| `CD3GZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `489DA786345110E9A0F8B8E143D99DC1` | `2F882423C50ECB9A525230654C92EDD56FAC718C0E9C33C9F361E9097B68371C` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
