# Gigabyte GA-X99-UD4 (rev. 1.0) (BIOS F22, SnowMod-X99BIOS v5.5 Programmer-Only Build)

### Pick the Right Build (MBR OS Drives Must Use `_DEF`)

| Variant | Image | Default Presets | Use Case |
| :--- | :--- | :--- | :--- |
| **Stock-default (`_DEF`)** | `GAX99UD4_DEF.ROM` | All mods kept; CSM On, Above 4G/ReBAR Off, stock F22 defaults | **Required for MBR (Legacy boot) OS drives**, older GPUs without UEFI GOP, or compatibility troubleshooting |
| **Sweet-spot** | `GAX99UD4.ROM` | CSM Off, Above 4G/ReBAR On, UEFI-only OpROM, turbo & power-limit sweet-spot defaults | **GPT (UEFI boot) OS drives only** with UEFI/GOP GPUs compatible with Above 4G / ReBAR |

> **Target**: Gigabyte GA-X99-UD4 (rev. 1.0) (single LGA2011-3, DDR4, `$FID = 8A07AG07`, stock BIOS `F22`, 16 MB SPI Flash, **non-standard 14 MB BIOS layout + DualBIOS**) | **Status**: ⚠️ **Untested on real hardware** — **SPI programmer 16 MB full-chip flash only!**
> **中文说明**: [README.md](README.md)

Built on official [`原厂底包/X99UD4.F22`](原厂底包/X99UD4.F22) (MD5 `e3f1118ad33f748cb1f00f16e986e834`, 16 MB). Because GA-X99-UD4 uses a **non-standard 14 MB BIOS IFD layout** (`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + **`BIOS 14 MB`**, `FV[1]` starting at `0x280000`) and factory signature checks, **no `_8M.bin` or Windows `fptw64` script is provided. Never flash via Gigabyte Q-Flash / Efiflash.** Use an **SPI programmer (CH341A / RT809F, etc.)** to write the full 16 MB `.ROM`.

---

## ✨ What's Included

- **E5 v3 All-Core Turbo + Dynamic Power Limits (`SnowMod v5.5`)**:
  - Removed only `0x000306F2` (rev `0x2D`) from `FV[2]` microcode FFS (`0xD1D6C8`), keeping E5 v4 `0x0406F1` (`0xB00001B`), `0x0406F0`, and `0x0306F1`, with `MPDT` strictly pinned at `0xD396E0` and `FIT @ 0xBF0000` synced.
  - Injected **`A134C001 v5.5`** (`IntelSetup = 0x17CD`, diag var `GbtUd4A134Dig`): unlocks E5 v3 all-core turbo, applies `PL1/PL2` (`1.2x/1.4x TDP` Auto, `Tau = 56s`), and PP0 current limit; unlocked i7 / E5-16xx v3 (`ocBins == 7`) are safely bypassed so Gigabyte's native M.I.T. overclocking stays intact.
  - Stock Gigabyte `PpmInitialize` (`10,208 B`) is clean (no `MSR 0xCE[29]` overwrite or `CAPID4[28]` lock) and kept **byte-for-byte untouched** (`A134S3Pei` omitted because `FV[2]` has 0 B trailing free space).
- **Resizable BAR Support (`ReBarDxe` + `ReBarState.exe`)**:
  - Stock `PciBus` (`68,928 B`) preserved byte-identical; injected `ReBarDxe` (`a8ee1777`) and bundled `ReBarState.exe`. In `GAX99UD4.ROM`, `Above 4G Decoding` is Enabled, `CSM` is Disabled, and OpROM policies are `UEFI Only`. Run `ReBarState.exe` as Admin, enter **`32`**, and reboot.
- **Native Gigabyte UI, Logo & M.I.T. Preserved**:
  - Keeps stock Gigabyte UI/Logo and M.I.T. voltage/ratio overclocking menus untouched; unlocks hidden `Platform` forms `Page Policy (0x7D)` and `Memory Training (0x7E)`; injects `SnowModBrandDxe v5.5` (`5A90D301`, tag `SnowMod-GAX99UD4-v5.5`).
- **Dual Variants**:
  - **`GAX99UD4.ROM` (Sweet-Spot)**: `Above 4G = Enabled`, `CSM = Disabled`, OpROM = `UEFI Only`, `Overclocking Lock = Disabled (raw=1)`, `Package C State = C0/C1`, `C3/C6/PCH DMI ASPM/L1 Substates/MemTest = Disabled`, `PL1/PL2 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s` synced across `FV[0] StdDefaults`, `9221315B`, and IFR.
  - **`GAX99UD4_DEF.ROM` (Stock Defaults)**: Keeps all mods while retaining 100% stock Gigabyte F22 defaults (`CSM On`, `Above 4G Off`, `Tau = 1s`).

---

## ⚠️ Flashing Notes

> [!CAUTION]
> 1. **SPI programmer 16 MB full-chip flash only.** Back up your original chip first. Never use Q-Flash, Efiflash, or 8 MB Windows scripts.
> 2. **DualBIOS (`M_BIOS` / `B_BIOS`)**: GA-X99-UD4 has DualBIOS. Flashing only `M_BIOS` may trigger recovery rollback from stock `B_BIOS` after an unclean boot. Keep a full backup of your original flash.
> 3. **Clear CMOS** after flashing, then boot to BIOS and load optimized defaults once.
> 4. **Enable ReBAR**: Under pure UEFI + GPT Windows, run `ReBarState.exe` as Administrator, enter **`32`**, and reboot.
> 5. **Voltage undervolt**: Adjust Vcore/Ring/SA offsets natively inside Gigabyte's **M.I.T.** menu.

---

## Files & Checksums

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99UD4.F22` | `16,777,216` B | `e3f1118ad33f748cb1f00f16e986e834` | `d4df492298af3c4d84d0fe571fed680d9afcbf662692afdf1ebc00bda2ac4e15` |
| `GAX99UD4.ROM` | `16,777,216` B | `ca05ed60331379022b05bf9de362a8dc` | `8ca0da01f005957ee011fc233ad0592ad44a55778a0e6d5e0752b887c9c56dd5` |
| `GAX99UD4_DEF.ROM` | `16,777,216` B | `e0e83ad0231b2a09b40754624f5e4cd3` | `785aede9a80b18de43521e8cbad8f5218849569ba585a83fafc91b24590220c9` |
