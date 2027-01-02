# PASN GAMER I9T V1.3 GUI (`$FID = X99104`, SnowMod-X99BIOS v5.6 Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `I9TGUIZH_DEF_8M.bin` | All modded features kept; CSM on, 4G off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/mining/non-GOP GPUs or when unsure |
| **Sweet-Spot Default** | `I9TGUIZH_8M.bin` | CSM off, 4G on, OpROM pure UEFI, tuned turbo/power preset (`-30/-20 mV`, `56s`, `C0/C1`, `OC Lock=Disable`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: PASN GAMER I9T V1.3 GUI Single-Socket (LGA2011-3 DDR4, MSI Click BIOS II GUI base, non-C612 desktop 8-series chipset `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`, `NCT6792D`, `$FID = X99104`, `2018-10-11`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3-GUI/PASN-X99-I9T-V1.3-GUI-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the stock 16 MB base [`原厂底包/PASNX99I9T_V1.3_GUI.rom`](原厂底包/PASNX99I9T_V1.3_GUI.rom) (`PASNX99I9T V1.3_GUI.rom`, `$FID = X99104`, `2018-10-11`, SMBIOS Type 2 `PASN / GAMER I9T / 1.3`, MD5 `FE8A8CB1790D37C477C2A2D9D9793E37`), preserving the stock first 8 MB IFD/ME (`ME 9.1.40.1000`), static SMBIOS/DMI (`DAF4BF89`), stock `PciBus`, stock `OemLogo` / `MyOemLogo1` / JPEG `Logo.bmp`, and `NCT6792D` support. Includes **`A134C001 v5.6`**, **`A134S3Pei v5.6`**, 3-site `PpmInitialize` anti-overwrite patch, **`ReBarDxe` + `ReBarState.exe`**, unlocked hidden menus + **`Form 0x0081`** memory timing entry, clean NVRAM rebuild + 4-store default sync, `SimSun 16px` bilingual UI (`966` glyphs), and `SnowModBrandDxe`.

---

## ✨ Key Changes

- **Single-Socket `SnowMod v5.6` Dynamic Turbo & S3 Resume**: Removed `0x000306F2 (rev=0x3B)` from `FV[3]` (shifted `0x0406F0:0x14` forward, kept `0x0306F1:0x14` / `0x0406F0:0x14` / `0x0406F1:0x0B000025`, `MPDT` locked at `0xF2D200`, cleared `FIT[5]` at `0xDF0000` while preserving `Type 0x02/0x07/0x08/0x0A`); injected `A134C001 v5.6` (`IntelSetup = 0x17CB`, diag `I9tA134Dig`, `SmPerfSnap`/`SmOcSnap`, `ocBins == 7` unlocked CPU support) and 32-bit XIP `A134S3Pei v5.6` (`FV[3] @ 0xF2D210`, `base=0xFFF2D268`); patched `PpmInitialize` (`15,168 B`) at `0x306F` / `0x3336` / `0x2007` with fixed FFS data checksums.
- **Resizable BAR (`ReBarDxe` + `ReBarState.exe`)**: Stock `PciBus` (`67,232 B`) uses a 5-byte `PCI_COMMON_SETUP_DATA` (`Setup[0x25C]` = `Above 4G`, `Setup[0x25D]` = `SR-IOV`) on an MSI `0x3B6`-byte `Setup` layout without native ReBAR. Stock `PciBus` is kept untouched; `ReBarDxe` (`A8EE1777`) is injected and `ReBarState.exe` is bundled.
- **Hidden Menus & `Form 0x0081` Unlocked + Clean NVRAM & 4-Store Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`, and `0x03A3` (`PP0_CURT_CFG_CTRL_MSR`); inserted `Form 0x0081` (`Memory Timings & Voltage Override`, `QID=0x3852`) into `Form 0x0004` with full `$SPF` pointer shift (`2,104` pointers, `IfrInfo 206968 -> 206983`, `PageParentID 0x71 -> 0xE1`); rebuilt clean `FV[0]` from unlinked factory `StdDefaults` and wiped `FV[1]`. Sweet-spot defaults: `Above 4G=1`, `CSM=0`, `OpROM=UEFI`, `Boot mode=UEFI`, `OC Lock=Disable`, `Core -30 mV / CLR -20 mV / SA 0 mV`, `PL1 Ovrd=1 / Auto 1.2x/1.4x TDP / Tau=56s`, `Pkg C-State=C0/C1`, `C3/C6=0`, `MemTest=0`, `Command Timing=Auto`.
- **Bilingual UI & Branding**: `SimSun 16px` font (`966` glyphs: `103` narrow + `863` wide, `0` missing, `0` blacklist hits, `UEFIExtract` `0` warnings); `AMITSE` bars updated before `.rsrc`; `SnowModBrandDxe` (`SnowMod-I9TGUI-v5.6`, preserving Type 2 `PASN / GAMER I9T`); stock MSI Click BIOS II `OemLogo` / `MyOemLogo1` / JPEG `Logo.bmp` preserved untouched.

---

## ⚠️ Warnings & Quick Steps

> [!CAUTION]
> 1. **Same-Board Dual-UI Editions (Clear CMOS After Switching)**: This is the **GUI edition** (`$FID = X99104`, `2018-10-11`, MSI Click BIOS II GUI, DDR4, `NCT6792D`, `ME 9.1.40.1000`) for **PASN X99-I9T V1.3**. The classic text-UI edition [`PASN-X99-I9T-V1.3`](../PASN-X99-I9T-V1.3/) (`$FID = X9I9T006`, `2018-01-26`) is for the same motherboard — choose whichever UI you prefer, **always power off and clear CMOS after switching between classic and GUI editions** (different `Setup` layouts: `0x3B6` vs `0x12F`), and never cross-flash onto other X99 motherboard models!
> 2. **Pick `_DEF` for MBR/Legacy GPUs**; only use sweet-spot `I9TGUIZH_8M.bin` on confirmed GPT/UEFI + GOP GPUs.
> 3. **Enable ReBAR**: After flashing sweet-spot and clearing CMOS, run **`ReBarState.exe`** as administrator in Windows, enter **`32`**, press Enter, and reboot.
> 4. **Avoid Garbled Chinese BIOS Text**: Never enable `Above 4G Decoding` while `CSM Video = Legacy`; clear CMOS to recover if garbled.
> 5. **VRM Safety (v5.6)**: Sweet-spot uses `PL1 Ovrd=Enabled`, `1.2x/1.4x` factory TDP, `Tau=56s`, `Core -30 mV / CLR -20 mV / SA 0 mV`, `C0/C1`; `_DEF` keeps stock `IntelSetup` defaults (`0 mV`; note that stock `OFF_PL1_EN (0x13B7) = 1`, `PL1_VAL = 0`, `Tau = 0`, so `v5.6` still runs `1.2x/1.4x TDP` and leaves `Tau` at hardware/BIOS default instead of forcing `1s`). Disable `PL1 Ovrd` or cap watts on boards with weak VRM cooling.

1. Extract to a short ASCII path (e.g., `C:\I9TGUI\`), run **`一键刷写BIOS.bat`** as administrator, pick by filename, confirm board ID (`Y`), and wait for backup + BIOS-region write + readback verify.
2. Power off and clear CMOS (or `F3` Load Optimized Defaults → `F4` Save). Keep `Offset Prefix = [-]` when tuning undervolts.
3. E5 v3 users: if all-core turbo is not active yet in CPU-Z/HWiNFO, run `微码开关工具.bat` (`Y` to bypass, `R` to restore). Sweet-spot UEFI/GPT users: run `ReBarState.exe` (`32`).

---

## Files & Checksums

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`I9TGUIZH_8M.bin`** | `8,388,608` | Sweet-spot 8 MB BIOS region (Windows `-bios` default) | `8B8F6D98C9E85710E921BF3B07CBD33A` | `1D17DD059B7DD5CEBA62A166832942180A7AE9DF640F921FB506A06B36380D03` |
| **`I9TGUIZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8 MB BIOS region (Legacy GPU / MBR) | `0BE99B28770AAB7F58A743A3DD649143` | `3C400699CAF6C8B676BC2740B80C5FBD7D2BE55F164B39F5D88D227110E55593` |
| **`I9TGUIZH.ROM`** | `16,777,216` | Sweet-spot 16 MB full image (incl. stock first 8 MB) | `2847FF6CCFE8542FE6F90B631FC781EC` | `7F7B2151FEC76421286CA1E260EF7789EC85E7A23C04C5C019DF48F12C0EF829` |
| **`I9TGUIZH_DEF.ROM`** | `16,777,216` | Stock-default 16 MB full image (incl. stock first 8 MB) | `E1EF5B4FBEDF2BE9819445674801D346` | `F6BF70F928266798B15F923C57AD115BEC588DF29FA49C5501E3085377C2CFAE` |
| [`原厂底包/PASNX99I9T_V1.3_GUI.rom`](原厂底包/PASNX99I9T_V1.3_GUI.rom) | `16,777,216` | Stock 16 MB base (`$FID = X99104`, `2018-10-11`) | `FE8A8CB1790D37C477C2A2D9D9793E37` | `383AE89F931AD1125353223B74C9671F4E240F88703C42210B49B1E2B3BAFE49` |
