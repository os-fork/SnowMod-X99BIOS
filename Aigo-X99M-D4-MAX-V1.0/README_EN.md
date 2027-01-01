# aigo X99M D4 MAX V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-D4MAX10-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D4MAXZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `D4MAXZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.5 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D4MAXZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `FC62202D03DD9521C56307D9C301577E` | `F3B4B76B62943F37CECBE3A56998B2E07E5E8F81D886461A9505EEA8A6A0602F` |
| `D4MAXZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `CFB6D4CAADAAAB49683C5AEBB7071A03` | `48B1F7C0E17C6C6A5D44A3C26D13385BA3D8FD43D7B0BF98754F1E1CA0685B70` |
| `D4MAXZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `D78D1E813AA0B0274F9CD97F898EAEC2` | `43D70EBB224D45FED8AF07523AE12C1911DD33B11A8BF7FFF04C4EC3F15371BE` |
| `D4MAXZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `3678C702653BE2B90DD08384EE56D2BB` | `F4C51EACA5C3F6D7D90F5B765560142EC815A181B6CB12884148EC5CE27E0BB1` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
