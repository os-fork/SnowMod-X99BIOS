# MACHINIST X99-MR9D PLUS V2.1 (ALC897) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-MR9DP21-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `bak/X9D48002.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.5 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Transplanted `F8D-V2.0` native `PciBus` ReBAR (bound to `Above 4G` offset `0x48`), effective right after clearing CMOS with **no need to run `ReBarState.exe`**
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MR9DPZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `232929EBB046A032D79C3ED59776B1D5` | `81218E9D7FC68605098C1D5384CC98E6914EE625FAB1EDD84C402E468D1708C8` |
| `MR9DPZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `9B90E9424A5AC09E738D42FE39C1F47A` | `ABD5879945CA3CE443CD332DB79BEF03095F9926644C210A998C9E47FA1F0C00` |
| `MR9DPZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `913CAF74122104AC50A1687E2DDE0848` | `6DA0AEA6B01DB74709D3342B996331B0C6393C5B737D5045F02766678B9A31E6` |
| `MR9DPZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `A10392C3C090F3F6325BEE8125C240AE` | `5DAC6000035BE30971B37405C0173304384827769AB408F42A144730641BEC82` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
