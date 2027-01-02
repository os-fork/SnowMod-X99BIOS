# HUANANZHI X99-AD4 V2.0 / V2.2 — SnowMod-X99BIOS Modded Bilingual Chinese BIOS (`SnowMod-AD4V20-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `AD4V20ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `AD4V20ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ Untested on real hardware**: Static build, `UEFIExtract`, LZMA round-trip, disassembly relocation, 4-store defaults, and checksum verification have passed. Always back up your stock BIOS and keep an SPI programmer ready before flashing.
>
> **Compatibility red line**: Built from official HUANANZHI [`X99-AD422-12-8.rar`](https://huananzhi.com/attach/Drive/X99-AD4Drive/X99-AD422-12-8.rar) (`AD4V22.bin`, SMBIOS `HUANANZHI / X99-AD4 / V2.2 / HNZ-202212082022 / 12/08/2022`, `$FID = X9AD4008`, genuine C612 server PCH `SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`, `ALC897`, `NCT5532D`, DDR4, 16MB SPI). Never cross-flash with V2.3 (`X9AD4010`, see [`Huananzhi-X99-AD4-V2.3/`](../Huananzhi-X99-AD4-V2.3/README_EN.md)) or DDR3 `X99-AD3` / `AD3 V3.0 (X9AD3010)`!

## Stock Baseline
- **Motherboard**: HUANANZHI X99-AD4 V2.0 / V2.2 (`ALC897` Graphic Logo)
- **Memory**: `DDR4`
- **`$FID` / BIOS Date**: `X9AD4008` / `2022-12-08`
- **PCH / `PCHSTRP0`**: Genuine C612 server PCH (`SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `0x7D`
- **ReBAR**: Transplanted native `PciBus` (`69,312 B`) from [`Huananzhi-X99-AD4-V2.3`](../Huananzhi-X99-AD4-V2.3/README_EN.md), relocated via Capstone disassembly (`Setup` buffer `0x7E → 0x7D`, `IntelSetup` buffer `0x17EC → 0x17CB`, 33 `Setup` displacements), linked directly to **`Above 4G Decoding` (`Setup[0x48]`)** (no `ReBarState.exe`, no standalone toggle by design)
- **S3 Sleep**: Enabled in Sweet-Spot (`ACPI Sleep State = S3`) with `A134S3Pei v5.6`
- **Splash Logo**: Custom static `brand_logo.bmp` (`1200×900` 8bpp, `7BB28B99`, MD5 `59507b568517b6e677728fc02dfcd5db`)
- **Archived Stock**: [`原厂底包/AD4V22.bin`](原厂底包/AD4V22.bin) (16 MB)

## Key Features
- Removed `0x306F2 (rev 0x3D)` microcode while keeping `0x306F1 (0x80000013)`, `0x406F0`, and E5 v4 `0x406F1 (0xB000038)`; pinned `MPDT` at `ffs_end - 0x10` and updated `FIT`
- Injected `A134C001 v5.6` dynamic all-core turbo & 3-rail undervolt (Sweet-Spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd = Enabled / Auto`, `PL1 Tau = 56s`, `C0/C1`), 3-site `PpmInitialize` patch, and `A134S3Pei v5.6`
- Unlocked `Platform` hidden menus (`OverClocking Feature 0x03F0`, `Page Policy 0x007D`, `Memory Training 0x007E`, `XE Ratio Limit 0x0381`, `PP0_CURT_CFG_CTRL_MSR 0x03A3`), inserted `Form 0x0081` Memory Timings & Voltage Override entry with full `$SPF` sync
- Full 4-store default sync (`FV0 StdDefaults`, `9221315B`, `$SPF`, `Setup/Platform IFR`) plus stock-default `*_DEF` companion edition
- Bilingual localization with `SimSun 16px` font (`922` glyphs, `0` missing, `0` blacklist hits), `AMITSE` banners, `SnowModBrandDxe v5.6`, and custom `brand_logo.bmp`

> [!CAUTION]
> **⚡ v5.6 Power & Thermal Warning**: Sweet-Spot enables `PL1 Ovrd` (`1.2x/1.4x` fused TDP Auto), `PL1 Tau = 56s`, and `Core -30 mV / CLR -20 mV / SA 0 mV`. Use `_DEF` or revert `PL1 Tau = 1s` on boards with weak VRM cooling.

## Checksums

| Filename | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `原厂底包/AD4V22.bin` | Stock reference 16MB | `16,777,216` | `F5D6FD173882CA8C9E21EEF328D218A8` | `6B1DAC0A3B1879977E692FE2ABF55583266774FF5F99C73BE88EA273E8001EE8` |
| `AD4V20ZH.ROM` | Sweet-Spot 16MB full ROM (programmer) | `16,777,216` | `35511A106F8295DE6D799479E20E18B5` | `9C545B699CB43D513B6CC3DFA1F3EAF597D06D3A5616B75B7F4369E72A2B040B` |
| `AD4V20ZH_8M.bin` | Sweet-Spot 8MB BIOS region (Windows/DOS) | `8,388,608` | `ECAC5F469D3402F9A6E60867E5904669` | `C5DA27F58D5BFD6D2A600A4B601D33785721C0BE164B712BC64DEB04C768E7CA` |
| `AD4V20ZH_DEF.ROM` | Stock-default companion 16MB | `16,777,216` | `D5CAC0CF1535FB7BBF349CA650BDB9EC` | `707CAC45483EC4386C4DC4464FB37343C69EE2032223F4A5F96AA0A4D5E54722` |
| `AD4V20ZH_DEF_8M.bin` | Stock-default companion 8MB | `8,388,608` | `666432A88BED937B343F513669E4655B` | `78AA3B9F2B71AD0AB723C763FAEA6FBADEBE9F798CFBCD5580526F8E276FB675` |

> **Garbled-text notice**: When using `*_DEF` or with CSM enabled, set `Video OpROM = UEFI`, reboot, and disable `CSM Support` before enabling `Above 4G Decoding`.
