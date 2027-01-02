# JUXIESHI MACHINIST X99-V9S (MV872000 Revision, Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `V9SMVZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs, mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `V9SMVZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: JUXIESHI MACHINIST X99-V9S (newer revision, Single-Socket LGA2011-3 DDR4, non-C612 8-series chipset / `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`, **`NCT6796D`**, `$FID = MV872000`, `2026-07-08`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-V9S-MV872000/Juxieshi-X99-V9S-MV872000-flash-kit.zip) ｜ [中文说明](README.md)

Customized from [`原厂底包/X99V9S.bin`](原厂底包/X99V9S.bin) (`$FID = MV872000`, `2026-07-08`, `NCT6796D_SMF`). **Do NOT cross-flash with the older `G796K010` revision ([`Juxieshi-X99-V9S`](../Juxieshi-X99-V9S/)), `X99-K9`, or `X99-K9-D3`.**

- **Driver Stack**: Compiled from current `common/src` (`SnowMod v5.6`; default Mode 0 is identical to full dynamic turbo; `A134C001` `V9sMvA134Dig` + 3-site `PpmInitialize` `sigB` + `A134S3Pei`).
- **Stock Native ReBAR**: Untouched stock `PciBus` (`69,216 B`) with dual switches `Above 4G @ Setup[0x36]` and `Re-Size BAR @ Setup[0x37]`.
- **Localization & Font**: `910` `SimSun 16px` glyphs (`103` narrow + `807` wide), `0` missing glyphs, `0` blacklist hits.

## File & Hash Manifest

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99V9S.bin` | `16,777,216` B | `95a00ea71e02ad12892b7385f7998015` | `8d59be9f4d38a2ec605901d48b0e26df67cb49fed0adbdea65a84cb8cd13d3bb` |
| `V9SMVZH.ROM` | `16,777,216` B | `44836799659c9c17212794ce144e3bf4` | `dc4800f3e211381612cfcff57641bffeb40fb4761fc97576eb16a89a1e7fd261` |
| `V9SMVZH_8M.bin` | `8,388,608` B | `0f5061caf433893ed1a279934ef262fa` | `39ed09c122f35b564627e42033ffb85af2549282d65a4b57f42b11e04ddda6f7` |
| `V9SMVZH_DEF.ROM` | `16,777,216` B | `272f0ab4cbafd1d2b1c415bad49e147e` | `6291434350c66e1aee1e54b9c053171cc03bcb64269e4df38732b6e348706a35` |
| `V9SMVZH_DEF_8M.bin` | `8,388,608` B | `70116add4076fd7cd21dbb9513c00c9d` | `9c1d0895b053247d67713e872ac1de74f7c39c54812bd8aae8dfeb4ecf45ba0b` |
