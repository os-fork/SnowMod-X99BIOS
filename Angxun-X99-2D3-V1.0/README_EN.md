# ANGXUN X99-2D3 V1.0 (Dual-Socket · Early Revision) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-2D3V10-v5.4`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `2D3V10ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `2D3V10ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static & dual-socket audits (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs 425CA10D/5A90D301/5A90D302`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.
>
> **Relation to `Angxun-X99-2D3` (V1.02)**: Earlier revision (`$FID=X92D3002`, `2025-05-06`) of the same dual-socket X99-2D3 motherboard as [`Angxun-X99-2D3`](../Angxun-X99-2D3/README_EN.md) (V1.02, `$FID=X92D3006`, `2026-07-08` clean factory release). Both share an identical 8 MB IFD/ME region, but please still match your PCB silkscreen / stock `$FID` before flashing.

## Stock Baseline
- **Model**: X99-2D3 V1.0 (Dual-Socket)
- **`$FID` / BIOS Date**: `X92D3002` / `2025-05-06`
- **PCH / ME**: C612 (`SPS 3.1.3.72`, `PCHSTRP0=0x41209783`)
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E` (Dual NVRAM `FV[0]`/`FV[1]`)
- **Dual-Socket Companion**: `X99MpAll` v5.5 (`425CA10D`)
- **Archived Stock**: `bak/X92D3002.bin` (16 MB, `MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `11ECE0EDB9CA6F74B96E822698AEF321` | `F618B3BC260123CBEA9F37253139DA30C0A10BD6E7C7BCB5A7B3FCC1995B777A` |
| `2D3V10ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `854710944E13C6671F7AEE2622D90D5C` | `90C2749B9F0AE37A92258F339D45AEC04B04C6C024E7B4BB93BD07CD88FBF2FF` |
| `2D3V10ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `21B33EFA75F2D6D643D4D01384CC328C` | `31ED2CD03F4B86F83379A8F131C36BB09016C1820022DF8825C4AF74CB80F993` |
| `2D3V10ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `1CCBD282279705E8A6A51D2F486F041E` | `A6959A8050E941C47B0D05D7E9C4D623AC2E6CF3BF9EEB95338794BB52B95D9E` |
