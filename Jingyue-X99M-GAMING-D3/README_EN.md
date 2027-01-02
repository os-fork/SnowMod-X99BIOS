# JGINYUE X99M GAMING D3 V1.0 (`X9MPS004`, Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MGD304ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MGD304ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Target Board**: JGINYUE X99M GAMING D3 V1.0 (Single-socket LGA2011-3 DDR3, genuine C612 / `SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`, `NCT5532D`, `$FID = X9MPS004`, `2024-10-09`, 16 MB SPI Flash) ｜ **Status**: ⚠️ Untested on physical hardware
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-GAMING-D3/Jingyue-X99M-GAMING-D3-flash-kit.zip) · [📄 Stock Backup](原厂底包/X9MPS004.bin) ｜ [中文说明](README.md)

Built from the clean factory **`X9MPS004`** base [`原厂底包/X9MPS004.bin`](原厂底包/X9MPS004.bin) (`$FID = X9MPS004`, SMBIOS `JGINYUE / X99M GAMING D3 / V1.0 / MB-202410092024`, `2024-10-09`), preserving the first 8 MB IFD/SPS byte-for-byte, static DMI, and native ReBAR `PciBus`, upgraded to **`SnowMod v5.6`**.

> [!CAUTION]
> 1. **NEVER cross-flash with `ARGB V3.1` (`X9MPS007`)**: Strictly for `X99M GAMING D3 V1.0` (`$FID = X9MPS004`, `2024-10-09`). Do NOT flash onto [`Jingyue-X99M-GAMING-D3-ARGB`](../Jingyue-X99M-GAMING-D3-ARGB/) (`X9MPS007`, `2026-03-18`) or `GAMING D4`.
> 2. **Pick `_DEF` for MBR OS drives or non-GOP GPUs**.
> 3. **Prefer 8 MB BIOS-region flashing** via `一键刷写BIOS.bat` from a short ASCII-only path.
> 4. **Avoid garbled Chinese BIOS UI**: Never enable `Above 4G Decoding` while `Video OpROM = Legacy`. Clear CMOS if it occurs.

## Technical Summary

- **Stock Base**: `原厂底包/X9MPS004.bin` (`16,777,216 B`, `$FID = X9MPS004`, `2024-10-09`, genuine C612 `SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`, `NCT5532D`, `Setup = 0x7E`, `IntelSetup = 0x17EC`, 3 top-level FVs, native `800×600` Mode 0).
- **Microcode / FIT / MPDT**: Removed only `0x000306F2 (rev 0x3D)`; retained `0x0306F1`, `0x0406F0`, and Broadwell-EP `0x0406F1 (0x0B000038)`; `MPDT` pinned at `ffs_end - 0x10`; `FIT[1..3]` updated and `FIT[4]` cleared.
- **Drivers & ReBAR**: `A134C001 v5.6` (`Mgd304A134D`, `SmPerfSnap`), 3-site `PpmInitialize` patch (`7 B`), `A134S3Pei v5.6` (stock `ACPI Sleep State` limited to `Suspend Disabled`), stock native ReBAR `PciBus` (`69,376 B`) untouched.
- **Menu Unlock, Localization & Branding**: Unlocked `0x03F0`, `0x007D`/`0x007E`, `0x0381`, `0x03A3` (`Form 0x0081` already open; `$SPF` unshifted); `SimSun 16px` **`916` glyphs** (0 missing, 0 blacklist hits, Above 4G anti-garbled warning included); `AMITSE` banners, `SnowModBrandDxe` (`SnowMod-MGD304-v5.6`), `SnowModGopLogoDxe` (`5A90D302`).

## Checksums

| File | Size (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| **`MGD304ZH.ROM`** | `16,777,216` | `bcdad65c493b73c8c47861f199c41020` | `66c2218741b03b05f52e659ecb09976f4624ce239244123687f002ab4b879812` |
| **`MGD304ZH_8M.bin`** | `8,388,608` | `7a7b58f465430a8409421aa3a7a5757d` | `b256bec0fd474dedbaf5be2ef9d509b37c7c315127c3ffb18f7c431a3de3515e` |
| **`MGD304ZH_DEF.ROM`** | `16,777,216` | `1979469f51277b9b4f07866d12399c9d` | `8b2fa58321e419c05a66a02f47163124a6d7c09a5064177ac5a9bdfdf3072f51` |
| **`MGD304ZH_DEF_8M.bin`** | `8,388,608` | `a095296b33635933d523333a4a5c793b` | `34884f1cd126cd5ba13e1a386551a4e664aed092a40cf5d69104bc1aac071a99` |
| [`原厂底包/X9MPS004.bin`](原厂底包/X9MPS004.bin) | `16,777,216` | `f7ff8f5b393460c50931c1202a40b831` | `d14d655761d0b968c1a1d4233f8f3ccb9f8c31dff7e5dbec641346f23239c153` |
