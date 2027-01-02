# JGINYUE X99M-G D4/ARGB V2.3 — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MGV23ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MGV23ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ✅ **Community-tested** | Bilibili user [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) reported success on 12-21 20:03 (only low power readings); corrected the board to JGINYUE X99M-G D4/ARGB at 22:38 (official id/302). On 12-22 07:39, [你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952) reported "successfully booted after flashing yesterday" (previously reported not finding the overclock master switch); on 12-23 16:44, [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185) followed up: "All good now, power readings display normally". Please report stability, sensor, and ReBAR results in [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions).

## 1. Board & Stock Image Info

| Item | Value |
| :--- | :--- |
| Brand / Model | JGINYUE X99M-G D4/ARGB V2.3 (DDR4, single-socket) |
| `$FID` | `X99MG007` (unique FID) |
| Stock BIOS Date | `10/31/2025` (official stock BIOS variant) |
| Super I/O | `NCT5532D` (with `NCT5532D_SMF`) |
| Stock Image | `原厂底包/X99MG007.bin` (16 MB, `MD5=2d41e98a4fb20a5222c47e644456509a`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Highlights (SnowMod-X99BIOS v5.6)

- **Microcode & Dynamic Turbo/UV**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, and `FIT`); injected `A134C001` v5.6 dynamic all-core turbo & IA/CLR/SA undervolt driver + 3-site `PpmInitialize` patch + `A134S3Pei`.
- **Native Resizable BAR**: Keeps stock native ReBAR `PciBus` (`Above 4G` at `0x47`, `Re-Size BAR` at `0x48`), enabled by default in the sweetspot build.
- **Four-Way Defaults & Branding**: Unlocked hidden menus, sweetspot defaults (`Above 4G`/`Re-Size BAR`/`OC Feature` enabled, `CSM` disabled, `UEFI` OpROM, `[-]` offset prefix at `0 mV`), plus stock-default `_DEF` build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (916 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MGV23ZH.ROM` | 16,777,216 B | `0c3eda71f8c1400b688d8cd1ad26b547` | `aeac975fe2fcc98356b8615a7a852f520fe89f7e6931f30822b4ce14378a3be9` |
| `MGV23ZH_8M.bin` | 8,388,608 B | `de3b83a5a59a6c6c6edd4960321a3f07` | `ca2ea236fca7225aee8501c751091873a5309cd1836c036b8d184dfd4cfda3e6` |
| `MGV23ZH_DEF.ROM` | 16,777,216 B | `829ae936a08a597867eaec12053ea833` | `6c9fa9d844bba4f9b15341949d45c5ef46429eda44f75dd871b958b29b61f9ec` |
| `MGV23ZH_DEF_8M.bin` | 8,388,608 B | `7344d986fdedca247c717a383aba5a79` | `dc7247bc858cac7b26f871e0bcad5c77b746c21aa891fcb5e4c17f91dd1f7eb8` |

## 4. Flashing Notes

- Verify PCB silk-screen is **JGINYUE X99M-G D4/ARGB V2.3** (`$FID=X99MG007`). Do **not** cross-flash with `X99M GAMING D4/ARGB` (`X9MPA005`) or other revisions.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
