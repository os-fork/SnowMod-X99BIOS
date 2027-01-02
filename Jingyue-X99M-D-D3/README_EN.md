# JGINYUE X99M-D D3 V1.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99MD3-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99MDZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99MDZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
- **Archived Stock**: `原厂底包/X99VG002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.6 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99MDZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `B9BC8EFB7A7AF6280761B436E0F0B3BB` | `646026BE0A5F9DA03899596BFB7C95817D9FFEBB3A416511A70A6186956B0B38` |
| `X99MDZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `CF109257062B97B2FF4AC82FAC14535B` | `888973B33FE8A0DF1F3A838670961F85404B0E331558C8005E9BB1B529305448` |
| `X99MDZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `CE026F67B0A12E6DDCFB0738849089FF` | `EC3277A311BF010D2704FF669C0EB60E410F4420597CDF6CA8397C65FD3185A3` |
| `X99MDZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `C0DAA35C8C4C983C817FCED71BCE1FF7` | `ED0E419B2B609731A2257BD121A1BD8AE4B5CD7CC3458820D72A6C2A3E7516FC` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
