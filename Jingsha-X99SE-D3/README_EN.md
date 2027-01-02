# JINGSHA X99SE_D3 V1.0 (`X94TP001` / ME `9.1.40.1000`, Custom BIOS)

> `兼容性体检.bat` checks hardware read-only without running FPT. Review it and press C to copy. Share only the compatibility JSON, never raw logs or backups.

> **Windows kit v6.5** — Run `一键刷写BIOS.bat` and rely on `board.json` and filenames rather than menu numbers. `B` backs up only, `R` restores a local backup, `I` shows info. Keep `本机备份/` and `日志/` (legacy `备份/` is still recognized). `A → B` takes a full backup; `A → E` extracts the BIOS region from a registered ROM.

### Version Selection (MBR Drives MUST Use `_DEF`)

| Variant | File | Default Preset | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `JSSED3ZH_DEF_8M.bin` | All mods kept; CSM On, 4G/ReBAR Off, `0 mV` | **Required for MBR (Legacy boot) drives!** Older GPUs (e.g., `R9 390` without ReBAR support), mining/no-GOP cards, or unknown partition/GPU compatibility |
| **Sweet-Spot Defaults** | `JSSED3ZH_8M.bin` | CSM Off, 4G/ReBAR On, `-30/-20 mV`, `56s`, `C0/C1` | **Only for**: confirmed **GPT (UEFI boot) drives** + UEFI/GOP GPUs compatible with Above 4G / ReBAR |

> **Target Board**: JINGSHA `X99SE_D3 V1.0` (PCB silkscreen `X99SE` / `2 Channels DDR3` / `LGA2011`, single-socket LGA2011-3 dual-channel 4-DIMM DDR3 mATX, non-C612 8-series PCH **`ME 9.1.40.1000`**, `PCHSTRP0 = 0x0020D483`, `NCT5532D`, `$FID = X94TP001`, SMBIOS `JIKE / X99SE_D3 / V1.0`, `10/08/2026`, 16 MB SPI Flash) ｜ **Status**: ⚠️ Untested (feedback welcome in [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89)!)
> **Quick Links**: [📥 Download Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip) · [📄 Stock ROM](原厂底包/YBIOS.rom) ｜ [中文说明](README.md)

Built from the stock dump [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) submitted in [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) (`16,777,216 B`, `$FID = X94TP001`, SMBIOS `JIKE / X99SE_D3 / V1.0 / JIKE-202610082026`, non-C612 `ME 9.1.40.1000`). Preserves the stock first 8 MB IFD/ME, static SMBIOS/DMI (`DAF4BF89`), and stock native Resizable BAR `PciBus`; powered by **`SnowMod v5.6`**.

---

## ⚠️ Pre-Flash Warnings (4 Red Lines)

> [!CAUTION]
> 1. **Do NOT cross-flash with `Huananzhi-X99-4MT-PLUS-V1.0` (`X94TP001`)**: Although both share `$FID = X94TP001`, their first 8 MB PCH/ME regions are completely different — this board uses a **non-C612 8-series PCH (`ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`)**, whereas `4MT PLUS` uses genuine C612 (`SPS 3.1.3.72`). Also never cross-flash with JINGSHA [`X99-8D3`](../Jingsha-X99-8D3/) (`KLX99017`), [`X99 V1.0`](../Jingsha-X99-V1.0/) (`KLX99018`), or [`X99-D8I-PLUS`](../Jingsha-X99-D8I-PLUS/) (`X99-D007`).
> 2. **Pick the right variant**: Use `JSSED3ZH_DEF_8M.bin` for MBR drives or legacy/no-GOP GPUs.
> 3. **Flash only the 8 MB BIOS region in Windows**: Extract to a short ASCII path (e.g., `C:\JSSED3\`) and run `一键刷写BIOS.bat` as Administrator.
> 4. **Prevent garbled BIOS screens**: When CSM is enabled (`_DEF`), **never enable `Above 4G Decoding` while `Video OpROM = Legacy`**. Switch `Video` to `UEFI` → save & reboot (`F4`) → disable `CSM` → then enable `Above 4G` / `ReBAR`. Clear CMOS to recover if garbled.

---

## Quick Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| **Loops back into BIOS after flashing sweet-spot** | OS drive uses **MBR (Legacy boot)**; CSM is disabled by default | Flash **`JSSED3ZH_DEF_8M.bin`**, or disable `Above 4G`/`ReBAR`, enable `CSM`, and set `Storage = Legacy` (`Video = UEFI`) |
| **Legacy GPU (e.g., `R9 390`) stuck at `640×480` / grayscale** | GPU driver fails with ReBAR / Above 4G enabled | Flash **`JSSED3ZH_DEF_8M.bin`**; check `Win + Ctrl + C` if grayscale filter is active |
| **Black screen / stuck POST code** | No UEFI GOP, display handshake, or wrong board flashed | **Do NOT re-flash from Windows**; use a **hardware programmer** to write full 16 MB `JSSED3ZH_DEF.ROM` or your `本机备份/` backup, then clear CMOS |
| **Windows boots fine, BIOS Setup is garbled** | `Above 4G` enabled with `CSM = Enabled` and `Video = Legacy` | Power off and clear CMOS; switch `Video = UEFI`, reboot, and disable CSM before enabling 4G |

---

## 🔧 Technical Summary & Checksums

- **Stock Base**: `原厂底包/YBIOS.rom` (`16,777,216 B`, `$FID = X94TP001`, SMBIOS `JIKE / X99SE_D3 / V1.0` `10/08/2026`, non-C612 `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`, `NCT5532D`, `Setup = 0x7E`, `IntelSetup = 0x17EC`, stock `GraphicsConsole`/`CsmVideo` already `800×600`).
- **Microcode / FIT / MPDT**: Normalized `FV[2]` empty microcode `PAD@0x320FA0` GUID to all `0xFF`; removed `0x000306F2 (rev 0x3D)` from `FV[3]` while keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x14)`, and E5 v4 `0x0406F1 (0x0B000038)`. `MPDT` locked at `ffs_end - 0x10`; `FIT[1..3]` updated and `FIT[4]` cleared to `0xFF`.
- **Clean NVRAM**: Rebuilt `FV[0]` with a single clean `StdDefaults` (`0x1AB4 B`, `State=0xF8` + tail GUID) and wiped `FV[1]` to `0xFF`.
- **Drivers & Power Limits**: `A134C001 v5.6` (`Jssed3A134D`, `SmPerfSnap`, `SmPwrSnap v2`, `EndOfDxe`, and SVID cold-boot `CC=0x07` single warm-reset guard) + 3-site patched `PpmInitialize` (`sigA`, 15,040 B) + `A134S3Pei v5.6` (`ACPI Sleep State` stays `0` per stock IFR).
- **Native Stock ReBAR**: Kept stock `PciBus` (`69,376 B`) byte-identical; sweet-spot enables `Setup[0x48]` (`Above 4G`) & `Setup[0x49]` (`Re-Size BAR`), disables `CSM @ Setup[0x75]`, and sets `Storage`/`Video OpROM` to `UEFI` (no `ReBarState.exe` needed).
- **Menu Unlocks & Localization**: Unlocked `0x03F0`, `0x007D`/`0x007E`, `0x0381`, and `0x03A3` (`PP0_CURT_CFG_CTRL_MSR`); `Form 0x0081` is natively present in `$SPF`. Bilingual Chinese + `SimSun 16px` (**`924` glyphs**: `103` narrow + `821` wide, **0 missing**, **0 blacklist hits**).
- **4-Store Default Sync**: All 23 controls synced across `FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including explicit `DefaultId=0/1`), and `Setup`/`Platform` IFR (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `[-]`, `PL1 Ovrd=Enabled / Auto / Tau=56s`, `C0/C1`, C3/C6/ASPM/L1 Substates/MemTest off, `OC Lock` disabled [reverse raw=`1`]); `_DEF` restores stock defaults.
- **Branding**: `AMITSE` top/bottom bars + `SnowModBrandDxe` (`SnowMod-JSSED3-v5.6`, `01/02/2027`, preserving Type 2 `JIKE / X99SE_D3`) + `SnowModGopLogoDxe` (`5A90D302`, stock `7BB28B99` replaced with equal-length `PAD`).

| File | Size (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| **`JSSED3ZH.ROM`** | `16,777,216` | `340aff87d7c2411c8475d71fd35b41a8` | `b6d9db6500626f6233370ae87868b437b91783809da7581a2697e879522453c4` |
| **`JSSED3ZH_8M.bin`** | `8,388,608` | `ac08b0c42cd1b4a23cc9768651c5c920` | `e3151f46799dea9e8e657bbb1389f220253a2f11f47ac077bd0bc4f8f3ee50eb` |
| **`JSSED3ZH_DEF.ROM`** | `16,777,216` | `1c492befca26efd71de7485559a1dec4` | `00ce52ac6a22047ce9cff72d78e4a91a371a9fcdff95edd006934718ecd6db9b` |
| **`JSSED3ZH_DEF_8M.bin`** | `8,388,608` | `20b270d88c3f66c6b115a7e1da919a2b` | `57615941740145203d6d5d23af39843ae80259fd871e3c8b778912869afc222d` |
| [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) | `16,777,216` | `f4cfecc7f4795f49299c65fbcf7859ad` | `ad51fbda887dbb6e306ffbff9f4943059c040b2698ff78227fe8764127e7b5f1` |

## Flashing & Recovery

- **Windows (recommended, 8 MB BIOS region only)**: Extract to a short ASCII path (e.g., `C:\JSSED3\`) and run **`一键刷写BIOS.bat`** as Administrator.
  > Full-chip writes are disabled in Windows by default. Full `.ROM` files are for verified hardware-programmer recovery only.
- **DOS**: Use `X_DOS.bat` or `X_DOS_NOBACKUP.bat` (always include `-bios` if flashing an 8 MB `.bin` manually).
- **Hardware Programmer / Rollback**: Write full 16 MB `JSSED3ZH.ROM` (or `JSSED3ZH_DEF.ROM`) or restore your `本机备份/` / `原厂底包/YBIOS.rom`, then clear CMOS.
