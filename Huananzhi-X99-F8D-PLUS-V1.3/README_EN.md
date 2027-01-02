# HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `F8DPZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `F8DPZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (LGA2011-3 DDR4, 12-layer PCB, 8+8 phase VRM, dual RTL8125BG 2.5GbE, `$FID = X9F8P009`, `2023-12-12`, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested (verified by GitHub user [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453): dual-socket boot, 38x all-core turbo unlock, native ReBAR variant, and thermals all working; ~30x under full load with PL Auto is normal fused-TDP power-limit behavior)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official HUANANZHI **X99-F8D PLUS V1.3** stock BIOS [`原厂底包/F8DPV13.bin`](原厂底包/F8DPV13.bin) (`$FID = X9F8P009`, `2023-12-12`, C612 SPS `3.72.0.0`), preserving stock IFD/ME, SMBIOS/DMI hardware identifiers, Super I/O, and dual RTL8125BG 2.5GbE support; provides Chinese–English reference & annotation UI, dual-socket `A134C001` v5.1 + `F8dpMpAll` dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `810` wide, `913` glyphs total) with **0 missing glyphs**.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & S3 Resume**: Integrates `A134C001` v5.6, `F8dpMpAll` dual-socket sync driver, and `A134S3Pei` S3 resume driver, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` fused TDP, clamped at `300W/350W`) work from the BIOS menu; automatically skips multiplier unlock on E5 v4 while retaining voltage tuning.
- **Stock Native Resizable BAR (No Tool Required)**: Uses the stock `PciBus` (`69,312 B`) native ReBAR engine (PCIe ExtCap `0x15` enumeration); the Sweet-Spot variant enables `Above 4G Decoding`, `Re-Size BAR Support`, and `UEFI OpROM` with `CSM` disabled by default.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removes `0x306F2` from `FV[2]` microcode (`17088572`) while preserving E5 v4 `0x0406F1`, `MPDT`, and `FIT`; unlocks `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.
- **Win10/11 Microcode Safe Bypass**: Bundles `微码开关工具.bat` using a Microsoft WHQL-signed placeholder.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check PCB Revision — NEVER Cross-Flash Older F8D Revisions**: This firmware is strictly for **HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (`$FID = X9F8P009`, `2023-12-12`, dual 2.5GbE, 16 MB SPI Flash)**. **NEVER flash onto `X99-F8D V2.0` (`X9F8D006`) or `X99-F8D V3.x` (`X9F8D012`)**. Now **✅ Community-tested** (GitHub user [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453) confirmed dual-socket boot, 38x turbo unlock, native ReBAR, and normal thermals; ~30x under full load at default `PL = Auto` is normal fused-TDP behavior) — still verify your board revision and back up first.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**:
>    - Modern UEFI GOP GPUs + GPT OS drives: choose **`[1]` Sweet-Spot Default** (`F8DPZH_8M.bin`, CSM off, Above 4G/native ReBAR on);
>    - Legacy/non-GOP GPUs or MBR boot: choose **`[2]` Stock-Defaults Variant** (`F8DPZH_DEF_8M.bin`, keeps all mods/menus/localization while reverting defaults to stock).
> 3. **Strongly Recommend Flashing Only the 8 MB BIOS Region**: Run **`一键刷写BIOS.bat`** first (auto-backup `本机备份/<run>-BIOS备份.bin` + 8MB boundary guard + `SHA256` verify). For an external SPI programmer clip, always write the full 16 MB `.ROM` (never clip-flash `_8M.bin`).
> 4. **Prevent Garbled Chinese BIOS Text**: On `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Switch `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`. Clear CMOS to recover if garbled.

---

## 🚀 3-Step Flash & Quick Start

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.
2. Power off and clear CMOS (or press `F3` → `F4` in BIOS), then tune **`Intel 平台设置 → 超频设置`** (`F8dpMpAll` automatically syncs to both CPUs). **`偏移符号` (`Offset Prefix`) MUST be `[-]`**.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

---

## 🔧 Technical Details, File List & Checksums

<details>
<summary>⚙️ Click to expand: Architecture & Checksums</summary>

1. **Dual-Socket Stack (`A134C001` v5.6 + `F8dpMpAll` + `A134S3Pei`)**: `IntelSetup` `0x17EC` (`OC_FEATURE=0x163F`, `CORE_MV=0x1665`, `CLR_MV=0x16A0`, `SA_MV=0x16A5`), `F8dpA134Dig` / `F8dpMpAll` (`425CA10D`) + `A134S3Pei` in `FV[2]`.
2. **`PpmInitialize` (`3FFCAE95`) 3-Site Patch**: `15,040 B` `sigA` (`+0x1FA0`, `+0x3003`, `+0x32D2`) with PE `CheckSum` recomputed and outer `0x13 DXE_DEPEX` preserved.
3. **Microcode & FIT**: Removed `0x306F2` rev `0x3D` (`0x8400` B) from `FV[2]` `17088572`, kept E5 v4 `0x0406F1` rev `0xB000038` & `MPDT`, updated `FIT` (left `FV[1]` empty microcode placeholder untouched).
4. **Branding (`AMITSE` + `SnowModBrandDxe`)**: Patched `AMITSE.efi` banners & hotkey (`<DEL> / <F7>`); injected `SnowModBrandDxe` (`SnowMod-F8DP-v5.6`, preserving stock Type 2 `HUANANZHI / X99-F8D PLUS`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DPZH_8M.bin`** | 8,388,608 | `335bb9e5887f8b7ffc12c3bf53029c90` | `140ccb20395d8748158ecd8f0036b1a7fa45252768b37c32b1d30469e4c6c8dc` |
| **`F8DPZH_DEF_8M.bin`** | 8,388,608 | `1ddd1086f7c71ef157b52fde85ca86c3` | `e50ccb3aa22060fa4b0bb3dd80a63803700cdab952f4efc3e46e77b0bc567f75` |
| **`F8DPZH.ROM`** | 16,777,216 | `82d777d964c4f390d79182c29051746a` | `12d36db0023415fb0fe27a228c3d24c89ddb6d318fcaea7f7bfc3f81b9a1129c` |
| **`F8DPZH_DEF.ROM`** | 16,777,216 | `ca18cb83f6d714526126ed01c878dedc` | `4ed1a6b5640820c725a3a2e8dd9b6a0f1331e47841fd388cdc699b11c7e5c2f8` |
| [`原厂底包/F8DPV13.bin`](原厂底包/F8DPV13.bin) | 16,777,216 | `ba159abdb3d82a5fcbf6c9d6a75a42e5` | `43a6d89eb7a58eef40c9df566d943865385908181d1d8d4ca90a99319abbf30c` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
