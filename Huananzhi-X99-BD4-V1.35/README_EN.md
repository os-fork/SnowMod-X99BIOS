# HUANANZHI X99-BD4 V1.35 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-X99BD4-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `BD4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `BD4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD4-V1.35/Huananzhi-X99-BD4-V1.35-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: HUANANZHI X99-BD4 V1.35
- **`$FID` / BIOS Date**: `X9BD4006` / `2023-11-18`
- **PCH / ME**: 8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Native stock `PciBus` Resizable BAR
- **Archived Stock**: `原厂底包/X9BD4006.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `BD4ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `CF9039377B4D9A05BD4B1056119580C4` | `CE68F28D3A464E325BAE390D1728DA0DCAFDB5A7A32A8B3CC5D777B573AD8321` |
| `BD4ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `04FF2EB38ED54082855CA61D9C41ADE8` | `35A5786993EF3EF2C36B98C1D328161CCC884D7C397D4D3B2EDA400AFDB7711D` |
| `BD4ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `58091D7881B8B6257631A4096127E200` | `5416884E4EFF2ECF672733F7387A9DAD76A3AA09418FE29E228A24FBF815C9C7` |
| `BD4ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `B847F1B933EEDBD8D700F0A3CEE3B550` | `6469577A923C570089EE581CA3338A958A6759315D96757CBA35C26D7D94BC07` |
