# aigo X99M D4 MAX V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-D4MAX10-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为爱国者 aigo X99M D4 MAX V1.0（DDR4，$FID=X9MDM001，2024-06-05，C612，16MB SPI）；严禁与 DDR3 版 X99-D3MAX (X9MD3001) 或 X99L D3 (AGX99111) 混刷！

## Stock Baseline
- **Model**: aigo X99M D4 MAX V1.0
- **Memory Type**: `DDR4`
- **`$FID` / BIOS Date**: `X9MDM001` / `2024-06-05`
- **PCH / `PCHSTRP0`**: C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Sweetspot defaults enable S3 (`ACPI Sleep State = S3`)
- **Archived Stock**: `bak/X9MDM001.rom` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D4MAXZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `145381B49C588837397DCA618A6FFF88` | `4A39119A4419E0A38488AE2EE5D31DE807E50C162C025C3B2E19222965E85E3A` |
| `D4MAXZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `824D5CD41194EA5EE0DB7E0E82C9486F` | `7D1BFFF8261C2FC3CA388B7A3CEE4D4CE593A9C279A27F320407958BD6CA5A58` |
| `D4MAXZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `55C67B669C6D0592E28D07B97151656A` | `2028B583C5EA9D49D54A7CB08A304E72178BD459AE8300278596392BEFB9AA1D` |
| `D4MAXZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `75AA8AB0728FCFC370528F29BF4D592F` | `EFFC26BD96854806B4E4DA3B767EF4CBA4F3985CDB4C9DC2BBFC57B14832BE29` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
