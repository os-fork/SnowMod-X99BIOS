# HUANANZHI X99-CD3 GAMING V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-CD3G10-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `原厂底包/X9CDG002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.6 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CD3GZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `860CA8C09D7ECE81ECAEC5859B222075` | `885E03DF17F67922C8D39175B8113CB75810AB9A65F5CEA988411E9D200653C1` |
| `CD3GZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `87CEF5C3A2BC1D227EA738671633BFF1` | `F912609D3A662EC4BAD91F5FDA30AEB7D2FA6C4358C4504D271037BBD589AEA3` |
| `CD3GZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `DE2EAF0DAEAD860A5E84D8D7A8B16E60` | `9594EF8628FEBE359F8CF5BB896095C86DAC93F6D4B9B3B58BFE9DC6852B9BD8` |
| `CD3GZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `1CE88B78D3FD1D780A925A412A193656` | `E59D1F9168E239769E42C63568248F51BBA396E7C2C741B994F1B0C5109AFF9C` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
