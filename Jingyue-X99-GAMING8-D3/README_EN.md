# JGINYUE X99 GAMING8 D3 — SnowMod-X99BIOS Bilingual Modded BIOS (`SnowMod-GM8D3-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `GM8D3ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `GM8D3ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ Untested on hardware**: This firmware passed static FV/FFS checksum, LZMA stream, `UEFIExtract` (0 warnings), and localization/font verification. Always back up your stock BIOS before flashing and keep an SPI programmer ready.
>
> **Compatibility redline**: Confirm your board is `JGINYUE X99 GAMING8 D3` (DDR3, Desktop 8-series PCH, `ME 9.1.37.1002`, `PCHSTRP0=0x0020D783`, `$FID=KLX99107`, `2019-08-28`, `NCT5532D`, 16MB SPI). Do NOT cross-flash with Jginyue `GAMING9`/`X99M`/`TITANIUM`/`8D3`/`9D3` or Koenao `KLX99109`/`KLX99115`/`KLX99117`!

## Stock Baseline
- **Model**: JGINYUE X99 GAMING8 D3
- **Memory**: `DDR3`
- **`$FID` / BIOS Date**: `KLX99107` / `2019-08-28`
- **PCH / `PCHSTRP0` / ME**: Desktop 8-series PCH (`PCHSTRP0=0x0020D783`, `ME 9.1.37.1002`)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CA` / `0x4E`
- **ReBAR**: Native `PciBus` ReBAR ported from `Koenao-ZX-X99D3-V1.2` (`KLX99109`), relocated to `Setup=0x4E` and bound to `Above 4G Decoding` offset `0x17`
- **S3 Sleep**: Stock `Setup` IFR only exposes `Suspend Disabled` (no S3 option); kept at default `0`
- **Archived Stock ROM**: `原厂底包/X99 GAMING8 D3.bin` (`16,777,216` B) — MD5 `1A39BDF94680541E7B0EA4B169DE9F9C` / SHA-256 `B6E2F44E04DBBCFABEAD61091B6028184B3D370172DB569DEC00CB4294C4A768`

## Key Features
- Removed `0x306F2:0x43` microcode from `FV[3]` `17088572` while keeping `0x306F0:0xFFFF0017`, `0x306F1:0x14`, `0x406F0:0x14`, and E5 v4 `0x406F1:0xB000036` (`MPDT` pinned at `ffs_end - 0x10`, `FIT[5]` cleared)
- Injected `A134C001` v5.6 (`Gm8d3A134Dg`, `IntelSetup=0x17CA`) with `ocBins==7` unlocked ratio handling, `SmOcSnap` 56B snapshot, `MSR 0x601` PP0 current limit, `<=1000 mV` guard, and 3-site `PpmInitialize` patch
- Native `PciBus` ReBAR ported from `KLX99109` (`Setup=0x4E`, `Above 4G=0x17`); active right after Clear CMOS (**no `ReBarState.exe` needed**)
- Unlocked hidden `Platform` IFR menus (`Page Policy`, `Memory Training`, `XE Ratio Limit`, `OverClocking Feature`), expanded `.rsrc`/shifted `.reloc` to insert `Form 0x0081` (`Memory Timings & Voltage Override`) and synced `$SPF` (2,111 `ControlPtr`s, `IfrInfo` `206992->207007`, `CONTROL_INFO`, `PageParentID`); aligned `GraphicsConsole` & `CsmVideo` Mode 0 to `800×600`
- Four-store sweet-spot defaults: `Above 4G = Enabled`, `CSM = Disabled`, `Storage/Video/Other PCI OpROM = UEFI`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled` (inverted `RAW=1`), `Package C State = C0/C1`, `C3/C6 = Disabled`, `PL1 Ovrd = Enabled`, `PL1 Tau = 56s`, `Core -30 mV`, `CLR -20 mV`, `SA 0 mV`, `PCH DMI ASPM = Disabled`, `L1 Substates = Disabled`, `MemTest = Disabled`; companion `*_DEF` keeps stock defaults for legacy/non-GOP GPUs
- Three-layer branding (`SnowMod-GM8D3-v5.6` in `AMITSE`, `SnowModBrandDxe` `5A90D301`, `SnowModGopLogoDxe` `5A90D302`) and bilingual Chinese localization (`SimSun 16px`, 903 glyphs, 0 missing glyphs, 0 blacklist hits)

> [!CAUTION]
> **⚡ v5.5 Power & Thermal Warning**: Sweet-spot defaults enable `PL1 Ovrd` (`1.2x/1.4x` factory TDP), `PL1 Tau = 56s`, `Core -30 mV / CLR -20 mV / SA 0 mV`, and `C0/C1`; `*_DEF` keeps stock conservative defaults (`0 mV`, `1.0x/1.2x TDP`, `Tau = 1s`). Use `Tau = 1s` or `_DEF` on boards with weak VRM cooling.

## Images & Checksums

| Filename | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM8D3ZH.ROM` | Sweet-spot 16MB full ROM (programmer) | `16,777,216` | `55BC2D9219C913921FA01527B9D3F1CA` | `64C0E25F061DA09CE6FDB406877F533E38127BF39EA578390F07426A464DADFC` |
| `GM8D3ZH_8M.bin` | Sweet-spot 8MB BIOS region (Windows/DOS) | `8,388,608` | `5C0061210AE8C7F352D9D5F696B4BCC9` | `979CB61945C7D5F7CD552674C1E7D68394F699543A476B0F44513627D42701A5` |
| `GM8D3ZH_DEF.ROM` | Stock-defaults companion 16MB | `16,777,216` | `FA90A667E828818EBC57CE8CA2D92286` | `38A5856065891F77C7392EE3160A2B47A8FC73E84798DB3A8A8642B5F97CF041` |
| `GM8D3ZH_DEF_8M.bin` | Stock-defaults companion 8MB | `8,388,608` | `7FDD6A9FEF180E20AF7C174EE0E7DEA3` | `84681479641B10C18D37C53E27D496596F466EB0290EFE3C2470574E4A004665` |

> **Anti-garble note**: When using `*_DEF` or with CSM enabled, set `CSM -> Video` to `UEFI`, save & reboot, and disable `CSM Support` before enabling `Above 4G Decoding` to avoid garbled Chinese UI.
