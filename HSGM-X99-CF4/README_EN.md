# HSGM X99-CF4 — SnowMod-X99BIOS v5.4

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
- **Microcode, `A134C001` v5-C & `A134S3Pei`**: Removed `0x000306F2 rev 0x3D` (preserving `0x306F1`/`0x406F0`/`0x406F1 rev 0x0B00002E`, `MPDT`, and `FIT`); injected `A134C001` v5-C (`IntelSetup = 0x17CB`) with 3-site `PpmInitialize` (`sigA`) anti-overwrite patch and 32-bit XIP `A134S3Pei` in `FV[3]`.
- **Hidden Menus & `Form 0x0081` + `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`; inserted `EFI_IFR_REF` (`QID=0x2852`) to `Form 0x0081` (*Memory Timings & Voltage Override*) inside `Form 0x0004`, shifting 2,112 `$SPF` pointers and syncing `CONTROL_INFO` / `PageParentID`.
- **Factory `UncoreInitPeim` Command Timing `3N` Lock Fix (2026-12-22, Plan B)**: Stock `UncoreInitPeim` (`0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`, ignoring BIOS Command Timing settings. Patched via a `.text` trampoline at `0x926C0` to read `IntelSetup+0x1245`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N` for compatibility, while manual `1N / 2N / 3N` genuinely takes effect**.
- **4-Store Defaults, `_DEF` Edition, Branding & Localization**: Sweet-Spot disables CSM, unifies OpROMs to UEFI, enables Above 4G/ReBAR/S3/C2, sets `Core/CLR/SA` prefix to `[-]` (`0 mV`), and disables C3/C6 & `PCH DMI ASPM`. Includes `CF4ZH_DEF` (stock defaults for non-GOP legacy GPUs), `AMITSE` banners, `SnowModBrandDxe` (`5A90D301`), `SnowModGopLogoDxe` (`5A90D302`), and `SimSun 16px` bilingual Chinese UI (901 glyphs, 0 missing).

> [!CAUTION]
> **Avoid garbled Chinese BIOS text**: When using `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Clear CMOS if garbled text occurs.

## 3. Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`CF4ZH.ROM`** | `16,777,216 B` | `6a77cd431117598153ebe4ee04d1b53a` | `0094458560ee61c203a3efb40cfcb9aadd165c43bab33a6bc6a54e06af6f60c2` |
| **`CF4ZH_8M.bin`** | `8,388,608 B` | `97c1e02d6971f99e98b4f9438520fbd4` | `b11b891b18087602e36eb69ca07dc0453c73339fd0a9d4b24b41df6d1b62ee42` |
| **`CF4ZH_DEF.ROM`** | `16,777,216 B` | `3808da3535a69574ba84ea517d7e4b8f` | `3bf8757d8bc2be9f6362e8dc9fb2d134a970eb9a821a1afa5455d8e754e9a267` |
| **`CF4ZH_DEF_8M.bin`** | `8,388,608 B` | `f5aa2d0532d6b3ec500f68af7b567e9f` | `d0747ee7b4435df92940753b83d40216c61eed295fb345cb8581f789a279209b` |
| [`bak/HSGM_CF4_stock.rom`](bak/HSGM_CF4_stock.rom) | `16,777,216 B` | `cb601aca69132866bf3b073594877a8b` | `ee4ee05ec822b4029aafcfdfc660bba7e6f37f153bae81a10d30a3da641abe00` |

## 4. Flashing Instructions

- **Anti-Brick Check**: Confirm motherboard is **HSGM X99-CF4** (DDR4, `$FID=G3X99907`, `10/12/2020`). Do NOT mix with `PF4/PF7/YF3 (G3X99911)` or `S680 (FLX99011)`.
- **Windows**: Run `FLASH_WINDOWS_CF4_BIOS_ONLY.bat` (recommended) or `FLASH_WINDOWS_CF4_FULL.bat` as Administrator. Use `_DEF` for non-GOP legacy GPUs.
- **DOS**: Use `X_CF4.bat` or `X_CF4_NOBACKUP.bat`.
- **Programmer**: Flash full 16 MB `CF4ZH.ROM` (or `CF4ZH_DEF.ROM`) and clear CMOS after flashing.
