# ASRock X99 Extreme3 (BIOS 3.70, SnowMod-X99BIOS v5.6 Programmer-Only Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `ASRX99E3_DEF.ROM` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `ASRX99E3.ROM` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Board**: ASRock X99 Extreme3 (Single LGA2011-3, DDR4, `$FID = A1219`, Official BIOS `3.70`, 16 MB SPI Flash, **non-standard 14 MB BIOS layout**) | **Status**: ⚠️ **Untested on real hardware** — **SPI Programmer 16 MB full-chip flash only!**
> **Links**: [Discussion #72](https://github.com/snow930/SnowMod-X99BIOS/discussions/72) | [中文说明](README.md)

Built on official [`原厂底包/X99EX33.70`](原厂底包/X99EX33.70) (MD5 `0f3b89327a2aa257dc4149e8cde5284a`). Because this board uses a **14 MB BIOS IFD region** (`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + `BIOS 14 MB`) and ASRock Secure Flash signatures, **no `_8M.bin` or Windows `fptw64` script is provided**; flash the full 16 MB `.ROM` with an SPI programmer.

## Features

- **E5 v3 All-Core Turbo + IA/CLR/SA Undervolt (`SnowMod v5.6`)**: Removed only `0x000306F2` (rev `0x3C`) from `FV[2]` (`0xEED748`), keeping E5 v4 `0x0406F1` (`0xB00002A`) and pinned `MPDT` + synced `FIT`. Injected `A134C001 v5.6` (`IntelSetup = 0x17C7`, diag `Asr3A134Dig`) and custom 3-site ASRock `PpmInitialize` patch (`0x2330` / `0x336B` / `0x363A`). (`FV[2]` has 0 B free space, so `A134S3Pei` is omitted.)
- **Resizable BAR (`ReBarDxe` + `ReBarState.exe`)**: Stock `PciBus` (`68,032 B`) preserved byte-identically; injected `ReBarDxe` (`a8ee1777`). After booting a UEFI/GPT OS, run `ReBarState.exe` as admin, enter `32`, and reboot.
- **Stock ASRock UI & Logo Preserved** with `SnowModBrandDxe v5.6` (`5A90D301`, tag `SnowMod-ASRX99E3-v5.6`).
- **Two Variants**: `ASRX99E3.ROM` (sweet-spot: Above 4G On, CSM Off, UEFI OpROM, `C0/C1`, `PL1/PL2 Auto 1.2x/1.4x`, `Tau 56s`, `Core -30 / CLR -20 / SA 0 mV`, prefix `[-]`) and `ASRX99E3_DEF.ROM` (stock defaults / safe fallback).

## Checksums

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99EX33.70` | `16,777,216` B | `0f3b89327a2aa257dc4149e8cde5284a` | `c6c786aeddd83b7008211c89fec270d365aeb63bdc94081e79f6409dcd0bdc96` |
| `ASRX99E3.ROM` | `16,777,216` B | `5dd27a35f94e3bc8bafcb7f7f0fbe18e` | `c57b1019b545710ecea0c8c2ca4a8cdacfe409b6f3cbe3c4669a76b37af1d6b7` |
| `ASRX99E3_DEF.ROM` | `16,777,216` B | `09b11f2d8fa543f25b3d692551fab699` | `816c750b021f1de57ded13991c98d60dd79e3bda290224ed325942800c6b3bb8` |
