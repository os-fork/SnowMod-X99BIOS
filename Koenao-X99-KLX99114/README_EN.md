# Koenao ZX99 V1.31 (`ZX99_V1.31` / `KLX99114` 8MB Pure BIOS Custom Build)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore).

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `KL114ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `KL114ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset (`-30/-20 mV`, `56s`, `C0/C1`) | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Target Board**: Koenao ZX99 V1.31 (`ZX99_V1.31`, DDR3, C610/X99 PCH `8086:8D44`, `RTL8168`, `$FID = KLX99114`, BIOS date `2024-03-06`, SMBIOS `INTEL / X99`, Super-I/O `NCT5532D`, **8 MB pure BIOS Region base**, stock dump provided by QQ group member **2666x99**)
> **Status**: ⚠️ Untested on physical hardware (static structure, checksum, and `SimSun 16px` zero-missing-glyph audits passed)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99114/Koenao-X99-KLX99114-flash-kit.zip) ｜ [中文说明](README.md)

> [!IMPORTANT]
> **8 MB Pure BIOS Region Base**: The stock dump contains only the 8 MB BIOS Region (no IFD/ME). This kit ships **ONLY 8 MB images (`KL114ZH_8M.bin` / `KL114ZH_DEF_8M.bin`) and `-bios` scripts**, preserving your motherboard's existing IFD/ME untouched.

> [!WARNING]
> **Cross-flash Warning**: Verify PCB `ZX99_V1.31` and `$FID = KLX99114` (`2024-03-06`, `NCT5532D`, `IntelSetup = 0x17CA`, `Setup = 0x55`). **NEVER cross-flash with `Koenao-X99-Turbo-V1.31` (`X99H8816` / `IT8772E`), `Koenao-X99-KLX99115`, `KLX99109`, `KLX99117`, `99EV3408`, `X99M4005`, `JX9D3205`, or other X99 boards!**

## Highlights

- **Legacy `Ser8989_DXETurboHack` Removed + `A134C001 v5.6`**: Stock image already omits `0x000306F2` (retaining `0x0406F0`, `0x0406F1 rev 0x0B000036`, `0x0306F0`, `0x0306F1`, `MPDT`, and `FIT`), but includes legacy fixed-undervolt `Ser8989_DXETurboHack` (`E7DF4CFA`). Replaced cleanly and upgraded to `A134C001` **v5.6** (`Kl114A134Dg`, `SmPerfSnap`), 3-site `PpmInitialize` patch (`7 B`), and 32-bit XIP `A134S3Pei` v5.6.
- **Native ReBAR**: Stock `PciBus` (`3C1DE39F`, `69,216 B`, byte-identical to `Koenao-X99-KLX99115`) natively supports ReBAR (`Setup[0x1D]` Above 4G / `Setup[0x1E]` Re-Size BAR). Kept untouched and enabled by default on the Sweet-Spot build (no `ReBarState.exe` needed).
- **Hidden Menus + `Form 0x0081` & `$SPF` Sync**: Unlocked `0x03F0`, `0x007D`, `0x007E`, `0x0381`, and `0x03A3` (`PP0_CURT_CFG_CTRL_MSR`). Safely expanded `Platform .rsrc +0x20` (all relocations verified `< .rsrc`), inserted `EFI_IFR_REF` to `Form 0x0081` (`QID = 0x2852`), shifted `2,111` `$SPF` pointers, added `CONTROL_INFO`, and updated `PageParentID (0x1C -> 0x8C)`.
- **Display Mode 0 + 4-Store Defaults + Branding & Localization**: Mode 0 aligned to `800×600`; 4-store Sweet-Spot defaults synced (including active `FV[1]` tails); `_DEF` keeps stock defaults with aligned active tails; `SimSun 16px` (**`895` glyphs**, 0 missing, 0 blacklist hits, Above 4G anti-garbled warning included); `AMITSE` banners, `SnowModBrandDxe` (`SnowMod-KL114-v5.6`), and `SnowModGopLogoDxe` (`5A90D302`).

> [!CAUTION]
> **Avoid garbled Chinese BIOS UI**: When using `_DEF` or with CSM enabled, **do NOT enable `Above 4G Decoding` while `Video OpROM` is set to `Legacy`**. Change `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`. Clear CMOS if garbled text occurs.

## Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
| :--- | :--- | ---: | :--- | :--- |
| **`KL114ZH_8M.bin`** | Sweet-Spot 8MB BIOS-only (`-bios`) | `8,388,608` | `cb869e151a6a10b9a56e72d70ac1e593` | `11459442a6fc6b342643687352ac4fc50130044ead83f04fcfcd83f39a4b958a` |
| **`KL114ZH_DEF_8M.bin`** | Stock-Defaults 8MB BIOS-only (legacy GPUs / MBR) | `8,388,608` | `9433429f489e7cd77a3ef5e6a9b611bf` | `8c9c315bdc007cdd60335ce1d2990936fb2431d30507723f351a37d240513e48` |
| [`原厂底包/KLX99114_orig_20261230_161925.bin`](原厂底包/KLX99114_orig_20261230_161925.bin) | Koenao ZX99_V1.31 stock 8MB BIOS-only archive | `8,388,608` | `f1b703998933decef1fea3cf9c42fe92` | `79ed19c48bcde09cdfee16a0728380e30782254987b58f0a692b5e8b1ac25757` |

## Flashing

1. Extract to a short ASCII-only path (e.g. `C:\KL114\`).
2. Run **`一键刷写BIOS.bat`** as administrator (8 MB `-bios` only), or `X_DOS_BIOS_ONLY.bat` under FreeDOS.
3. Choose **`KL114ZH_DEF_8M.bin`** for MBR OS drives or non-GOP legacy GPUs.
4. Clear CMOS after reboot (or press `F3` + `F4` in BIOS).
