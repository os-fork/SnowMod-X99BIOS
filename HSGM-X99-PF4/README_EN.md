# HSGM X99-PF4 — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
| Stock Image | `原厂底包/HSGM_PF4.rom` (16 MB, `MD5=83718488426e0e1669e29e1056406b37`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Fixes & Highlights (SnowMod-X99BIOS v5.6)

- **CR 3T / Memory Timing Menu Restored + `UncoreInitPeim` 3N Lock Fix (2026-12-22, Plan B)**: In addition to restoring the missing `Form 0x0004 → Form 0x0081` entry and syncing `$SPF` (2,112 shifted pointers + `CONTROL_INFO` + `PageParentID`), disassembly confirmed that **stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`**, forcing `3N` regardless of menu selection. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N`, while manual `1N / 2N / 3N` genuinely takes effect**.
- **ECC Support**: `ECC Support` (`VarOffset: 0x11FF`, stock default `2=Auto`), `IIO IRP0/IRP1` ECC error reporting, and `CECC WA Control` are already exposed in `Platform` IFR without `SuppressIf` locks. Switch `ECC Support` to `Enable` if both CPU and DIMMs support ECC.
- **Transplanted Native Resizable BAR**: Stock `Setup` (`0x53`), `Platform` (`637,600 B`), and `PciBus` (`68,800 B`) are byte-identical to `HSGM-X99-YF3`. Transplanted verified native ReBAR `PciBus` (`69,440 B`, buffer `0x53`, `Above 4G`/ReBAR bound to `0x1E`) and enabled by default in the sweetspot build.
- **Turbo/UV, Branding & Localization**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, `FIT`); injected `A134C001` v5.6 + 3-site `PpmInitialize` + `A134S3Pei` (S3 enabled on sweetspot); 4-way default sync (both `FV0`/`FV1`) + `_DEF` companion build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (900 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `PF4ZH.ROM` | 16,777,216 B | `7258616a046ea2ee82f49cb7cc8f8c93` | `aa107f96741c4831ab32a86d67793065e79b32c13bbf09143ed3f65ad1ebc87d` |
| `PF4ZH_8M.bin` | 8,388,608 B | `cfaeb315b0216528be3b7c9d737b5d99` | `bd3788361c4c5ad2fc253eccb0792e45d68d9dc30d17054458814d8fdc7cdc71` |
| `PF4ZH_DEF.ROM` | 16,777,216 B | `58dd21f6f12b1b45e0985408c38866dd` | `5bdeb4c4ca3dd67f856a90db7acd89cac0727195cff9bd0fed37b052ccee79d3` |
| `PF4ZH_DEF_8M.bin` | 8,388,608 B | `b3c3c70166bb80ff197f27b8e275cc34` | `88d0c1608c2aaa5726d0320fd9b1ad08c8249a27e5fd522f41d1b4bc4e9657bd` |

## 4. Flashing Notes

- Verify your board is **HSGM X99-PF4** (DDR4, `$FID=G3X99911`). Do **not** cross-flash with `X99-S680` (`FLX99011`) or other brands.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
