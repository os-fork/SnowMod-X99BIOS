# KOENAO X99-Turbo V1.31 (Custom BIOS)

> `兼容性体检.bat` is a read-only hardware check and does not run FPT. Review the report and press C to copy. Share only the compatibility JSON when reporting issues; never post raw logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Menu numbers follow `board.json` and available files. `B` backs up only, `R` restores a verified local backup, and `I` shows info. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a separate full dump and `A → E` to extract and flash BIOS-only from a registered ROM.

### Variant Selection (Use `_DEF` for MBR Disks)

| Variant | Image | Default Preset | Recommended Use |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `TB131ZH_DEF_8M.bin` | All mods kept; CSM On, 4G/ReBAR Off, `0 mV` | **Required for MBR (Legacy) OS disks!** Older GPUs without ReBAR/UEFI GOP, mining cards, or unknown partition scheme |
| **Sweet-Spot Defaults** | `TB131ZH_8M.bin` | CSM Off, 4G/ReBAR On, sweet-spot tuning | **Only for** confirmed **GPT (UEFI)** OS disks + UEFI/GOP GPUs compatible with Above 4G/ReBAR |

> **Target Board**: KOENAO X99-Turbo V1.31 (single-socket LGA2011-3, desktop 8-series PCH / ME `9.1.30.1008` / `PCHSTRP0 = 0x0020D7A2`, 16MB SPI, `$FID = X99H8816`, `2023-02-24`, `IT8772E`) ｜ **Status**: ⚠️ Not hardware-tested (built from community dump in [Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74))  
> **Quick Links**: [📦 Download Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TB131/Koenao-X99-Turbo-V1.31-flash-kit.zip) ｜ [中文说明](README.md)

Built from the community dump `REC_16M_X9H8A00X_20230224.bin` (`$FID = X99H8816`, `2023-02-24`, SMBIOS `OEM / X99-Turbo `) shared in [Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74). Preserves the original first 8MB IFD/ME (`9.1.30.1008`) byte-for-byte, removes the hardcoded legacy `Ser8989_DXETurboHack`, rebuilds a clean single-`StdDefaults` `FV[0]` with erased `FV[1]`, and upgrades to **`SnowMod-X99BIOS v5.5`** (`A134C001 v5.5` + `A134S3Pei v5.5` + `PpmInitialize` 3-site patch + transplanted native `PciBus` ReBAR linked to `Above 4G` + `640×480 → 800×600` Mode 0 fix + `SimSun 16px` bilingual UI).

---

## ⚠️ Read Before Flashing

> [!CAUTION]
> 1. **Do NOT cross-flash `$FID = X99H8816` siblings**: Only for **KOENAO X99-Turbo V1.31** (`$FID = X99H8816`, `2023-02-24`, ME `9.1.30.1008`, `IT8772E`, 16MB SPI). Do not cross-flash with `Jingyue X99M-H D3`, `TITANIUM D3/D4 V1.21`, or `TG-X99G581`. If a flash fails to POST, recover with a hardware SPI programmer using a full 16MB `.ROM` or your backup (never write `_8M.bin` as a 16MB image).
> 2. **Pick the right variant**: Use `TB131ZH_DEF_8M.bin` for MBR disks or legacy/non-GOP GPUs.
> 3. **Prefer BIOS-only (8MB) flashing**: Extract to a short ASCII path (e.g. `C:\TB131\`) and run `一键刷写BIOS.bat`.
> 4. **Prevent Chinese garbled text**: Never enable `Above 4G Decoding` while `CSM Video = Legacy`. Set `Video = UEFI` → save & reboot → disable `CSM` → enable `Above 4G`. Clear CMOS to recover if garbled.

---

## 🔧 Technical Summary & Checksums

<details>
<summary>⚙️ Click to expand binary mod details</summary>

1. **Clean NVRAM & First 8MB Preserved**: `ROM[:0x800000]` is byte-identical to `原厂底包/REC_16M_X9H8A00X_20230224.bin`. Rebuilt `FV[0]@0x800000` with a single clean `StdDefaults` from `9221315B` (`State=0xF8`, tail GUID `6fd29945...`) and erased dirty `FV[1]@0x840000` to `0xFF`. Zero `UEFIExtract` warnings.
2. **Engine (`SnowMod v5.6`)**: Replaced `Ser8989_DXETurboHack` (`e7df4cfa` @ `0xB5F8A0`) in-place with an equal-length `PAD (0xF0)`. Injected `A134C001 v5.6` (`IntelSetup = 0x17A4`, `DIAG = Tb131A134Dg`, `OFF_PP0_CUR_EN = 0x15E6`, `OFF_PP0_CUR_LIM = 0x1385`), 32-bit XIP `A134S3Pei v5.6` (`@0x699670`, `ImageBase = 0xFFE996C8`), and 3-site patched `PpmInitialize` (`3FFCAE95`, `sigB`, outer `112 B DXE_DEPEX` preserved).
3. **Microcode / `FIT` / `MPDT`**: `0x306F2` already absent in dump; retained `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and `0x0406F1 (0x0B00002E)` with `MPDT` locked at `ffs_end - 0x10` (`0xE99664`) and valid `FIT @ 0xD90000`.
4. **Transplanted Native ReBAR `PciBus`**: Relocated `TG-X99G581` `PciBus` (`3C1DE39F`) to `Setup` size `0x5E` (`mov ecx, 0x5e @ 0xE5D3`), linked `[rbx+3]` & `[rbx+4]` to `Setup[0x26]` (`Above 4G`), `[rbx+5]` → `0x27`, `[rbx+6]` → `0x28`, and shifted all 28 `[rdi]` reads by `-0x0E`.
5. **Display Mode 0 & Branding**: Patched both `GraphicsConsole` (`0x1FCC`) and `CsmVideo` (`0xADC`) Mode 0 from `640×480` to `800×600`. Updated `AMITSE` banners and injected `SnowModBrandDxe v5.6` (`SnowMod-TB131-v5.6` / `01/01/2027`, preserving stock Type 2 vendor/product).
6. **4-Store Defaults & `_DEF`**: Synchronized `FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (exact Layout B Setup 5/5 + `ndef DefaultId=0`), and `Setup/Platform IFR` (`Setup[0x0A]` only defines `0 = Suspend Disabled`, kept at stock `0`). Sweet-spot preset: `C0/C1`, `PL1 Ovrd=1 / Auto / Tau=56s`, Core `-30 mV` / CLR `-20 mV` / SA `0 mV`, `Above 4G=1`, `CSM=0`, OpROM=`UEFI`. `_DEF` keeps all mods/localization with clean stock defaults.
7. **Localization**: `Setup` (`526` left / `119` help), `Platform` (`4306` left / `824` help), `AMITSE` (`161` strings), `895` `SimSun 16px` glyphs (`0` missing, `0` blacklist hits).

</details>

<details>
<summary>📦 Click to expand checksums</summary>

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TB131ZH_8M.bin`** | `8,388,608` | 8MB BIOS region (sweet-spot, Windows `-bios`) | `d7b58f4e33dd7c9430839dbd6b0538bc` | `19fc622458d40bd3d7a098bc0b67751b0697a874b965b8996217a14e7db3d093` |
| **`TB131ZH_DEF_8M.bin`** | `8,388,608` | 8MB BIOS region (stock defaults, MBR/legacy GPU) | `04daf61aa0009ecd8bc9030c524db983` | `630e4ebbbd7c3ee98e950a626d127ed1c31a5932e762c259d0359822c622cfaa` |
| **`TB131ZH.ROM`** | `16,777,216` | Full 16MB ROM (sweet-spot, stock first 8MB) | `ba0c291957d96254f4a6a936397ef3e5` | `b1baf1bfa49f0d174f128016917898e39512f2d0d216967db71370b3057a2dc1` |
| **`TB131ZH_DEF.ROM`** | `16,777,216` | Full 16MB ROM (clean stock defaults) | `f80220da474753a540624f45b3bb40d7` | `873383bedbca5bda68018eb7352d7bfb5846da8a03c37af3a8579f8b2486669a` |
| [`原厂底包/REC_16M_X9H8A00X_20230224.bin`](原厂底包/REC_16M_X9H8A00X_20230224.bin) | `16,777,216` | Source 16MB community dump (`X99H8816`, `2023-02-24`) | `3706d71a15686b4ed11af948d8def5da` | `49f76396bee11ed44dd217aeab808ea1b43b5c7f0440267e93a398600a8d3a93` |

</details>
