# Supermicro X10DRi (BIOS 3.4a, SnowMod-X99BIOS v5.6 Programmer-Only Build)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X10DRIZH_DEF.ROM` | All modded features kept (`IntelRCSetup` unhidden, dual-socket turbo, `ReBarDxe`); CSM on, 4G off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs, mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X10DRIZH.ROM` | CSM off, 4G on, UEFI-only OpROM, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`, `OC Lock=Disable`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: Supermicro X10DRi (**Dual-Socket** LGA2011-3 DDR4, genuine C612 / `SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`, `$FID = 00728007`, official BIOS `3.4a` `2021-08-16`, 16 MB SPI Flash; derivative SKUs such as `X10DRi-T` / `X10DRi-LN4F` are not covered or validated — do not cross-flash) ｜ **Verification Status**: ✅ **Community-tested** ([Discussion #86](https://github.com/snow930/SnowMod-X99BIOS/discussions/86): dual E5-2699 v3 / 4×8 GB DDR4 / RX580 8 GB; sweet-spot defaults booted successfully and ReBAR was reported enabled. FID, exact image and flashing method were not supplied.) — **SPI Programmer 16 MB full-chip flash ONLY!**
> **Quick Entry**: [中文说明](README.md) ｜ Request: [GitHub Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80)

Customized from the clean official Supermicro [`原厂底包/X10DRI1.816`](原厂底包/X10DRI1.816) image (`3.4a`, `2021-08-16`, MD5 `c2da43e4e4064546f81f21d28cc497e3`). Due to Supermicro X10 FDT/ME update protections, **no `_8M.bin` or Windows `fptw64` flash script is provided**; flash the full 16 MB `.ROM` with an SPI programmer (CH341A / RT809F) after keeping a complete stock backup.

## Highlights

- **Unhidden `IntelRCSetup` & Hidden Menus**: Zeroed `IntelRCSetup` (`EC87D643 / 0x0001`) out of `AMITSE` `gPagesToRemove` (`0x1CE0..0x1CFF`), unlocked `Hide ACPI Settings`, `SMART Settings`, and `PCI Subsystem Settings` in `Setup`, and unlocked `OverClocking Feature`, `Page Policy`, `Memory Training`, `Memory Timings & Voltage Override` (`Form 0x0081`), `XE Ratio Limit`, and `PP0_CURT_CFG_CTRL_MSR` (`Form 0x03A3`) in `Platform`.
- **Dual-Socket `SnowMod v5.6` Stack**: Removed only `0x000306F2 (rev 0x46)` while preserving E5 v4 `0x0406F1 (0xB00003E)`, `MPDT`, and `FIT @ 0xFFDD0000`; injected `A134C001 v5.6` (`0x17CA`, `SmX10A134Dig`), **`SmX10MpAll`** (`425CA10D`, probes AMI `...3D08` MP Services GUID before `ExitPmAuth`), `A134S3Pei v5.6`, and 3-site signature-matched `PpmInitialize` patch (`0x1FAC`/`0x300F`/`0x32DE`, `audit_convergence` label `other`, valid PE CheckSum).
- **Chinese Localization & `SimSun 16px`**: `934` glyphs (`103` narrow + `831` wide), `0` missing glyphs, `0` blacklist hits; stock splash logo (`7BB28B99`) preserved for server BMC/iKVM safety.
- **Resizable BAR**: Stock `PciBus` (`68,800 B`) is kept byte-for-byte intact and `ReBarDxe` (`A8EE1777`) is injected alongside `ReBarState.exe` (run as admin, enter `32`, reboot).

## File & Hash Manifest

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X10DRI1.816` | `16,777,216` B | `c2da43e4e4064546f81f21d28cc497e3` | `0c0673750621ec4ba9bbdbac012bd647b1694b95afa06d555fe90f9fe1194339` |
| `X10DRIZH.ROM` | `16,777,216` B | `39fcde281fab9a3c2e33890f9670f221` | `79410cc3b098869b2beb96467c75ccbbe815b2f8ec268458e38a919f1198de48` |
| `X10DRIZH_DEF.ROM` | `16,777,216` B | `1c438b1052ab20becade67ed1822e104` | `6614479448fc07ecf0203610c7bd8bec284bfa4ef4eab3c9965248dde643a6b0` |
