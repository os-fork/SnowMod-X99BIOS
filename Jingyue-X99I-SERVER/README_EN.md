# JGINYUE X99I-SERVER — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99IS-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为精粤 X99I-SERVER（单路，$FID=X990A006，2022-04-26，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与精粤 X99M/8D3/8D4/TITANIUM 系列混刷！

## Stock Baseline
- **Model**: JGINYUE X99I-SERVER
- **Memory Type**: `DDR3/DDR4`
- **`$FID` / BIOS Date**: `X990A006` / `2022-04-26`
- **PCH / `PCHSTRP0`**: 8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x87`
- **ReBAR**: Transplanted & relocated `F8D-V2.0` native `PciBus` ReBAR (`Setup=0x87`, `+7/+8`, bound to `Above 4G` offset `0x50`)
- **S3 Sleep**: Sweetspot defaults enable S3 (`ACPI Sleep State = S3`)
- **Archived Stock**: `bak/X990A006.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3C` microcode and keeps `0x406F1:0xB00002A`, `0x306F1:0x14`, `0x406F0:0x14`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Transplanted & relocated `F8D-V2.0` native `PciBus` ReBAR (`Setup=0x87`, `+7/+8`, bound to `Above 4G` offset `0x50`), effective right after clearing CMOS with **no need to run `ReBarState.exe`**
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99ISZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `46450B9AA05624B048D1E9F4295527A8` | `3D5EB0E2879AA914108BFC447DE64B05327A609DA8F2E38C40F4F044306000E7` |
| `X99ISZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `C0506CB25E3FC43C15F3F3B606F9D9C6` | `6FD7D92ADC8A0CDE493DE708BA92E05A2DD9DCBA049895E6F4A47B982183C78A` |
| `X99ISZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `AC84FC7E1779E475683960630165D546` | `C84A3FD1B4B7DC54CDE46A4E4C29A882667F8E9DA044722318769AEE06D3FF21` |
| `X99ISZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `938966A42064361332044B80791D9F0F` | `A8A2416622C5D2B20F3EF909B8F877B0BF6FC281F4B67F3658128217FBD5D945` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
