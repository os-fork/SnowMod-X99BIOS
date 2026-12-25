# ANGXUN X99-XD4 V2.12 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-XD4V212-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
- **Archived Stock**: `bak/X9XD4006.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x3D` microcode and keeps `0x306F1:0x80000013`, `0x406F0:0x14`, `0x406F1:0xB000038`; injects `A134C001` v5.5 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `XD4V2ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `D35F7D4C3789378593BA337FB491DBA6` | `466D29AC67F59E9664F56C28CDEC1C18F9D31EE6D864F1782B53F18789A7C6D9` |
| `XD4V2ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `3387B7011F8CE8C946A171E5ACE575EC` | `F025411C9D36672B19FE54627B6CD64D0D9849EE8EA38E6DB0FB01C6343EB0BA` |
| `XD4V2ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `B8D13E9F1162EAE3AB9EF8F0039AA7D4` | `6FE3DB33ACCE4301ABAE50759FDAC380EF91097FF1C328ABC7729EE4E83AB60D` |
| `XD4V2ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `2FCC07AF44D24ABF3523350F488BDB9E` | `99730CCE33E636F208821B945685490BCCFC2CC01F087CD833F60952ADEBCCC8` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
