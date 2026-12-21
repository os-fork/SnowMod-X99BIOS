# JGINYUE X99M-G D4/ARGB V2.3 — SnowMod-X99BIOS v5.4

> ✅ **Community-tested** | Bilibili user [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) reported success on 12-21 20:03 (only low power readings); corrected the board to JGINYUE X99M-G D4/ARGB at 22:38 (official id/302). Please report stability, sensor, and ReBAR results in [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions).

## 1. Board & Stock Image Info

| Item | Value |
| :--- | :--- |
| Brand / Model | JGINYUE X99M-G D4/ARGB V2.3 (DDR4, single-socket) |
| `$FID` | `X99MG007` (unique FID) |
| Stock BIOS Date | `10/31/2025` (official stock BIOS variant) |
| Super I/O | `NCT5532D` (with `NCT5532D_SMF`) |
| Stock Image | `bak/X99MG007.bin` (16 MB, `MD5=2d41e98a4fb20a5222c47e644456509a`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Highlights (SnowMod-X99BIOS v5.4)

- **Microcode & Dynamic Turbo/UV**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, and `FIT`); injected `A134C001` v5.4 dynamic all-core turbo & IA/CLR/SA undervolt driver + 3-site `PpmInitialize` patch + `A134S3Pei`.
- **Native Resizable BAR**: Keeps stock native ReBAR `PciBus` (`Above 4G` at `0x47`, `Re-Size BAR` at `0x48`), enabled by default in the sweetspot build.
- **Four-Way Defaults & Branding**: Unlocked hidden menus, sweetspot defaults (`Above 4G`/`Re-Size BAR`/`OC Feature` enabled, `CSM` disabled, `UEFI` OpROM, `[-]` offset prefix at `0 mV`), plus stock-default `_DEF` build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (916 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MGV23ZH.ROM` | 16,777,216 B | `cf1d467dbf940ede40a93a09618efd94` | `f5e52ed6a4f2ede5e64dc80d7a30602d611418c149c5f206cb8e6b77f442e77f` |
| `MGV23ZH_8M.bin` | 8,388,608 B | `d9cd447a68877ad8ad1b4251e0bf38c6` | `88b9b40246fcce173391e5e055cb4af25611537f952189ba43c7f485ff4021ee` |
| `MGV23ZH_DEF.ROM` | 16,777,216 B | `d7c08482039c3501b18e0f6b5e85809d` | `820b5006cafb074e216329af293b1d6865e9dcabf450a5cd6c18602fbfaab345` |
| `MGV23ZH_DEF_8M.bin` | 8,388,608 B | `fb8ed85c1710e2c2611a4b2654899c3c` | `a10e5017f55865239b8ed0aabbd31f1f29b0c24a304ffc9d57dbdb8138549217` |

## 4. Flashing Notes

- Verify PCB silk-screen is **JGINYUE X99M-G D4/ARGB V2.3** (`$FID=X99MG007`). Do **not** cross-flash with `X99M GAMING D4/ARGB` (`X9MPA005`) or other revisions.
- Run `FLASH_WINDOWS_MGV23_BIOS_ONLY.bat` (recommended) or `FLASH_WINDOWS_MGV23_FULL.bat` as Administrator. Legacy non-GOP GPUs should use `_DEF`.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
