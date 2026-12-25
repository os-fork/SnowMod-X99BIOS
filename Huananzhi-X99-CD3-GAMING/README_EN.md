# HUANANZHI X99-CD3 GAMING V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-CD3G10-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `CD3GZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `CD3GZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.5 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CD3GZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `AE9006056C49A59420B5797771ED1C70` | `84D563EA279A963AF1378DCE08C3B5C521301B7928F4B1687B7235E996AF9CEC` |
| `CD3GZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `DA294FC23727EADBD2EA250EBDC1EA52` | `C5815199D7A9907E9E2C74A6314ECE4F79E955BA9E7E5F96D87BF5FC75B20006` |
| `CD3GZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `6BAECE09BDC09BA8A9F51117E96E11B4` | `5D6D9BC2E279A7F56C8E5A325CF5752F4023A538C86A1D851FE76F13306527FA` |
| `CD3GZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `BD2538F1780D4751352A3D7F9015FB4D` | `26ED71EC2D1B8745B846C4D218612001BC9AA1DC2D54EEBCB398194BE449E6E4` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
