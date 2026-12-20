# JGINYUE X99M-D D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99MD3-v5.1`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为精粤 X99M-D D3 V1.0（DDR3，$FID=X99VG002，2023-10-27，8系桥 PCHSTRP0=0x0020D7A2，16MB SPI）；严禁与 X99M-H D3、X99M-PLUS D3 或 X99M GAMING D3 混刷！

## Stock Baseline
- **Model**: JGINYUE X99M-D D3 V1.0
- **Memory Type**: `DDR3`
- **`$FID` / BIOS Date**: `X99VG002` / `2023-10-27`
- **PCH / `PCHSTRP0`**: 8系拆机桥 (PCHSTRP0=0x0020D7A2)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `bak/X99VG002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99MDZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `2F4E941537A69BD57A3FE921AFAB83DD` | `165A016EB0F828578444B00A800196EDABED21A34BCF0D183F8558D4D7540D0B` |
| `X99MDZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `277DA3C20239A59BD3783B559E463202` | `3710D66E59C9DB166F0F6269E9E0219825FD67A553CEE7938D037F301E2D2562` |
| `X99MDZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `A695EDE020E49405CB6D59BAB8277B56` | `68A03E076D280591CBF1B7621A2FA816565D52C958AF744967B5C24E466B1825` |
| `X99MDZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `19DC6826F496F0E751E40C5A198DC9C2` | `40B9407B170FF40F69A787C48D49CFA2EFB9BF47DCEA63423C2F9598293E4F63` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
