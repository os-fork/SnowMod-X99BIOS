# PASN X99-I9T V1.3 Single-Socket (SnowMod-X99BIOS v5.6 Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `I9TV13ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/mining/non-GOP GPUs or when unsure |
| **Sweet-Spot Default** | `I9TV13ZH_8M.bin` | CSM off, 4G on, OpROM pure UEFI, tuned turbo/power preset (`-30/-20 mV`, `56s`, `C0/C1`, `OC Lock=Disable`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: PASN I9T V1.3 Single-Socket (LGA2011-3, desktop 8-series chipset `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`, PEI `NCT6792D` / stock Setup label `NCT5532D`, `$FID = X9I9T006`, `2018-01-26`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3/PASN-X99-I9T-V1.3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the stock 16 MB base [`原厂底包/PASN_I9T_V1.3.rom`](原厂底包/PASN_I9T_V1.3.rom) (`PASN I9T V1.3.rom`, `$FID = X9I9T006`, `2018-01-26`, SMBIOS Type 2 `Default string / I9T`, MD5 `3e169baad76c48bc0b0d9e2dc83a6035`), preserving the stock first 8 MB IFD/ME (`ME 9.1.40.1000`), SMBIOS hardware identifiers, and `NCT6792D` support. Includes **`A134C001 v5.6`**, **`A134S3Pei v5.6`**, 3-site `PpmInitialize` anti-overwrite patch, **`ReBarDxe` + `ReBarState.exe`**, unlocked hidden menus + **`Form 0x0081`** memory timing entry, 4-store default sync, `SimSun 16px` bilingual UI (`917` glyphs), `SnowModBrandDxe`, and `SnowModGopLogoDxe`.

---

## ✨ Key Changes

- **Single-Socket `SnowMod v5.6` Dynamic Turbo & S3 Resume**: Removed `0x000306F2 (rev=0x3B)` from `FV[3]` (kept `0x0406F1:0x0B000025`, `0x0406F0:0x14`, `0x0306F1:0x14`, `MPDT` locked at `ffs_end - 0x10`, `FIT @ 0xFFD90000`); injected `A134C001 v5.6` (`IntelSetup = 0x17CB`, diag `PasnI9tA134Dig`, `SmPerfSnap`/`SmOcSnap`, `ocBins == 7` unlocked CPU support) and 32-bit XIP `A134S3Pei v5.6` (`FV[2] @ 0x6AF640`, `base=0xFFEAF698`); patched `PpmInitialize` (`15,168 B`) at `0x3067` / `0x332E` / `0x1FFF`.
- **Resizable BAR (`ReBarDxe` + `ReBarState.exe`)**: Stock `PciBus` (`68,608 B`) reads `Setup` (`0x12F` bytes) with `disp32` offsets `0x80–0x98`, incompatible with `disp8` native ReBAR donors. Stock `PciBus` is kept untouched; `ReBarDxe` (`A8EE1777`) is injected and `ReBarState.exe` is bundled.
- **Hidden Menus & `Form 0x0081` Unlocked + 4-Store Default Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`, and `0x03A3` (`PP0_CURT_CFG_CTRL_MSR`); expanded `Platform.efi` `.rsrc` by `+0x20` bytes (shifting `.reloc`, `DataDirectory[5]`, `SizeOfImage`) and inserted `Form 0x0081` (`Memory Timings & Voltage Override`, `QID=0x2852`) into `Form 0x0004` with full `$SPF` pointer shift (`2,111` pointers, `IfrInfo 206930 -> 206945`, `PageParentID 0x37 -> 0xA7`). Sweet-spot defaults: `Above 4G=1`, `CSM=0`, `Boot option filter=UEFI only`, `OpROM=UEFI`, `OC Lock=Disable`, `Core -30 mV / CLR -20 mV / SA 0 mV`, `PL1 Ovrd=1 / Auto 1.2x/1.4x TDP / Tau=56s`, `Pkg C-State=C0/C1`, `C3/C6=0`, `DMI ASPM=0`, `L1 Substates=0`, `MemTest=0`, `Command Timing=Auto` (stock `ACPI Sleep State @ 0x2A` is already `S3`).
- **Bilingual UI & Branding**: `SimSun 16px` font (`917` glyphs: `103` narrow + `814` wide, `0` missing, `0` blacklist hits, includes Above 4G + Legacy Video garbled-screen warning); `AMITSE` bars updated; `SnowModBrandDxe` (`SnowMod-I9TV13-v5.6`, preserving Type 2 `Default string / I9T`) + `SnowModGopLogoDxe` (`5A90D302-99B1-4C53-A100-536E6F77474F`).

---

## ⚠️ Warnings & Quick Steps

> [!CAUTION]
> 1. **Same-Board Dual-UI Editions (Clear CMOS After Switching)**: This is the **classic text-UI edition** (`$FID = X9I9T006`, `2018-01-26`) for **PASN X99-I9T V1.3**. The GUI edition [`PASN-X99-I9T-V1.3-GUI`](../PASN-X99-I9T-V1.3-GUI/) (`$FID = X99104`, `2018-10-11`, MSI Click BIOS II GUI) is for the same motherboard — choose whichever UI you prefer, **always power off and clear CMOS after switching between classic and GUI editions**, and never cross-flash onto other X99 motherboard models! Always back up your stock BIOS first; if the board fails to POST after flashing, recover with an SPI programmer using the full 16 MB backup.
> 2. **Pick `_DEF` for MBR/Legacy GPUs**; only use sweet-spot `I9TV13ZH_8M.bin` on confirmed GPT/UEFI + GOP GPUs.
> 3. **Enable ReBAR**: After flashing sweet-spot and clearing CMOS, run **`ReBarState.exe`** as administrator in Windows, enter **`32`**, press Enter, and reboot.
> 4. **Avoid Garbled Chinese BIOS Text**: Never enable `Above 4G Decoding` while `CSM Video = Legacy`; clear CMOS to recover if garbled.
> 5. **VRM Safety (v5.6)**: Sweet-spot uses `PL1 Ovrd=Enabled`, `1.2x/1.4x` factory TDP, `Tau=56s`, `Core -30 mV / CLR -20 mV / SA 0 mV`, `C0/C1`; `_DEF` keeps stock `IntelSetup` defaults (`0 mV`, `Tau=1s`; note that stock `OFF_PL1_EN (0x13B7) = 1`, `PL1_VAL = 0`, so `v5.6` still runs `1.2x/1.4x TDP`). Disable `PL1 Ovrd` or cap watts on boards with weak VRM cooling.

1. Extract to a short ASCII path (e.g., `C:\I9TV13\`), run **`一键刷写BIOS.bat`** as administrator, pick by filename, confirm board ID (`Y`), and wait for backup + BIOS-region write + readback verify.
2. Power off and clear CMOS (or `F3` Load Optimized Defaults → `F4` Save). Keep `Offset Prefix = [-]` when tuning undervolts.
3. E5 v3 users: if all-core turbo is not active yet in CPU-Z/HWiNFO, run `微码开关工具.bat` (`Y` to bypass, `R` to restore). Sweet-spot UEFI/GPT users: run `ReBarState.exe` (`32`).

---

## Files & Checksums

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`I9TV13ZH_8M.bin`** | `8,388,608` | Sweet-spot 8 MB BIOS region (Windows `-bios` primary) | `CED14090D2A712C562AFC11DC7B10BED` | `000818FF8B1B0304F2429F291F0F5D3DBB570314722E7E10BA0A9AF75AE40498` |
| **`I9TV13ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8 MB BIOS region (Legacy/MBR safe) | `E57F8554571F4B4C0EA096DFB4DE73E8` | `1164F29549F1D951C0DF704639CB93FDD510FB6D3111A3DEEBA7C349A2486406` |
| **`I9TV13ZH.ROM`** | `16,777,216` | Sweet-spot 16 MB full image (incl. stock IFD/ME) | `86E19AFFDA3EBA2E50880F32E904DF28` | `CCD8113535ACD73411D56AA76F732BBD8FABF8410732F9B3558F462CCDBEE822` |
| **`I9TV13ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16 MB full image (incl. stock IFD/ME) | `F91A3DA80A4AAA922B1B4A0A1AD2A5D7` | `A1F7656FC75F6A27727048B6778CD1A367A182E0698656DBDFC5C9786B3C33F2` |
| [`原厂底包/PASN_I9T_V1.3.rom`](原厂底包/PASN_I9T_V1.3.rom) | `16,777,216` | Stock 16 MB base (`$FID = X9I9T006`, `2018-01-26`) | `3E169BAAD76C48BC0B0D9E2DC83A6035` | `A44875A2503A48A926C2FA9C3BE4C7D84169BDCB5647841A2A226DE44A0B8C50` |
