# Koenao / MACHINIST X99Z V102 (`C612RD25` Revision) — SnowMod-X99BIOS Modded Bilingual Chinese BIOS (`SnowMod-X99Z25-v5.6`)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X99Z25ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X99Z25ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Related Docs**: [中文说明](README.md)

> [!WARNING]
> **⚠️ Untested on real hardware**: Static build, `UEFIExtract`, LZMA round-trip, 4-store defaults, and checksum verification have passed. Always back up your stock BIOS and keep an SPI programmer ready before flashing.
>
> **PCH evidence & cross-flash warning**: Despite the `C612` label in the filename (`X99ZV102奶昔版C612RD25.ROM`, `$FID = C612RD25`, SMBIOS `MACHINIST / X99Z V102 / iEngineer / C612RD25 / 07/14/2023`), the first 8 MB IFD/ME proves it uses a **non-C612 8-series desktop PCH (`ME 9.1.37.1002`, `PCHSTRP0 = 0x8020D783`)**. Its lower 8 MB differs by **`45,440` bytes** from the older [`Koenao-X99Z-V102`](../Koenao-X99Z-V102/README_EN.md) (`C612RD24R.BIN` / `$FID = C612RD23` / `2020-11-02`) — **never cross-flash between batches**!

## Stock Baseline
- **Motherboard**: Koenao / MACHINIST X99Z V102 (`C612RD25` revision, `iEngineer`)
- **`$FID` / BIOS Date**: `C612RD25` / `2023-07-14`
- **PCH / `PCHSTRP0`**: **Non-C612 8-series PCH** (`ME 9.1.37.1002`, `PCHSTRP0 = 0x8020D783`; not genuine C612 SPS)
- **Super-I/O**: `NCT5532D`
- **`IntelSetup` / `Setup`**: `0x17CB` / `FV0=0x72` (nested `9221315B = 0x80`, synced independently)
- **ReBAR**: Removed legacy `ReBarDxe` (`A8EE1777-A4F5-4345-9DA4-13742084D31E`, cleanly removed and absorbed into the repacked `PAD`) and transplanted native `PciBus` (`69,440 B`) from [`Koenao-X99Z-V102`](../Koenao-X99Z-V102/README_EN.md) (100% same-source stock `68,704 B` `d5d6c8a7`), linked to **`Above 4G Decoding` (`Setup[0x3A]`)**
- **S3 Sleep**: Enabled in Sweet-Spot (`ACPI Sleep State = S3`) with `A134S3Pei v5.6`
- **Splash Logo**: Custom static `brand_logo.bmp` (`1200×900` 8bpp, `7BB28B99`, MD5 `59507b568517b6e677728fc02dfcd5db`)
- **Archived Stock**: [`原厂底包/C612RD25.ROM`](原厂底包/C612RD25.ROM) (16 MB)

## Key Features
- Removed `0x306F2 (rev 0x49)` microcode while keeping `0x306F0`, `0x306F1`, `0x406F0`, and E5 v4 `0x406F1 (0xB000040)`; pinned `MPDT` at `ffs_end - 0x10` and updated `FIT`; rebuilt clean single-`StdDefaults` `FV[0]` removing dirty NVAR tails
- Injected `A134C001 v5.6` dynamic all-core turbo & 3-rail undervolt (Sweet-Spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd = Enabled / Auto`, `PL1 Tau = 56s`, `C0/C1`), 3-site `PpmInitialize` patch, and `A134S3Pei v5.6`
- Unlocked `Platform` hidden menus (`OverClocking Feature 0x03F0`, `Page Policy 0x007D`, `Memory Training 0x007E`, `XE Ratio Limit 0x0381`, `PP0_CURT_CFG_CTRL_MSR 0x03A3`; `Form 0x0081` already open in stock)
- Full 4-store default sync (`FV0 StdDefaults`, `9221315B`, `$SPF`, `Setup/Platform IFR`) plus stock-default `*_DEF` companion edition
- Bilingual localization with `SimSun 16px` font (`904` glyphs, `0` missing, `0` blacklist hits), `AMITSE` banners, `SnowModBrandDxe v5.6`, and custom `brand_logo.bmp`

> [!CAUTION]
> **⚡ v5.6 Power & Thermal Warning**: Sweet-Spot enables `PL1 Ovrd` (`1.2x/1.4x` fused TDP Auto), `PL1 Tau = 56s`, and `Core -30 mV / CLR -20 mV / SA 0 mV`. Use `_DEF` or revert `PL1 Tau = 1s` on boards with weak VRM cooling.

## Checksums

| Filename | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `原厂底包/C612RD25.ROM` | Reference base 16MB (`C612RD25`) | `16,777,216` | `796BEADDA4430C5F8FC50405F3426A2B` | `01FED5CB74FADFA5C20A184833DDA41B1CCDEA77D03155E75FE11035BA188177` |
| `X99Z25ZH.ROM` | Sweet-Spot 16MB full ROM (programmer) | `16,777,216` | `01A4DFBE6C76C1BD6C1E4B7C77E04288` | `489210FF685234FB3041B027C5CC81D8E27337574D5DCD82FACBCBF72C2F4D47` |
| `X99Z25ZH_8M.bin` | Sweet-Spot 8MB BIOS region (Windows/DOS) | `8,388,608` | `216B7A91C7CB79274C7DC2CED10FCC99` | `ECBA718882B6A12774AE86F61D27B73674F3D67753F5A4C6C4DB62152169E691` |
| `X99Z25ZH_DEF.ROM` | Stock-default companion 16MB | `16,777,216` | `AB0014329C753A53EF4F8325ACBE8BC1` | `9515776421352B7CEAA76E9D15DD8BF08BF272719CC113DB03D08F8786F07188` |
| `X99Z25ZH_DEF_8M.bin` | Stock-default companion 8MB | `8,388,608` | `909B651745DBB38139AA70243CD1BA1E` | `C079E755ED7EFBD13069CE24CAD53684BBB2331ACEE3F9EE5B0EBA1F0B3550AD` |

> **Garbled-text notice**: When using `*_DEF` or with CSM enabled, set `Video OpROM = UEFI`, reboot, and disable `CSM Support` before enabling `Above 4G Decoding`.
