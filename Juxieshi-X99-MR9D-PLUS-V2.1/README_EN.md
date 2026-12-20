# MACHINIST X99-MR9D PLUS V2.1 (ALC897) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MR9DP21-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897，$FID=X9D48002，2022-06-25，C612，16MB SPI)；严禁与 X99-K9 / X99-V9S / F-X9D 或其它声卡版本混刷！

## Stock Baseline
- **Model**: MACHINIST X99-MR9D PLUS V2.1 (ALC897)
- **Memory Type**: `DDR4`
- **`$FID` / BIOS Date**: `X9D48002` / `2022-06-25`
- **PCH / `PCHSTRP0`**: C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Transplanted `F8D-V2.0` native `PciBus` ReBAR (bound to `Above 4G` offset `0x48`)
- **S3 Sleep**: Sweetspot defaults enable S3 (`ACPI Sleep State = S3`)
- **Archived Stock**: `bak/X9D48002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Transplanted `F8D-V2.0` native `PciBus` ReBAR (bound to `Above 4G` offset `0x48`), effective right after clearing CMOS with **no need to run `ReBarState.exe`**
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MR9DPZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `11C46FF802DD1ECC8254F5443DB81A22` | `E01BA3134D39372B035FE3C18D95754308750CC7144712AE33075201C74BE166` |
| `MR9DPZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `D240B4E7058110C4222D069E59AAC3CC` | `41325323DFC3BC6D707402A362DD248444BB6DB57E199813E2C9FC9F2CE10EDA` |
| `MR9DPZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `22285549742353E17CDEE7FB38716BF9` | `63021C687E4C6A38C1532BAB83B6ADEDEECC4E681E550D0AB1F65DAF750ECFDF` |
| `MR9DPZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `CEFC511B7522B8851974FD948313C673` | `F49EB204EC0F9EB93C7B174BF682F33C307A8EEB9BD513628F3BF2509CA856A0` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
