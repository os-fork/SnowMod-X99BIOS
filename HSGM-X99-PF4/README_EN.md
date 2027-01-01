# HSGM X99-PF4 — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `PF4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `PF4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ⚠️ **Not yet hardware-tested** | Addresses [Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68). Please report ECC, command timing, and ReBAR test results.

## 1. Board & Stock Image Info

| Item | Value |
| :--- | :--- |
| Brand / Model | HSGM X99-PF4 (DDR4, single-socket) |
| `$FID` | `G3X99911` (**shared FID group** with `HSGM-X99-PF7` and `HSGM-X99-YF3`) |
| Stock BIOS Date | `06/28/2021` |
| Stock Image | `bak/HSGM_PF4.rom` (16 MB, `MD5=83718488426e0e1669e29e1056406b37`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Fixes & Highlights (SnowMod-X99BIOS v5.5)

- **CR 3T / Memory Timing Menu Restored + `UncoreInitPeim` 3N Lock Fix (2026-12-22, Plan B)**: In addition to restoring the missing `Form 0x0004 → Form 0x0081` entry and syncing `$SPF` (2,112 shifted pointers + `CONTROL_INFO` + `PageParentID`), disassembly confirmed that **stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`**, forcing `3N` regardless of menu selection. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N`, while manual `1N / 2N / 3N` genuinely takes effect**.
- **ECC Support**: `ECC Support` (`VarOffset: 0x11FF`, stock default `2=Auto`), `IIO IRP0/IRP1` ECC error reporting, and `CECC WA Control` are already exposed in `Platform` IFR without `SuppressIf` locks. Switch `ECC Support` to `Enable` if both CPU and DIMMs support ECC.
- **Transplanted Native Resizable BAR**: Stock `Setup` (`0x53`), `Platform` (`637,600 B`), and `PciBus` (`68,800 B`) are byte-identical to `HSGM-X99-YF3`. Transplanted verified native ReBAR `PciBus` (`69,440 B`, buffer `0x53`, `Above 4G`/ReBAR bound to `0x1E`) and enabled by default in the sweetspot build.
- **Turbo/UV, Branding & Localization**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, `FIT`); injected `A134C001` v5.5 + 3-site `PpmInitialize` + `A134S3Pei` (S3 enabled on sweetspot); 4-way default sync (both `FV0`/`FV1`) + `_DEF` companion build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (900 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `PF4ZH.ROM` | 16,777,216 B | `178820fb8cc00a054b81c7b10bdb7952` | `641a17b84187d2c9ea4abc48873c229d0005100bd4d796cac2c6b620918ded09` |
| `PF4ZH_8M.bin` | 8,388,608 B | `2d0be6e46082ab09b7f35721d240038a` | `a23aea8b2ef18030cbaf189611c4387f46a0993994339fd91c5b1d71ee7cdd7e` |
| `PF4ZH_DEF.ROM` | 16,777,216 B | `f45ea1ea79068ec63fb581cc506d4e19` | `fc960c1c5ac833c77d208ad5243be7a4590fb22e53d998c676f64729d09843d1` |
| `PF4ZH_DEF_8M.bin` | 8,388,608 B | `76547025ffde0b3fd000d270b761d29d` | `b42381b4ed4f4f4288423dab96018bfa1a05c707fcc40919778b49affbc04cea` |

## 4. Flashing Notes

- Verify your board is **HSGM X99-PF4** (DDR4, `$FID=G3X99911`). Do **not** cross-flash with `X99-S680` (`FLX99011`) or other brands.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
