# JGINYUE X99 TITANIUM D3 V1.21 — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-TID3-v5.5`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TID3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `TID3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static verification checks (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.

## Stock Baseline
- **Model**: JGINYUE X99 TITANIUM D3 V1.21
- **`$FID` / BIOS Date**: `X99H8816` / `2023-10-16`
- **PCH / ME**: 8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**: `未知/原厂默认`
- **`IntelSetup` / `Setup`**: `0x17A4` / `0x6C`
- **ReBAR**: Transplanted native `PciBus` Resizable BAR (old module replaced with `PAD`, new module appended in `FV[2]`)
- **Archived Stock**: `bak/JGINYUE_X99TD3.bin` (16 MB)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TID3ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `699346C0168267F57D6E29FC9C265F25` | `DB2EBD24D4FA554A88BA045FBC15EB801041B0C1BBCEC3600DE2691EF7A9E7AB` |
| `TID3ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `DFC65D1CD40698C7579E0604C96B41A2` | `7538C5EF4B4B267687E8BA6184DBD74ADA62A3784D866C7AD9928AA8B72B48CF` |
| `TID3ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `5449E211DC4FB9C8455D74739AC64564` | `2A9B05486EF374BC5E3DA94C3E991806512F291D806EF22BA43DA4FAA6E93E77` |
| `TID3ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `B7023F251F73BBE80EB221E878F97432` | `04E6A6778C9503F5BE5C0A61CF54CEBA1EE54F39880273324FD9E1391C16C832` |
