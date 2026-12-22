# KOENAO ZX-D3M V1.2 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-D3M12-v5.4`)

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为科脑 ZX-D3M V1.2（DDR3，$FID=99D3M005，2023-10-25，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与英捷 ZX-X99D3M V2.1 (9D3MR202) 或科脑其它 ZX-X99D3 型号混刷！

## Stock Baseline
- **Model**: KOENAO ZX-D3M V1.2
- **Memory Type**: `DDR3`
- **`$FID` / BIOS Date**: `99D3M005` / `2023-10-25`
- **PCH / `PCHSTRP0`**: 8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**: `原厂默认`
- **`IntelSetup` / `Setup`**: `0x17CA` / `0x56`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `bak/99D3M005.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x43` microcode and keeps `0x406F0:0x14`, `0x406F1:0xB000036`, `0x306F0:0xFFFF0017`, `0x306F1:0x14`; injects `A134C001` v5.1 fully dynamic all-core turbo + three-way negative voltage offsets (default offset `0 mV`, prefix `[-]`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C2 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `WIN10_11_MCUPDATE_TOGGLE.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D3M12ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `97FDE1703A354E7F2204244C2FD97B8C` | `AACB05B32C9B782B5253E44421C3302D44EFDCDC3A584D957621E0F60646E939` |
| `D3M12ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `7B7D51FDD60DE4CE4BD63E505455FF8D` | `D17EFD22519596D862162F13D9F210BA5BF425ACE3B24CA3F57F45631E1FB6EC` |
| `D3M12ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `EF378122B5A694D576419F6CE14C0DE6` | `602992B8B2FCD141A3EB53DC12EB2E3464C9599350EB360840592D971B689779` |
| `D3M12ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `07016163E2A7089B72A34EBC6E6B7D28` | `E416BA32B5D5095205C94FC1340EF94A68DC12D55F00F6193A9B63CA1478A862` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
