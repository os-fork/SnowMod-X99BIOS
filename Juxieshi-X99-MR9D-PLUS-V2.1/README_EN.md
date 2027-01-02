# MACHINIST X99-MR9D PLUS V2.1 (ALC897) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MR9DP21-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MR9DPZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MR9DPZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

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
- **Archived Stock**: `原厂底包/X9D48002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.6 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Transplanted `F8D-V2.0` native `PciBus` ReBAR (bound to `Above 4G` offset `0x48`), effective right after clearing CMOS with **no need to run `ReBarState.exe`**
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MR9DPZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `F34255595905D7967465341935DDDC5E` | `D1630A4B13F6578980B69CC0D563D28A401881E5F085F9C1BBA41F03CAF289C9` |
| `MR9DPZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `521617D3BC9A6040D57854EC4A52A0D0` | `F88A686B27D85DBC20D7FB4071946E74CA49ECD439710ACB6EFD2E1CAD0B8DFE` |
| `MR9DPZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `E13FB1BCE2604A484A8349A348A1FA85` | `036009D5A4995EF9899BCED446A801BCCA61278304E3E1FD72C1A955506AD134` |
| `MR9DPZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `5B9217650388115161D5F3BEB973526F` | `0729370583F2BCCCEF0101C4AB01556F57BD2F6FC2EB21721087A9834D93C276` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
