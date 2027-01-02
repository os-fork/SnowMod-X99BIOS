# HSGM X99-CF4 — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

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
| Stock Archive | [`原厂底包/HSGM_CF4_stock.rom`](原厂底包/HSGM_CF4_stock.rom) (16 MB, `MD5=cb601aca69132866bf3b073594877a8b`) |
| First 8 MB (`IFD+ME`) | Byte-identical to stock |

## 2. Key Features

- **Clean NVRAM Wipe**: Rebuilt `FV[0]` solely from clean factory `9221315B` `StdDefaults` and erased `FV[1]` to `0xFF`, eliminating all 273+195 personal boot entries and custom settings from the player dump.
- **Ported Native Resizable BAR (`PciBus`)**: Stock `CF4` `PciBus` (68,800 B) differs from `HSGM-X99-PF4` stock by 1 single byte (`@0xE3A7`: `0x57` vs `0x53`). Ported `PF4` native ReBAR `PciBus` (69,440 B), patched `GetVariable("Setup")` buffer size `@0xE5D4` to `0x57`, and verified via disassembly that `Above 4G` and `ReBAR` both bind to `Setup[0x1E]` (enabled by default in Sweet-Spot edition, no `ReBarState.exe` needed).
- **Microcode, `A134C001` v5.6 & `A134S3Pei`**: Removed `0x000306F2 rev 0x3D` (preserving `0x306F1`/`0x406F0`/`0x406F1 rev 0x0B00002E`, `MPDT`, and `FIT`); injected `A134C001` v5.6 (`IntelSetup = 0x17CB`) with 3-site `PpmInitialize` (`sigA`) anti-overwrite patch and 32-bit XIP `A134S3Pei` in `FV[3]`.
- **Hidden Menus & `Form 0x0081` + `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`; inserted `EFI_IFR_REF` (`QID=0x2852`) to `Form 0x0081` (*Memory Timings & Voltage Override*) inside `Form 0x0004`, shifting 2,112 `$SPF` pointers and syncing `CONTROL_INFO` / `PageParentID`.
- **Factory `UncoreInitPeim` Command Timing `3N` Lock Fix (2026-12-22, Plan B)**: Stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`, ignoring BIOS Command Timing settings. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N` for compatibility, while manual `1N / 2N / 3N` genuinely takes effect**.
- **4-Store Defaults, `_DEF` Edition, Branding & Localization**: Sweet-Spot disables CSM, unifies OpROMs to UEFI, enables Above 4G/ReBAR/S3/C2, sets `Core/CLR/SA` prefix to `[-]` (`0 mV`), and disables C3/C6 & `PCH DMI ASPM`. Includes `CF4ZH_DEF` (stock defaults for non-GOP legacy GPUs), `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese UI (901 glyphs, 0 missing).

> [!CAUTION]
> **Avoid garbled Chinese BIOS text**: When using `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Clear CMOS if garbled text occurs.

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`CF4ZH.ROM`** | `16,777,216 B` | `e5e1e622ec7fdaa749dc9bf32ad53414` | `0c4bd6ce1432137862a92b19b4e7abe94ddf242db787d2551d7e38a3391f0f4b` |
| **`CF4ZH_8M.bin`** | `8,388,608 B` | `acd29a37ad3fe85d8708db897a8698c1` | `08248bd3079a3d15333d5dd99bf73aa80c48c3863cad3924981532c007b1603b` |
| **`CF4ZH_DEF.ROM`** | `16,777,216 B` | `87387458bf88a7b9151d0ef7a2743634` | `5150bf899ae16885dd7e454a9e6fa280388df818dc19da8175bc6eaa43abe451` |
| **`CF4ZH_DEF_8M.bin`** | `8,388,608 B` | `74316c518f93b2f0e6054aa93dd0f3d7` | `4e7b4207b19b4518f6d57b94b66bb40e8553f185f65720d9150923979b94cb02` |
| [`原厂底包/HSGM_CF4_stock.rom`](原厂底包/HSGM_CF4_stock.rom) | `16,777,216 B` | `cb601aca69132866bf3b073594877a8b` | `ee4ee05ec822b4029aafcfdfc660bba7e6f37f153bae81a10d30a3da641abe00` |

## 4. Flashing Instructions

- **Anti-Brick Check**: Confirm motherboard is **HSGM X99-CF4** (DDR4, `$FID=G3X99907`, `10/12/2020`). Do NOT mix with `PF4/PF7/YF3 (G3X99911)` or `S680 (FLX99011)`.
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat`.
- **Programmer**: Flash full 16 MB `CF4ZH.ROM` (or `CF4ZH_DEF.ROM`) and clear CMOS after flashing.
