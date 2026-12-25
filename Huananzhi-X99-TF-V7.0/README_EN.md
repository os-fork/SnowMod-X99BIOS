# HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TFV70-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TFV70ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `TFV70ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!NOTE]
> **✅ Community-tested**: Verified on real hardware by lcz.me user [Pitt](https://lcz.me/topic/3799/16), who also assisted in testing and verifying the boot logo fix (all static checks passed with 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-TF V7.0
- **`$FID` / BIOS Date**: `HN368206` / `2026-09-11`
- **PCH / ME**: 8系拆机桥 (ME 9.1.40.1000, PCHSTRP0=0x20D483)
- **Super-I/O**: `NCT6796D`
- **`IntelSetup` / `Setup`**: `0x17A4` / `0x70`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `bak/99tfv70.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TFV70ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `E49AA2E507FFE73E3B12F706D0327006` | `65262DFAA01EF163C6CCA6692B76FEC6A8EE4E3B959C02E7EB8056C5B3444477` |
| `TFV70ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `AFDFB1B8872DFA60012EDCE66D6CE926` | `78D70B93C19C90DB3C640A7D04E6B43E7F8B3943612DA801D0B469AE2BE599A5` |
| `TFV70ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `4C6A5176042F4DD975212A241E41E668` | `2EE223B2FA3B647C513F1EA70D9CAB29B301FFD51B1D3CDC3061780BB7A693B6` |
| `TFV70ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `E5CC375FE2B6816C433B54DBD25320F2` | `EA23FCD31821F8C5C4CBA39FEC0293330944938D3AFBC9364E83A933AC6851B6` |
