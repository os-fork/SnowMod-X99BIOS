# ANGXUN X99-2D3 V1.0 (Dual-Socket · Early Revision) — SnowMod-X99BIOS Modded Bilingual BIOS (`SnowMod-2D3V10-v5.1`)

> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

> [!WARNING]
> **⚠️ Not hardware-tested yet**: Passed all static & dual-socket audits (`x99_rom_inspect verify`, `x99_bios_localize verify`, `audit-ffs 425CA10D/5A90D301/5A90D302`, `UEFIExtract` 0 warnings). Back up your stock BIOS before flashing.
>
> **Relation to `Angxun-X99-2D3` (V1.02)**: Earlier revision (`$FID=X92D3002`, `2025-05-06`) of the same dual-socket X99-2D3 motherboard as [`Angxun-X99-2D3`](../Angxun-X99-2D3/README_EN.md) (V1.02, `$FID=X92D3006`, `2026-07-08` clean factory release). Both share an identical 8 MB IFD/ME region, but please still match your PCB silkscreen / stock `$FID` before flashing.

## Stock Baseline
- **Model**: X99-2D3 V1.0 (Dual-Socket)
- **`$FID` / BIOS Date**: `X92D3002` / `2025-05-06`
- **PCH / ME**: C612 (`SPS 3.1.3.72`, `PCHSTRP0=0x41209783`)
- **`IntelSetup` / `Setup`**: `0x17EC` / `0x7E` (Dual NVRAM `FV[0]`/`FV[1]`)
- **Dual-Socket Companion**: `X99MpAll` v5.1 (`425CA10D`)
- **Archived Stock**: `bak/X92D3002.bin` (16 MB, `MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`)

## Image Checksums

| File | Description | Size (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | Sweetspot 16MB full image (programmer) | `16,777,216` | `8937A3E04F40BE8E47B6C87021F4D7F0` | `DA789F8391D479E110B78ABE15C01D7C3EE9C96A0647272B47AD1EB8D5BE9F64` |
| `2D3V10ZH_8M.bin` | Sweetspot 8MB BIOS region (Windows/DOS) | `8,388,608` | `12F54A37CB14F0334F0B9C361932659F` | `4964AC2EBD870D2B2DEE22678CF9C84C852787250C2837DA63DF65EC2BB0C1C1` |
| `2D3V10ZH_DEF.ROM` | Stock-defaults companion 16MB (legacy GPU) | `16,777,216` | `0BF0BA64C042871D0F4EA8313A6986D9` | `8F7FD487CA66D23A6031EF76D2AF7CC86209B28091C3319E7AFDD40B9C5D23AF` |
| `2D3V10ZH_DEF_8M.bin` | Stock-defaults companion 8MB (legacy GPU) | `8,388,608` | `E47421CBD0C4115B4E40CF8466BD3ED7` | `EF45C53DAFCF025BDE7199CD5CD08C2811BCD3A9CBCE78847D36A9726D5B4421` |
