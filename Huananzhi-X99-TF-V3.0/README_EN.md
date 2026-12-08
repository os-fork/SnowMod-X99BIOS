# HUANANZHI X99-TF V3.0 JX — Dynamic All-Core Turbo + Bilingual UI + IA/CLR Undervolt + ReBAR

> 中文说明: [README.md](README.md)

Custom BIOS kit based on the official `TFV30JX.bin` (X99-TF V3.0 JX, 2022-09-16).  
Integrates a **menu-driven Haswell-EP (`0x306F2`) All-Core Turbo engine**, **Chinese/English bilingual setup UI**, **independent IA & CLR negative voltage offsets**, **Resizable BAR**, and a **Windows 11 24H2/25H2 Microsoft-signed microcode bypass toggle**.

> **Flashing a modified BIOS carries risk.** Always verify your board model (`X99-TF V3.0 JX`, 16 MB SPI flash) and keep a full 16 MB backup.  
> **Community Feedback**: Bilibili commenters reported that **HUANANZHI X99-8M** works normally with this BIOS (cross-flashing carries extra risk — always back up your stock SPI flash first and consider flashing the 8 MB BIOS region only).


> **Stock-Defaults Variant (`TFZH_DEF_8M.bin` / `TFZH_DEF.ROM`)**: Keeps 100% of modded features (bilingual UI + SimSun 16px font, `A134C001` turbo/undervolt, `0x306F2` microcode cleanup, native ReBAR, hidden menu unlocks) while **restoring all 4 default storages to stock `bak/` defaults** (CSM Enabled, Above 4G/ReBAR Disabled, etc.). Use this if an older GPU without UEFI GOP fails to display with CSM disabled. Both Windows and DOS flash scripts offer interactive variant selection.
>
> **Optional `v5` Experimental Variant (`TFZH_V5_8M.bin` / `TFZH_V5.ROM`, ⚠️ untested on real hardware)**: Upgrades `A134C001` to **v5** (3-rail IA / CLR / SA `[-]` negative offset `5–110 mV` + IFR PL1/PL2 & PCU CSR `0x0A0040E8/EC` sync, keeping unmodified stock `PpmInitialize`). The hardware-verified classic `TFZH*` remains the default choice.

---

## Real-Hardware Screenshots

![Main Menu](screenshots/01-main-menu.jpg)
*Main Menu: BIOS info, 131072 MB memory, and bilingual UI with `[System Language]` English reference pinned at top-right*

| | |
| :---: | :---: |
| ![Advanced Menu](screenshots/02-advanced-menu.jpg)<br>**Advanced Menu**: ACPI, NCT5532D Super I/O, PCI Subsystem, CSM, and NVMe menus | ![Intel Platform Setup](screenshots/03-intel-platform-setup.jpg)<br>**Intel Platform Setup (`IntelRCSetup`)**: Processor, Power Management, and OverClocking entry |
| ![Core Max OC Ratio](screenshots/04-core-max-oc-ratio.jpg)<br>**Core Max OC Ratio**: `[Core Max OC Ratio]` with `[本固件]` auto full-turbo / manual cap notes | ![Core Voltage Offset](screenshots/05-core-voltage-offset.jpg)<br>**Core Voltage Offset**: Independent IA undervolt (`-65 mV` shown) with range and step notes |
| ![PCI Subsystem Settings](screenshots/06-pci-above-4g-rebar.jpg)<br>**PCI Subsystem Settings**: `Above 4G Decoding` enabled by default for large VRAM and ReBAR | ![CSM Configuration](screenshots/07-csm-boot-option-filter.jpg)<br>**CSM Configuration**: Bilingual popup menu and `[Boot option filter]` help with zero missing glyphs |

---

## 1. Key Features & Architecture

- **Terminology-Refined Bilingual UI & Full Proofread Help**: Built directly from stock `TFV30JX.bin` English strings. Left-pane menus use concise, hardware-accurate Chinese (clearly distinguishing `CLR/Ring` from `Uncore`, renaming `IntelRCSetup` to `Intel 平台设置`, and keeping standard acronyms clean without wrapping). Right-pane `Item Help` pins `[Original English Name]` on line 1 for instant cross-reference, provides proofread Chinese descriptions across all menus, and adds `[本固件]` runtime notes on key turbo/undervolt/power/C-state items. Includes a complete `SimSun 16px` 1bpp `AMITSE` `SimpleFont` (`958` glyphs total, **0 missing glyphs**).
- **BIOS-region surgical patch**: Flash Descriptor, ME (`0x000000..0x800000`), and PEI/microcode volume FV3 (`0xDA0000..0x1000000`) remain byte-for-byte identical to stock `TFV30JX.bin` (which natively omits `0x306F2` microcode so POST runs with `MSR 0x8B == 0`).
- **Upgraded `A134C001` Menu-Driven Engine**:
  - **Master Switch**: Controlled by `OverClocking Feature` (`0x161E`, now `Enabled` by default). Setting it to `Disabled` bypasses all voltage and turbo writes.
  - **Independent IA & CLR Undervolt**: Reads `Core Voltage Offset` (`0x1644/0x1646`) and `CLR Voltage Offset` (`0x167F/0x1681`), writing `MSR 0x150` Plane 0 (`0x80000011`) and Plane 2 (`0x80000211`) independently (`20–110 mV`, `5 mV` steps, negative prefix only; `0 mV` by default).
  - **SDM-Compliant CPU Guard**: Executes `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)`. Turbo/power MSRs are written **only** when `CPUID == 0x306F2` and `MSR 0x8B == 0` (Broadwell-EP v4 CPUs automatically skip turbo unlock while retaining voltage offset support).
  - **Menu-Linked Core & Ring Ratios**: Automatically detects hardware fuse max ratios (`38x` core / `30x` ring on E5-2696 v3). When `Core Max OC Ratio` (`0x1640`) or `CLR Max OC Ratio` (`0x167B`) is `0` (default), full max turbo is applied across all cores (`MSR 0x1AD..0x1AF`) and ring (`MSR 0x620`, preserving dynamic `CLR Min Ratio` `0x17A7 = 12x`); setting an explicit ratio in BIOS caps it cleanly without reflashing.
  - **Smart Power Limit Unlock (`MSR 0x610`)**: Raises stock `145W` TDP limits to a VRM-safe `PL1 = 220W / PL2 = 250W` when unlocked, while respecting higher user-configured RAPL values or explicit `Turbo Pwr Limit Lock`, then sets `MSR 0x194` bit 20 (`OC_LOCK`).
- **Out-of-the-Box Defaults** (synced across FV0 NVAR, `9221315B`, `FE612B72` SPF, and `ABBCE13D` IFR):
  - `OverClocking Feature = Enabled` (with `0 mV` default voltage offsets)
  - `Overclocking Lock = Disable` (`0x13DC = 1`)
  - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C6 report = Disable` (`0x006E = 0`)
  - `CSM Support = Disabled` & `Above 4G Decoding = Enabled`
  - `ACPI Sleep State (S3) = Disabled` (matches stock to prevent S3 resume MSR loss)
- **Windows 11 24H2/25H2 Safe Microcode Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**:
  - Replaces `mcupdate_GenuineIntel.dll` **in-place** with the Microsoft-signed `mcupdate_AuthenticAMD.dll` stub (while backing up the original to both `System32` and `bak\` and restoring `TrustedInstaller` ACLs), preventing the Win11 24H2/25H2 boot-loop/BSOD caused by deleting or renaming `mcupdate_GenuineIntel.dll`.

---

## 2. Checksums

| File | Size (Bytes) | MD5 |
|---|---:|---|
| **`TFZH.ROM`** | 16,777,216 | `bfda87ca88a8f2bfe22ef8b454990b5b` |
| **`TFZH_DEF.ROM`** | 16,777,216 | `b122e94da151dda88cccb36138896625` |
| **`TFZH_8M.bin`** | 8,388,608 | `41538dc7688430985ce194a15798979b` |
| **`TFZH_DEF_8M.bin`** | 8,388,608 | `414330df1fd92a5550525612ff50ff86` |
| **`TFZH_V5.ROM`** | 16,777,216 | `778fb330fc6521f78b9963f69a43149f` |
| **`TFZH_V5_8M.bin`** | 8,388,608 | `3622b780a8fec433f8d752ad30687863` |
| `bak/TFV30JX.bin` | 16,777,216 | `e874c4531a47c5202b715ea670d763e2` |
| `bak/TFV30JX_ZH-BILINGUAL-TURBO-VOLT-CLR-REBAR-CSMOFF-4GON-C2-C6OFF.rom` | 16,777,216 | `20a7af3eff4775b64788c8e448e4d8a0` |

- `TFZH.ROM` SHA-256: `caa5645263f59b6719a0e71a2b379bf6c8bf5e7763656d7bffab67dd3cfe71c9`
- `TFZH_8M.bin` SHA-256: `fe3958f0aab7b977b05c35952c0d8016bebbfff7f348b67c647011c30ceca3d0`
- `TFZH_DEF_8M.bin` SHA-256: `9bc4dab23f2e1a19c7e2e3db4c64ca9e756ddf20496e9fd8bed8322e14567166`
- `TFZH_DEF.ROM` SHA-256: `7a12a60b462d047b577bee9254fed49a42d6400cdd1e8496895cf618026722c7`
- `TFZH_V5.ROM` SHA-256: `053101c0a3f5f3c7b0d67e4fba95c200cc68f19c8a6b3cc39722b2ecd57622a4` (⚠️ v5 experimental, untested)
- `TFZH_V5_8M.bin` SHA-256: `948e1f4181fb4712b32ceab0966be12a5e6ff75ee96866ed4b1843dbe36150eb` (⚠️ v5 experimental, untested)

---

## 3. Quick Start

1. **Flash BIOS**: Right-click `FLASH_WINDOWS.bat` → **Run as administrator** (backs up current flash to `BACKUP.BIN`, then flashes `TFZH.ROM`; press `Y` when prompted).
2. **Clear CMOS / Load Defaults**: Clear CMOS (or run **Load Optimized Defaults** in BIOS) so the new defaults (`OverClocking Feature = Enabled`, `Package C State limit = C2 state`, `CPU C6 report = Disable`, `CSM = Disabled`, `Above 4G = Enabled`) apply automatically, and optionally set negative IA/CLR voltage offsets (e.g. IA `-50 ~ -65 mV`, CLR `-35 ~ -45 mV`, `CLR Max OC Ratio = 28/29`).
3. **Enable Windows Microcode Bypass & ReBAR**:
   - In Windows, run **`WIN11_MCUPDATE_TOGGLE.bat`** and press `Y` (never manually delete `mcupdate_GenuineIntel.dll` on Win11 24H2/25H2).
   - If CMOS was cleared, run **`ReBarState.exe`** as administrator and enter **`32`**.
   - **Reboot** to enjoy full all-core turbo, independent undervolt, and Resizable BAR.
