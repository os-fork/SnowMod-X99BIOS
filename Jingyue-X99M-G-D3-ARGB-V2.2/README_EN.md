# JGINYUE X99M-G D3/ARGB V2.2 — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `MG3V2ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `MG3V2ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> ⚠️ **Untested on physical hardware** | Built from the clean stock BIOS inside `X99M-G D3 ARGB v2.2.rar` (`原版BIOS`, not the bundled turbo mod). Passed `x99_rom_inspect.py`, `x99_bios_localize.py`, `audit_dxe_driver.py`, and `UEFIExtract_win64.exe` verification. Please share test feedback in [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions).

## 1. Motherboard & Stock Image

| Item | Value |
| :--- | :--- |
| Brand / Model | JGINYUE X99M-G D3/ARGB V2.2 (DDR3, single-socket; stock SMBIOS reports `V2.1`) |
| `$FID` | `X9MG3006` (unique FID) |
| Stock BIOS Date | `10/31/2025` (stock image inside official archive) |
| Super I/O | `NCT5532D` (incl. `NCT5532D_SMF`) |
| Stock Image | `原厂底包/X9MG3006.bin` (16 MB, `MD5=15f611cb6f1275bbacfe3360c303d45d`) |
| Lower 8 MB (`IFD+ME`) | Byte-identical to stock (shared with `Jingyue-X99M-G-D4-ARGB-V2.3` / `Jingyue-X99M-D-D3`) |

## 2. Mod Features (SnowMod-X99BIOS v5.6)

- **Microcode & Dynamic Turbo/Undervolt**: Removes `0x000306F2` (keeps `0x306F1`/`0x406F0`/`0x406F1`, `MPDT` locked in place, `FIT` updated); injects `A134C001` v5.6 + `PpmInitialize` 3-site patch (`sigB`) + `A134S3Pei` v5.6 S3 resume (`FV[2]`).
- **Native Resizable BAR**: Preserves stock native `PciBus` Resizable BAR (`Above 4G` @ `0x47`, `Re-Size BAR` @ `0x48`), enabled by default in the sweet-spot image.
- **Hidden Menu Unlock & 4-Store Sync**: Unlocks `OverClocking Feature` (`Form 0x03F0`) and `XE Ratio Limit` (`Form 0x0381`); `Form 0x0081` is already open. Sweet-spot defaults synced across all 4 stores: `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`, `Package C State = C0/C1`, `CPU C6 report = Disabled`, `PCH DMI ASPM = Disabled`, `PL1 Ovrd = Enabled`, `PL1 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, negative offset prefix `[-]` (`Core = 30 mV`, `CLR = 20 mV`, `SA = 0 mV`). Companion `_DEF` image keeps stock defaults.
- **Branding & Localization**: `AMITSE` banner + `SnowModBrandDxe` (`5A90D301`) + adaptive `SnowModGopLogoDxe` (`5A90D302`); bilingual `SimSun 16px` UI (895 glyphs, 0 missing, incl. `Above 4G` warning).

## 3. Image Checksums

| File | Size | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MG3V2ZH.ROM` | 16,777,216 B | `0cac8fd5d02eb03dc6c0f484a973eae5` | `f36e1c4269d2063f836826a2e124f3bb0a9dedcf1814ba41ab645ea5a18e6de2` |
| `MG3V2ZH_8M.bin` | 8,388,608 B | `ce8738b353b3e9378b9b97b04d989086` | `c5a58e82cf32454046e86fced2eafeea2d76f2ef47cc14e99aa9d6ce73a250d0` |
| `MG3V2ZH_DEF.ROM` | 16,777,216 B | `aaf3f18fac441d717cf8f0fa38842ac2` | `932008bd3784f8e29083f09de14c9e88892950599f023edd6817371e148380a1` |
| `MG3V2ZH_DEF_8M.bin` | 8,388,608 B | `5fbe2d3d329f5c5c8797e9b24ddceb49` | `424f6ee0c324e697d4bd8605a3f57d2e89e4d2ebb1dc70e7fb83e9f00bdd27a9` |

## 4. Flashing Notes

- **Anti-cross-flash Warning**: Confirm PCB silkscreen is **JGINYUE X99M-G D3/ARGB V2.X/V2.2** (DDR3, `$FID=X9MG3006`). Never cross-flash with DDR4 `X99M-G D4/ARGB V2.3` (`X99MG007`), `X99M GAMING D3/ARGB` (`X9MPS007`), or other revisions!
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
- **DOS**: Use `X_DOS.bat` (with backup) or `X_DOS_NOBACKUP.bat`.
- **SPI Programmer**: Write full 16 MB `MG3V2ZH.ROM` (or `MG3V2ZH_DEF.ROM`), then clear CMOS with power disconnected.
