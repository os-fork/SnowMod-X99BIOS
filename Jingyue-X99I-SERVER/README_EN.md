# JGINYUE X99I-SERVER — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99IS-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99ISZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99ISZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ 未实机测试 / Not hardware-tested yet**: This firmware passed static build and checksum verification but has not been tested on real hardware. Back up your stock BIOS before flashing and keep an SPI programmer handy.
>
> **Hardware Scope Red Line**: 请确认主板为精粤 X99I-SERVER（单路，$FID=X990A006，2022-04-26，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与精粤 X99M/8D3/8D4/TITANIUM 系列混刷！

## Stock Baseline
- **Model**: JGINYUE X99I-SERVER
- **Memory Type**: `DDR3/DDR4`
- **`$FID` / BIOS Date**: `X990A006` / `2022-04-26`
- **PCH / `PCHSTRP0`**: 8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x87`
- **ReBAR**: Transplanted & relocated `F8D-V2.0` native `PciBus` ReBAR (`Setup=0x87`, `+7/+8`, bound to `Above 4G` offset `0x50`)
- **S3 Sleep**: Sweetspot defaults enable S3 (`ACPI Sleep State = S3`)
- **Archived Stock**: `bak/X990A006.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3C` microcode and keeps `0x406F1:0xB00002A`, `0x306F1:0x14`, `0x406F0:0x14`; injects `A134C001` v5.5 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 enabled, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Transplanted & relocated `F8D-V2.0` native `PciBus` ReBAR (`Setup=0x87`, `+7/+8`, bound to `Above 4G` offset `0x50`), effective right after clearing CMOS with **no need to run `ReBarState.exe`**
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99ISZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `055A2EA7A78202F63377B919CD0A5092` | `130B1C85523D220F52946B51C16F2B1A9636715538FA4EC5B46E20C7A07BCAB0` |
| `X99ISZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `D04EE992F7125C3EF62E44B8EC47B73E` | `A021D09C397E42136927C32B4ABF8C97B29D06073B55BB95636C8765861B361C` |
| `X99ISZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `B8536B5A61AEF04D6C32B3F2F3D569C0` | `F54E77C1B24A899C5B2F30258AA2257B3D57AB892C6C12B5574E9284BD216D53` |
| `X99ISZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `E0E2DE3457C372350E31497DC745381B` | `FB42F468F036EA63F5BE87DEBD156A9AA627908755B959DF7DBF9B7BC953BA89` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
