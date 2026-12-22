# HSGM X99-PF4 — SnowMod-X99BIOS v5.4

> ⚠️ **Not yet hardware-tested** | Addresses [Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68). Please report ECC, command timing, and ReBAR test results.

## 1. Board & Stock Image Info

| Item | Value |
| :--- | :--- |
| Brand / Model | HSGM X99-PF4 (DDR4, single-socket) |
| `$FID` | `G3X99911` (**shared FID group** with `HSGM-X99-PF7` and `HSGM-X99-YF3`) |
| Stock BIOS Date | `06/28/2021` |
| Stock Image | `bak/HSGM_PF4.rom` (16 MB, `MD5=83718488426e0e1669e29e1056406b37`) |
| Lower 8 MB (`IFD+ME`) | Preserved byte-for-byte from stock |

## 2. Fixes & Highlights (SnowMod-X99BIOS v5.4)

- **CR 3T / Memory Timing Menu Restored + `UncoreInitPeim` 3N Lock Fix (2026-12-22, Plan B)**: In addition to restoring the missing `Form 0x0004 → Form 0x0081` entry and syncing `$SPF` (2,112 shifted pointers + `CONTROL_INFO` + `PageParentID`), disassembly confirmed that **stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`**, forcing `3N` regardless of menu selection. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N`, while manual `1N / 2N / 3N` genuinely takes effect**.
- **ECC Support**: `ECC Support` (`VarOffset: 0x11FF`, stock default `2=Auto`), `IIO IRP0/IRP1` ECC error reporting, and `CECC WA Control` are already exposed in `Platform` IFR without `SuppressIf` locks. Switch `ECC Support` to `Enable` if both CPU and DIMMs support ECC.
- **Transplanted Native Resizable BAR**: Stock `Setup` (`0x53`), `Platform` (`637,600 B`), and `PciBus` (`68,800 B`) are byte-identical to `HSGM-X99-YF3`. Transplanted verified native ReBAR `PciBus` (`69,440 B`, buffer `0x53`, `Above 4G`/ReBAR bound to `0x1E`) and enabled by default in the sweetspot build.
- **Turbo/UV, Branding & Localization**: Removed `0x000306F2` (kept `0x306F1`/`0x406F0`/`0x406F1`, `MPDT`, `FIT`); injected `A134C001` v5.4 + 3-site `PpmInitialize` + `A134S3Pei` (S3 enabled on sweetspot); 4-way default sync (both `FV0`/`FV1`) + `_DEF` companion build; `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and SimSun 16px Chinese localization (900 glyphs, 0 missing).

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `PF4ZH.ROM` | 16,777,216 B | `314a63c8dd46246ff771a8271a8513df` | `d867183014ad4630a38ac278c67a8be502bd64c93febf695dc4d5508bb24e04a` |
| `PF4ZH_8M.bin` | 8,388,608 B | `00be6c7b4092c0aee64b8ebb84caa47e` | `90ca0601fc53618270ba210c9ab7bcdc85530960100e0ad76b7284cd8d8bbd7b` |
| `PF4ZH_DEF.ROM` | 16,777,216 B | `56b9236aec8d606264b5a13f5ab78d4e` | `6ccf3337a85072dd9009f941abef912acd51d3a88fc95e6532af7153414130ae` |
| `PF4ZH_DEF_8M.bin` | 8,388,608 B | `27cb0b455691639e94e986633c22dd1b` | `8e14aa0005aa30a84a3c8129f26e68bab38a98edc1363cfc17008c4664d47807` |

## 4. Flashing Notes

- Verify your board is **HSGM X99-PF4** (DDR4, `$FID=G3X99911`). Do **not** cross-flash with `X99-S680` (`FLX99011`) or other brands.
- Run `FLASH_WINDOWS_PF4_BIOS_ONLY.bat` (recommended) or `FLASH_WINDOWS_PF4_FULL.bat` as Administrator. Legacy non-GOP GPUs should use `_DEF`.
- For hardware programmers, write the full 16 MB `.ROM` image and clear CMOS after flashing.
