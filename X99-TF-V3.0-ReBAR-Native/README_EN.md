# HUANANZHI X99-TF V3R (V3.0 Stable Base + Native V6.0 ReBAR + Stability Defaults)

> 中文说明: [README.md](README.md) | Original Proven V3.0: [V3.0/](../V3.0/README_EN.md)  
> **Naming**: this directory `X99-TF-V3.0-ReBAR-Native/` is **`V3R`** (V3 + ReBAR Native); image files are `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`.

> [!IMPORTANT]
> **Scope: port only V6's most useful Native ReBAR, leave everything else alone**  
> The original plan was to build a version on the V6.0 base compatible with legacy V3.0 TF boards, but testing showed far too many pitfalls and a much larger change surface than expected, with poor return on investment, so **that route was dropped**.  
> This build therefore **ports only V6's most useful feature, Native ReBAR**, and keeps the long-term hardware-proven `V3.0` base intact. The goal is **out-of-the-box operation**: after flashing, `Load Optimized Defaults` turns ReBAR on automatically with **no `ReBarState.exe`**, and afterwards you **only adjust voltage offsets as needed** — everything else stays at default.

> [!WARNING]
> **Mind the offset sign: `Offset Prefix` must be `-` (negative); positive values do nothing**  
> `Core Voltage Offset` / `CLR Voltage Offset` are processed as **negative offsets only** (`-20 ~ -110 mV`, `5 mV` steps). Selecting `+` raises no error, but the engine ignores positive values, so **no undervolt is applied at all** — easily mistaken for "the offset is not working".

**`V3R`** builds directly on top of the hardware-proven [V3.0/](../V3.0/README_EN.md) modded BIOS: it keeps V3.0's rock-solid LAN, NVMe, and NCT5532D Super I/O fan/temperature stack completely intact, while transplanting **V6.0's Native Resizable BAR `PciBus` engine** and **PCIe/memory stability defaults**, and removing the external `ReBarDxe` module so **`ReBarState.exe` is no longer needed even after clearing CMOS**.

> [!CAUTION]
> **Flashing Risk: Strictly for `HUANANZHI X99-TF V3.0` (16 MB SPI Flash) ONLY — Do NOT cross-flash onto `V6.0` hardware or other models**
> - **Verify PCB Revision**: Confirm your motherboard PCB silkscreen is `X99-TF V3.0` (based on `TFV30JX`). Flashing even the 8 MB `-bios` region onto a newer `V6.0` board or a different X99 model can cause LAN/sensor loss or a no-POST brick due to VRM PWM, clock generator, or IFD layout differences.
> - **Clear CMOS After Cross-Version Flashing**: If upgrading from an older modded BIOS (especially legacy builds with external `ReBarDxe`), you **must** clear CMOS or press `F9` (`Load Optimized Defaults`) in BIOS after flashing to purge stale NVRAM variables, or Native ReBAR and voltage offsets may misbehave.
> - **Prefer 8 MB Region Flash**: Use [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) (includes SMBIOS board pre-check, 8 MB partition size guard, and read-back verification). To roll back to classic V3.0 at any time, run `..\V3.0\FLASH_WINDOWS_BIOS_ONLY.bat`.

---

## Real-Hardware Screenshots

All 8 shots below were taken on a real **HUANANZHI X99-TF V3.0** running the **`V3R`** image: the BIOS photos were auto-located to the panel's inner black-bezel edge and perspective-corrected (then downscaled to 1920 px wide), while the GPU-Z capture is kept at native size so the small text stays legible.

![Main Menu](screenshots/01-main-menu.jpg)
*Main page: both `项目版本` / `固件版本` report `V3.0-ReBAR-Native`, 131072 MB RAM, with `[System Language]` and the GitHub URL pinned in the right pane*

| | |
| :---: | :---: |
| ![PCI Subsystem Settings](screenshots/02-pci-subsystem-rebar.jpg)<br>**Advanced → PCI Subsystem Settings**: `大于 4G 地址解码` enabled by default, with the new dedicated `显存智取支持 (ReBAR)` switch right below it (`[Re-Size BAR Support]` help on the right) | ![Intel Platform Setup](screenshots/03-intel-platform-setup.jpg)<br>**Intel Platform Setup (`IntelRCSetup`)**: Processor / Memory / IIO / PCH entries, cursor resting on `超频功能总开关` (`[OverClocking Feature]`) |
| ![Core Voltage Offset](screenshots/04-core-voltage-offset.jpg)<br>**Processor Core (Core)**: the `核心电压偏移` item, with `[Core Voltage Offset]` help stating the `-20 ~ -110 mV` range and `5 mV` step | ![CLR Voltage Offset](screenshots/05-clr-voltage-offset.jpg)<br>**CLR / Ring**: the `环形总线电压偏移` item; `[CLR Voltage Offset]` help notes it is issued via OC Mailbox to `MSR 0x150` Plane 2 |
| ![Core Voltage Offset set to 65 mV](screenshots/06-core-voltage-offset-65mv.jpg)<br>**Core offset in practice**: offset `65` with sign `[-]` = `-65 mV` on the IA plane (the sweet spot for 4-channel 128 GB kits) | ![CLR Max OC Ratio](screenshots/07-clr-max-oc-ratio.jpg)<br>**CLR Max OC Ratio**: `0` auto-tracks the fuse ceiling (`30x`); the help explains manual `12–38` capping and the `MSR 0x620` write |

### Verified in Windows: Resizable BAR is active

<img src="screenshots/08-gpuz-rebar-enabled.png" alt="GPU-Z confirms Resizable BAR is enabled" width="470">

*GPU-Z (TechPowerUp GPU-Z 2.71.0, AMD Radeon RX 7900 XT) reports `PCI-Express Resizable BAR` as **Enabled**, with every `Resizable BAR Requirements` row at **Yes**: `GPU Hardware Support`, `Above 4G Decode enabled in BIOS`, `Resizable BAR enabled in BIOS`, `CSM disabled`, `Boot from GPT`, `64-Bit Operating System`, `Windows running in UEFI Mode`, and `Graphics Driver Support`; `BAR0` is expanded to `32768 MB`. This is exactly what the `Above 4G` + `CSM Off` + native ReBAR defaults deliver — and **`ReBarState.exe` was never run**.

## 1. What Changed vs. Classic V3.0

1. **Untouched Proven V3.0 Hardware Stack**:
   - Identical V3.0 IFD + ME (`0x000000..0x7FFFFF`) and `FV_BB` (`0xD90000..0x1000000`);
   - Keeps **2021/04/30 Realtek UEFI UNDI (`8D59EBC8`)** (boots cleanly with Ethernet cable plugged in + Above 4G + ReBAR + CSM Off);
   - Keeps **`NCT5532D` Super I/O telemetry** (`NCT5532DPeiInit` / `SioDxeInit` / `SBPEI`, full temperature & FanControl PWM support);
   - Keeps full **NVMe stack** (`Nvme` + `NvmeSmm` + `NvmeDynamicSetup`), newer E5 v4 microcode (`0x406F1 rev 0x0B000038`), `A134C001` dynamic turbo + IA/CLR undervolt, and the bilingual UI + `SimSun 16px` font (0 missing glyphs).
2. **Transplanted V6.0 Native Resizable BAR (`PciBus` `3C1DE39F`) + Dedicated BIOS Switch**:
   - Extracted from stock `TFV60.bin` and relocated to V3.0's `IntelSetup` (`6091 B`) and `Setup` (`83 B`) layouts;
   - **New independent BIOS switch `显存智取支持 (ReBAR)` / `Re-Size BAR Support`** under `Advanced → PCI Subsystem Settings`, placed directly below `大于 4G 地址解码` (`Above 4G Decoding`), default `Enabled`, stored at `Setup+0x20`. ReBAR only takes effect when `Above 4G Decoding` is also enabled;
   - The switch reuses the previously unused `BME DMA 缓解` (`BME DMA Mitigation`) item; `BME DMA` is now hardwired to disabled (identical to its previous default behaviour);
   - Removed `ReBarDxe` (`A8EE1777`): **no need to run `ReBarState.exe` after clearing CMOS**.
3. **4-Store Synced V6.0 Stability Defaults** (`FV0 NVAR`, `9221315B`, `FE612B72 $SPF`, `ABBCE13D IFR`):
   - `PCH DMI ASPM = Disabled` (`IntelSetup+0x01B5 = 0`)
   - `PCIe Root Port 1~8 L1 Substates = Disabled` (`IntelSetup+0x0281..0x0288 = 0`)
   - `MemTest = Disable` (`IntelSetup+0x11EF = 0`)
   - `Command Timing = Auto` (`IntelSetup+0x1245 = 0`)
   - All existing V3.0 OC/C-state/CSM/Above4G defaults remain preserved.
4. **Main-Page Identity Indicators**
   - `项目版本` value: `V3.0-ReBAR-Native` (was `HUANANZHI X99`);
   - `BIOS 厂商` value: left as the AMITSE runtime string `American Megatrends` (**NOT** changed to `HUANANZHI` in this release; see the screenshots above and the "Known Not Implemented" note below);
   - Setup root form help: `BIOS 系统设置主界面。` + `GitHub 项目地址：github.com/snow930/X99-TF-Bilingual-Modded-BIOS`;
   - **Visible on the Main page**: the version line uses the *same* native two-column static text control (`EFI_IFR_TEXT_OP`) as the stock `BIOS Vendor` / `Access Level` / `Total Memory` rows, so alignment, font, and non-selectable behaviour are identical; the GitHub URL is moved into the right-hand help pane:

     | Position | Text | Note |
     |---|---|---|
     | Below `构建日期和时间` | `固件版本` / `V3.0-ReBAR-Native` | Native two-column text row (sits between `访问级别` and `内存信息`) |
     | Right help pane (`System Language` help) | `[System Language]` + `选择 BIOS 界面默认显示语言。` + `GitHub 项目地址：` + wrapped URL | Cursor defaults to `System Language` at boot, so this pane is always visible |

   - The URL is manually wrapped as `github.com/snow930/` + `X99-TF-Bilingual-Modded-BIOS` to match the help-pane width and avoid UEFI hard-wrapping mid-token;
   - The five Main-page TEXT *values* (`BIOS Vendor`, `Core Version`, `Compliancy`, `Project Version`, `Build Date`) are produced by AMITSE at runtime, so static strings never appear there; the version is therefore shown through the `固件版本` row above;
   - The left column offers roughly `580 px`, the widest line is only `376 px` (~35% headroom) so **no truncation**; all characters hit the `AMITSE` font (`958` glyphs, **0 missing glyphs**), no DMI/SMBIOS involvement, and the first 8 MB stays byte-identical to stock.

### Known Not Implemented (Hardware-Checked)

The two items below were planned but are **not actually active in the shipped `TFZH_V3R.ROM`**. The screenshots above and this table describe what the panel really shows:

| Item | Planned | Actual on hardware |
|---|---|---|
| `BIOS 厂商` | change to `HUANANZHI` | still the AMITSE runtime string `American Megatrends` |
| `构建日期和时间` | custom build date | still stock `06/06/2022 23:58:08` |
| `访问级别` | — | `管理员` (as expected) |
| `项目版本` / `固件版本` | `V3.0-ReBAR-Native` | ✅ both applied and consistent |

> Cause: the *values* of `BIOS 厂商` / `核心版本` / `规范版本` / `项目版本` / `构建日期和时间` are written at runtime by `AMITSE` from `SMBIOS`/`DMI`, so editing the static IFR strings does not change what is displayed. Making it stick would require editing the DMI region, which this release deliberately avoids in order to keep the first 8 MB byte-identical to stock.

---

> ✅ **Hardware-verified**: flashed and validated on a real HUANANZHI X99-TF V3.0 board — **Resizable BAR is enabled automatically at boot** with no `ReBarState.exe` required; V3.0 UNDI LAN, NVMe, and NCT5532D fan/temperature telemetry all work normally.

---

## 2. Checksums

| File | Size (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V3R.ROM`** | 16,777,216 | `b3ee1fcdda26f4c9f89815b32eac5477` |
| **`TFZH_V3R_8M.bin`** | 8,388,608 | `d11504268c8f50308f4f58df7cfb3b5b` |

- `TFZH_V3R.ROM` SHA-256: `c5a2ac2d33fd5ec781afd75172fbe79503512d177ba5f1f4f83ac46b631f46f6`
- `TFZH_V3R_8M.bin` SHA-256: `1e9f76ecaa0f4c377017fb50c4de5230ea1e0c6d6e52137cf97671f66ad7559f`

---

## 3. Quick Start

1. **Flash 8 MB BIOS Region**: Right-click [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) → **Run as administrator** (backs up current BIOS region to `BACKUP_BIOS_PRE_V3R.BIN` and flashes `TFZH_V3R_8M.bin`; press `Y` when prompted).
2. **Clear CMOS / Load Defaults**: Clear CMOS or load optimized defaults in BIOS, then re-apply your preferred IA/CLR voltage offsets and ratios under `Intel 平台设置` (**`Offset Prefix` must be `-`: positive values are ignored**; e.g. IA `-50 ~ -65 mV`, CLR `-35 ~ -45 mV`, `5 mV` steps).
3. **Win11 Bypass & Verify**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) if not already enabled; **do not run `ReBarState.exe`** — reboot and verify Native Resizable BAR (`Enabled` in GPU-Z) and full fan/temperature sensors.
