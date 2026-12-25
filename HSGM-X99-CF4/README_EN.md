# HSGM X99-CF4 — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `CF4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `CF4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ⚠️ **Not yet hardware-tested** | Adapted from user-supplied 16 MB backup `火神革命CF4备份.rom` (`$FID = G3X99907`, `10/12/2020`). **All 273+195 dirty runtime NVAR entries from the player backup were completely wiped** and rebuilt from clean factory `9221315B` `StdDefaults` (`FV[1]` erased to `0xFF`).

## 1. Board & Stock Base Info

| Item | Value |
| :--- | :--- |
| Brand / Model | HSGM X99-CF4 (DDR4, single-socket) |
| `$FID` | `G3X99907` (SMBIOS `HSGM / X99`) |
| Stock BIOS Date | `10/12/2020` (8-series PCH ME `9.1.40.1000` / `PCHSTRP0 = 0x0020D483`) |
| Stock Archive | [`bak/HSGM_CF4_stock.rom`](bak/HSGM_CF4_stock.rom) (16 MB, `MD5=cb601aca69132866bf3b073594877a8b`) |
| First 8 MB (`IFD+ME`) | Byte-identical to stock |

## 2. Key Features

- **Clean NVRAM Wipe**: Rebuilt `FV[0]` solely from clean factory `9221315B` `StdDefaults` and erased `FV[1]` to `0xFF`, eliminating all 273+195 personal boot entries and custom settings from the player dump.
- **Ported Native Resizable BAR (`PciBus`)**: Stock `CF4` `PciBus` (68,800 B) differs from `HSGM-X99-PF4` stock by 1 single byte (`@0xE3A7`: `0x57` vs `0x53`). Ported `PF4` native ReBAR `PciBus` (69,440 B), patched `GetVariable("Setup")` buffer size `@0xE5D4` to `0x57`, and verified via disassembly that `Above 4G` and `ReBAR` both bind to `Setup[0x1E]` (enabled by default in Sweet-Spot edition, no `ReBarState.exe` needed).
- **Microcode, `A134C001` v5.5 & `A134S3Pei`**: Removed `0x000306F2 rev 0x3D` (preserving `0x306F1`/`0x406F0`/`0x406F1 rev 0x0B00002E`, `MPDT`, and `FIT`); injected `A134C001` v5.5 (`IntelSetup = 0x17CB`) with 3-site `PpmInitialize` (`sigA`) anti-overwrite patch and 32-bit XIP `A134S3Pei` in `FV[3]`.
- **Hidden Menus & `Form 0x0081` + `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`; inserted `EFI_IFR_REF` (`QID=0x2852`) to `Form 0x0081` (*Memory Timings & Voltage Override*) inside `Form 0x0004`, shifting 2,112 `$SPF` pointers and syncing `CONTROL_INFO` / `PageParentID`.
- **Factory `UncoreInitPeim` Command Timing `3N` Lock Fix (2026-12-22, Plan B)**: Stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`, ignoring BIOS Command Timing settings. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N` for compatibility, while manual `1N / 2N / 3N` genuinely takes effect**.
- **4-Store Defaults, `_DEF` Edition, Branding & Localization**: Sweet-Spot disables CSM, unifies OpROMs to UEFI, enables Above 4G/ReBAR/S3/C2, sets `Core/CLR/SA` prefix to `[-]` (`0 mV`), and disables C3/C6 & `PCH DMI ASPM`. Includes `CF4ZH_DEF` (stock defaults for non-GOP legacy GPUs), `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese UI (901 glyphs, 0 missing).

> [!CAUTION]
> **Avoid garbled Chinese BIOS text**: When using `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Clear CMOS if garbled text occurs.

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`CF4ZH.ROM`** | `16,777,216 B` | `323a3c62524414e2f0d9713fb7b071bd` | `e474c6219c411b56d90d5a758b4fce2a86debac288cec9b1091faf4bfeaad90e` |
| **`CF4ZH_8M.bin`** | `8,388,608 B` | `bc9428fc88a5bc8fbfc2933da34d1987` | `413a54f15b5b2cfc323a19660a120ade8d6d56f357258516b71658542b6b587a` |
| **`CF4ZH_DEF.ROM`** | `16,777,216 B` | `aa7d840440f6c024c0be386ee996a924` | `27bdc74a0b28a9a14bc978dc8a7625673b895194ce26b4ab200267c216c13d23` |
| **`CF4ZH_DEF_8M.bin`** | `8,388,608 B` | `9683fe482c3c88e4e68ccfc664140623` | `f2461c33f4160b3ae86525ed95d9824e3c932788a7e29490b019475132359236` |
| [`bak/HSGM_CF4_stock.rom`](bak/HSGM_CF4_stock.rom) | `16,777,216 B` | `cb601aca69132866bf3b073594877a8b` | `ee4ee05ec822b4029aafcfdfc660bba7e6f37f153bae81a10d30a3da641abe00` |

## 4. Flashing Instructions

- **Anti-Brick Check**: Confirm motherboard is **HSGM X99-CF4** (DDR4, `$FID=G3X99907`, `10/12/2020`). Do NOT mix with `PF4/PF7/YF3 (G3X99911)` or `S680 (FLX99011)`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat`.
- **Programmer**: Flash full 16 MB `CF4ZH.ROM` (or `CF4ZH_DEF.ROM`) and clear CMOS after flashing.
