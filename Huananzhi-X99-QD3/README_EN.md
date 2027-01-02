# HUANANZHI X99-QD3 V1.0 (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `QD3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs, mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `QD3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-QD3 V1.0 (Single-Socket LGA2011-3 **DDR3**, non-C612 8-series chipset / `ME 9.1.30.1008`, `PCHSTRP0=0x0020D7A2`, `$FID = H81X9903`, `2023-06-16`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD3/X99-QD3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the official HUANANZHI `X99-QD323-06-16.rar` image [`原厂底包/QD3V10.bin`](原厂底包/QD3V10.bin) (`$FID = H81X9903`, `2023-06-16`), keeping the stock first 8 MB IFD/ME, static SMBIOS/DMI (`DAF4BF89`), and stock `PpmInitialize`; includes Chinese–English menus, `A134C001` **v5.6** dynamic all-core turbo/undervolting, `A134S3Pei` S3 resume persistence, transplanted native `PciBus` Resizable BAR, and unlocked hidden menus.

## Key Details & Safety Warnings

- **Shared `$FID` Warning**: `Huananzhi-X99-QD4-V1.0` / `V3.0` (DDR4) share `$FID = H81X9903`. **NEVER cross-flash DDR3 QD3 firmware onto DDR4 QD4 boards or vice versa.**
- **Stock `PpmInitialize` Retained**: Byte-for-byte stock `PpmInitialize` (`15,040 B`) is kept to match the community-tested `QD4-V1.0` baseline and avoid the `12x` ratio lock.
- **Transplanted Native ReBAR `PciBus`**: Verified dual policy read at `Setup[0x1E]` (`Above 4G Decoding`) — no `ReBarState.exe` required.
- **Localization & Font**: `908` `SimSun 16px` glyphs (`103` narrow + `805` wide), `0` missing glyphs, `0` blacklist hits.
- **Driver Stack**: Compiled from current `common/src` (`SnowMod v5.6`; default Mode 0 is identical to full dynamic turbo; untested on real hardware).

## File & Hash Manifest

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/QD3V10.bin` | `16,777,216` B | `38962b73081be4abe22bd7d3601abc1e` | `4f288b5d79b101c055c6dc0315d88c0906784a16349798f5053f830ffbed7219` |
| `QD3ZH.ROM` | `16,777,216` B | `63666d742a7d643c062378b35c929f06` | `b0c60de77d576e3861ffb9113d2914347cfe15e22ffebe5bf921a88767b4adb3` |
| `QD3ZH_8M.bin` | `8,388,608` B | `a83e9634479435631277b36fb69cd69b` | `141e81235ccefff787f29171f1246c3effc32c16c78fa423153a596ffd3bbfd6` |
| `QD3ZH_DEF.ROM` | `16,777,216` B | `9940cca5e68604187a19a8419bc78bde` | `7ced1c83bfe93c9aa75f201ca4e3e86a25b098d2dbf5754e6664f7fb77743dcb` |
| `QD3ZH_DEF_8M.bin` | `8,388,608` B | `a6a80607746759904783ddc7e15c7b3e` | `32966514acdfa752ea5dc2cfe3f8b1ea6765aec6975e77d0342fe2e8cda42d57` |
