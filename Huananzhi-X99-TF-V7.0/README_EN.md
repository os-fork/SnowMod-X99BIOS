# HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TFV70-v5.4`)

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
| `TFV70ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `5AF378DC047F3302942D34278BB1B62E` | `5AD2B550882C7C2C84F3AC119D94ADC148534DD4CAAF4316538FF3A6324D422A` |
| `TFV70ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `C2CD9EC1E621069F689CC03EC3C92A2C` | `F9AA7FAC7537EB5A4E157F9C024E220CDBEB108167D550E0FEA70127CA7F4497` |
| `TFV70ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `ADD5B7108CB316F612BDEA05578A19AC` | `0ADF8A259E42FF8428F6EF45E503E3C7EF153B65829AAC4B88B8396082856E44` |
| `TFV70ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `AC6D99FC938A3A782C8392AA50166118` | `7B3CEFA43569F89B8E88FCC922383C9AB8AA0E9A68FD4D0B0007EBAC09CB52E6` |
