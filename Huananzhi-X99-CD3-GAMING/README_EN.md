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
| `CD3GZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `B63079AEAF5C898480063AE3639BEDBF` | `82AEF96CB33510A8AFD214FC9ADA1885A4FB82D26257E7C989EB39F37BC03107` |
| `CD3GZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `E0C5F68ADD39572A72B6D6FB7390E59C` | `8D23D468E926BB9E9A67BDD53AE73F7FBE58D1C0B0B74F41A9370FE8C120A988` |
| `CD3GZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `68A48AD9F6E3753908CF377C9F300ADB` | `940BCBDEBBC86BB5DA22D454D105E00024B734DB24382059AF64D5E3C6499CBF` |
| `CD3GZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `9401C6C3D515D347D6C3378F45DC7AB8` | `4D8773BAB7F0425CEA56EB67D452861946B3CACCF031A5E00D4638DFBBD4CC9D` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
