# ANGXUN X99-XD4 V2.12 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-XD4V212-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `XD4V2ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `XD4V2ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为昂迅 X99-XD4 V2.12（DDR4，$FID=X9XD4006，2026-06-05，C612，16MB SPI）；严禁与旧版 X99-XD4 V2.0 (X9XD4001, 2025-01-04) 或 DDR3 版 X99-XD3 混刷！

## Stock Baseline
- **Model**: ANGXUN X99-XD4 V2.12
- **Memory Type**: `DDR4`
- **`$FID` / BIOS Date**: `X9XD4006` / `2026-06-05`
- **PCH / `PCHSTRP0`**: C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `原厂底包/X9XD4006.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.6 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `XD4V2ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `61C8D1460B8D08597D22FFDCD0715827` | `D881B699560BD353DD70F3BD7C043CE0BDA6B662ACB90BF8E663D807DC190B2A` |
| `XD4V2ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `5AE74451AEB2E51A1EA41238762664F6` | `4072381B84332BA8F10BB07BB19B06A5327A5A87701A807B663AFEC59F3164B5` |
| `XD4V2ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `D0FC410B3D710D1849EB74EBAE27A6FB` | `6C2D16D0F0151BE1B9B56180793F0EF2E7F273A8A168A2704A90C3BF70A7055A` |
| `XD4V2ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `600ED27AAF73877F5ADE969CD922A5E0` | `1609451DC25CC4EE0B07E721D6E1325BD87492D322450948A758F48C4AB7F5F5` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
