# KOENAO ZX-D3M V1.2 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-D3M12-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D3M12ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `D3M12ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> **Verification Status**: ✅ Community-tested (2026-12-30, verified on real hardware by Bilibili user **风挽寄遥舟**)
>
> [!TIP]
> **Community Cross-Flash Notes (2026-12-30 · Bilibili user 风挽寄遥舟)**
> 1. **8 MB Cross-Flash with `V1.21`**: Confirmed on real hardware that this board (`ZX-D3M V1.2 / 99D3M005`) and [KOENAO ZX-X99D3M V1.21](../Koenao-ZX-X99D3M-V1.21/README_EN.md) (`99D3M006`, newer `2024-03-05` base) are 8 MB BIOS-region cross-flashable with all functions working normally.
> 2. **Fix for `SYSFAN` Speed Control & Missing `EFI Shell`**: If `SYSFAN` cannot adjust fan speed or `EFI Shell` is missing, cross-flashing [KINGBOX X99Ultra-D3](../Kingbox-X99-Ultra-D3/README_EN.md) (`$FID = X9UD3001`, **8 MB `-bios` region only**) resolved both issues.
> 3. **Safety Caveat**: Prefer matching your board's native `$FID` first. Cross-flashing is community-tested on specific batches and hardware revisions may vary — always back up your stock BIOS first, flash only the 8 MB BIOS region (`-bios`), keep an SPI programmer handy, and clear CMOS afterward.
>
> [!WARNING]
> **Hardware Scope Red Line**: 请确认主板为科脑 ZX-D3M V1.2（DDR3，$FID=99D3M005，2023-10-25，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与英捷 ZX-X99D3M V2.1 (9D3MR202) 或科脑其它 ZX-X99D3 型号混刷！

## Stock Baseline
- **Model**: KOENAO ZX-D3M V1.2
- **Memory Type**: `DDR3`
- **`$FID` / BIOS Date**: `99D3M005` / `2023-10-25`
- **PCH / `PCHSTRP0`**: 8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**: `原厂默认`
- **`IntelSetup` / `Setup`**: `0x17CA` / `0x56`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **S3 Sleep**: Not exposed in stock IFR; `ACPI Sleep State` kept at `Disabled (0)`
- **Archived Stock**: `原厂底包/99D3M005.bin` (16 MB)

## Key Features
- Precisely removes `0x306F2:0x43` microcode and keeps `0x406F0:0x14`, `0x406F1:0xB000036`, `0x306F0:0xFFFF0017`, `0x306F1:0x14`; injects `A134C001` v5.6 fully dynamic all-core turbo + three-way negative voltage offsets (sweet-spot defaults `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`) + 3-site `PpmInitialize` anti-override patch
- Unlocks hidden `Platform` menus (`OverClocking Feature` / `Memory Timings`, etc.)
- Sweetspot 4-store default sync (`Above 4G` / `ReBAR` enabled, `CSM` disabled, S3 kept `Disabled (0)`, C0/C1 package limit, MemTest disabled, `Core/CLR/SA Offset Prefix = [-]`); stock-defaults `*_DEF` companion provided (legacy non-GOP GPU compatible)
- Bilingual Chinese localization with `SimSun 16px` bitmap font (`0` missing glyphs) + `SnowModBrandDxe` branding + `微码开关工具.bat` microcode bypass script

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D3M12ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `BCE8C76BB6F689BB4700F3213BAFE7B4` | `0AF28EE9E983FD0E57F4D7D6329A472680C41AF191392C883AABCFA4190435F0` |
| `D3M12ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `7252FFEFFB84CFBDD99CB1F6532840BA` | `010ABB29C7B5C0C99BF5FA8ACA0F66BEAB70496DCF7161C86440F2EFFC04DD1A` |
| `D3M12ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `A88410226C29BE0FAA9BF72922C62806` | `CE2BED12413D6B50CB2550F3C94FD49E31DC36732CF107569D427CA4E4938134` |
| `D3M12ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `4BA801F373C78EF0765BD9422F9D716F` | `B4E46340655F406920D323E77DCD87B06D0517A80F1E68F94050A665454AF34C` |

> **Garbled-text warning**: When using `*_DEF` or booting with `CSM` enabled, before enabling `Above 4G Decoding` you must first set `Video OpROM` to `UEFI`, reboot, and disable `CSM Support`; otherwise the Chinese BIOS UI will show garbled characters.
