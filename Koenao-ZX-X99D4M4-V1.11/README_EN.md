# KOENAO ZX-X99D4M4 V1.11 (`X99M4003`, Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D4M411ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs, mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `D4M411ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: KOENAO ZX-X99D4M4 V1.11 (Single-Socket LGA2011-3 DDR4, non-C612 desktop 8-series chipset / `ME 9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, `NCT5532D`, `$FID = X99M4003`, `2023-09-05`, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested ([Website Waline #64](https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin) (2027-01-02): E5-2680 v4 / 32 GB DDR4 / RX580; sweet-spot defaults booted normally, benchmarks ran normally, and GPU-Z reported ReBAR enabled. Exact image, flashing method, v3 all-core turbo and three-domain undervolting remain unverified.)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip) · [📄 Stock Programmer Dump](原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin) ｜ [中文说明](README.md)

Customized from the real-hardware programmer dump [`原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin`](原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin) (`$FID = X99M4003`, `2023-09-05`). **Do NOT cross-flash with the `V1.13` revision ([`Koenao-X99D4M4`](../Koenao-X99D4M4/), `$FID = X99M4004`, `2023-10-30`) or any other X99 model.**

- **Driver Stack**: Compiled from committed `HEAD` `common/src` (`SnowMod v5.6`; default Mode 0 is identical to full dynamic turbo; `A134C001` `D4m411A134D` + `A134S3Pei v5.6` + **untouched stock `PpmInitialize`** to prevent D4M4 reboot loops).
- **Stock Native ReBAR**: Untouched stock `PciBus` (`69,216 B`) with dual switches `Above 4G @ Setup[0x1D]` and `Re-Size BAR @ Setup[0x1E]`.
- **Menu Unlocks & `$SPF`**: Unlocked `0x03F0`, `0x007D`/`0x007E`, `0x0381`, `0x03A3 (PP0)`; inserted `Form 0x0081` memory timing ref (`QID = 0x2852`) into `Form 0x0004` with `$SPF` synced (`2,111` pointers shifted `+15`, `IfrInfo` `206978 -> 206993`, `PageParentID 0x1C -> 0x8C`).
- **Localization & Font**: `896` `SimSun 16px` glyphs (`103` narrow + `793` wide), `0` missing glyphs, `0` blacklist hits, Above 4G Legacy Video garbled-screen warning included. **To avoid garbled Chinese BIOS text when using `_DEF` or CSM**: never enable `Above 4G Decoding` while `Video = Legacy`; for UEFI GOP GPUs, switch `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR` (clear CMOS to recover if garbled).
- **Branding**: `AMITSE` banners + `SnowModBrandDxe` (`SnowMod-D4M411-v5.6`, `01/01/2027`, preserves Type 2 `INTEL / X99`) + `SnowModGopLogoDxe` (`5A90D302`, legacy `7BB28B99` removed and `FV[2]` repacked).

## File & Hash Manifest

| File | Size | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin` | `16,777,216` B | `97fa46365385f7bbd6e69c71b42a02b0` | `ec045113a4895b45f70d9e6a73f232e533615b0357c56993c26ba51102fec203` |
| `D4M411ZH.ROM` | `16,777,216` B | `917f20cce14a7f55df491c3344864e0a` | `8afc89a7a2c4097c37156a3f0a05d8ff68843662e46373778034d884a1c9da13` |
| `D4M411ZH_8M.bin` | `8,388,608` B | `2b218ccbaca0e2752cc67944fc2787fa` | `01f1e27d64bd78621611da89ad0ca1391086f05666add054c2e7b7da90094605` |
| `D4M411ZH_DEF.ROM` | `16,777,216` B | `d7273d76ce9a696d1a453a1b7335ba54` | `ff31e659a18a5733435e9acd678fc4d62ac45c8d6551a6cbe94f5541f113e728` |
| `D4M411ZH_DEF_8M.bin` | `8,388,608` B | `465c5ea171468ffca9958092210a2274` | `a8de92c608f273ee8659e952c5f9988ace0484997e415141142ebc168c813820` |
