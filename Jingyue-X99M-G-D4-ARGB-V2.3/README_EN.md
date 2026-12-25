# JGINYUE X99M-G D4/ARGB V2.3 — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
| Stock Image | `bak/X99MG007.bin` (16 MB, `MD5=2d41e98a4fb20a5222c47e644456509a`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Highlights (SnowMod-X99BIOS v5.5)

- **Microcode & Dynamic Turbo/UV**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, and `FIT`); injected `A134C001` v5.5 dynamic all-core turbo & IA/CLR/SA undervolt driver + 3-site `PpmInitialize` patch + `A134S3Pei`.
- **Native Resizable BAR**: Keeps stock native ReBAR `PciBus` (`Above 4G` at `0x47`, `Re-Size BAR` at `0x48`), enabled by default in the sweetspot build.
- **Four-Way Defaults & Branding**: Unlocked hidden menus, sweetspot defaults (`Above 4G`/`Re-Size BAR`/`OC Feature` enabled, `CSM` disabled, `UEFI` OpROM, `[-]` offset prefix at `0 mV`), plus stock-default `_DEF` build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (916 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MGV23ZH.ROM` | 16,777,216 B | `7ed86f3e08969bdb1c7ba0312e19fd19` | `0e8f40c34c9ee14ad9224f09d5abf28aa52de307c4a4c09af5f10ecae3976b76` |
| `MGV23ZH_8M.bin` | 8,388,608 B | `082a6b301158f7b49d0fa5d66126daad` | `3fcb3db69d4d03454c3b75ea53310854cc580c8e66471e59943a0c29a533ea29` |
| `MGV23ZH_DEF.ROM` | 16,777,216 B | `06850f3a296c463260e05894e8523f54` | `c4468604435dabb59a20ab6d26860c65e72a5596d862671afc093f4a5897a4ac` |
| `MGV23ZH_DEF_8M.bin` | 8,388,608 B | `dbf25f4085c510375f7d2632d6ad004e` | `8df84729b070c41dc29156ea4d3df2af2dbcd1475971dffe7c20534ed8aafab3` |

## 4. Flashing Notes

- Verify PCB silk-screen is **JGINYUE X99M-G D4/ARGB V2.3** (`$FID=X99MG007`). Do **not** cross-flash with `X99M GAMING D4/ARGB` (`X9MPA005`) or other revisions.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
