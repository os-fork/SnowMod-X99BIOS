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
| `TFV70ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `81A6BD3BABBF3244BDE1BBD3240B5626` | `2FCDE27CD3963C3530650D6947AEF893391462CF5203C84C68BB1A3D5AEEF5B0` |
| `TFV70ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `724C609F0B4D3B628EC47A36824CA99D` | `E60A59D2F720D3AE43127DA8994E90D4D8D91BA86781D5554A3FF70265346B7A` |
| `TFV70ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `C378A4F4BC4A0927BE6C08CE376B097B` | `17AF60F522038D93ED829CF1DF1BDD19475D375E2F4B416C3CFFCD1C43084F86` |
| `TFV70ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `2211C3E33A97FE070B8B9117F521A8A4` | `7C60C85045E435173444063C39189CD13F8F37C3E6430A2FBF357D57EF8CF784` |
