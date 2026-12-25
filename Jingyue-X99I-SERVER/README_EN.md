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
| `X99ISZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `294DD01A018F355E67A25829C80B10FB` | `DEAE2EA6AF3ABF20C92737A02667E997D3BE5CA38E3F505DA254ECD45566BE08` |
| `X99ISZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `5F9AD18F79761499A4177A650AFCF959` | `8F630E860ED5E7702BBACA88DA6B760A2C3431BED8B23FC16109CA150A6C623E` |
| `X99ISZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5F7595D20B532B84C2B292FC9B22E2D4` | `EA70CBEC83CD1D8DA574D0B7C2E99AE7E9882AD1EF6F563C073665E9B6F29B44` |
| `X99ISZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `1377C55F67F6F7A85FD3BA5570F7F9B9` | `F74539238D0794E416E89D089B0165BC7630566AE7A0567AD7466892392E0013` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
