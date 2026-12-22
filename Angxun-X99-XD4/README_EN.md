# ANGXUN X99-XD4 V2.0 (Custom BIOS)

> **Supported Motherboard**: ANGXUN X99-XD4 V2.0 (Single-Socket LGA2011-3 DDR4, C612 SPS `3.72.0.0`, `$FID = X9XD4001`, `2025-01-04`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Untested on real hardware
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the official ANGXUN **X99-XD4 V2.0** stock BIOS [`bak/X9XD4001.bin`](bak/X9XD4001.bin) (`$FID = X9XD4001`, `2025-01-04`), preserving stock IFD/ME, SMBIOS/DMI (`INTEL / X99-XD4 / V2.0`), and onboard drivers; features Chinese–English reference & annotation UI, `A134C001` v5.4 dynamic all-core turbo unlock (with unlocked XE CPU `ocBins == 7` bypass, MSR `0x601` sync, and removed `-110 mV` artificial undervolt cap), 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI**: Localized `AMITSE`, `Setup`, and `Platform` with `[Original English Name]` and **`[本固件]`** notes plus embedded `SimSun 16px` font (`103` narrow + `809` wide, `912` glyphs total, **0 missing glyphs**).
- **Dynamic E5 v3 Turbo Unlock + Unlocked XE Bypass + 3-Rail Undervolt & S3 Resume**: `A134C001` v5.4 + `A134S3Pei` v5.4 (auto-bypasses `MSR 0x1AD..0x1AF` and `OC_LOCK` for unlocked `E5-16xx v3 / i7-5xxx` CPUs where `ocBins == 7`, syncs `MSR 0x601` current limit, removes the artificial `-110 mV` undervolt cap while keeping the 11-bit OC Mailbox signed overflow guard `<= 1000 mV` — start at `40~60 mV` and clear CMOS if unstable; `PpmInitialize` 3-site decoupled PL1/PL2 with `Auto` fused TDP default and `300W/350W` manual clamp).
- **Stock Native Resizable BAR**: Stock `PciBus` (`69,376 B`, byte-identical to community-verified `Angxun-X99-XD3`) with ExtCap `0x15`; Sweet-Spot defaults `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removed `0x306F2` while preserving E5 v4 `0x0406F1`, `MPDT`, and `FIT`; unlocked `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check Board Model — NEVER Cross-Flash XD3 or DD41**: Strictly for **ANGXUN X99-XD4 V2.0 (Single-Socket DDR4, `$FID = X9XD4001`, `2025-01-04`, 16 MB SPI Flash)**. **NEVER flash onto DDR3 `X99-XD3` (`X9XD3003`) or dual-socket `X99-DD41`**. Untested on real hardware — back up first.
> 2. **Choose `[1]` or `[2]`**: Modern UEFI GOP + GPT → **`[1]` Sweet-Spot (`XD4ZH_8M.bin`)**; legacy/non-GOP GPUs or MBR → **`[2]` Stock-Defaults (`XD4ZH_DEF_8M.bin`)**.
> 3. **Flash 8 MB BIOS Region First**: Run **`FLASH_WINDOWS_XD4_BIOS_ONLY.bat`** as Administrator (leaves stock IFD/ME untouched). For SPI programmer clips, always write the full 16 MB `.ROM`.
> 4. **Prevent Garbled Chinese BIOS Text**: On `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Switch `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`.

---

## 🚀 3-Step Flash & Quick Start

1. Extract to a **short ASCII path** (`D:\XD4\`), run **`FLASH_WINDOWS_XD4_BIOS_ONLY.bat`** as Administrator, choose **`1`** (or **`2`**), confirm with **`Y`**. (Full 16 MB: `FLASH_WINDOWS_XD4_FULL.bat`; DOS: `X_XD4.bat`.)
2. Clear CMOS (or `F3` → `F4` in BIOS) and tune **`Intel 平台设置 → 超频设置`** (`偏移符号` MUST be `[-]`).
3. Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`WIN10_11_MCUPDATE_TOGGLE.bat`](WIN10_11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.

---

## 🔧 Technical Details, File List & Checksums

<details>
<summary>⚙️ Click to expand: Architecture & Checksums</summary>

- `A134C001` v5.4 (`IntelSetup 0x17EC`, `Xd4A134Dig`, `OFF_PP0_CUR_EN=0x162D`, `OFF_PP0_CUR_LIM=0x13D3`, `ocBins == 7` XE bypass, `-110 mV` cap removed with `<= 1000 mV` 11-bit guard) + `A134S3Pei` v5.4 (`FV[2]`, XIP base `0xFFEB39F8`) + `PpmInitialize` (`3FFCAE95`, `15,040 B` `sigA`) 3-site patch + `SnowModBrandDxe` (`SnowMod-XD4-v5.1`) + `AMITSE` banners (`<DEL> / <F11>`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD4ZH_8M.bin`** | 8,388,608 | `340fff9e24337b8b5493ec7569db9688` | `8a292b3bb7234142679f94d259cfa00ac712667fb047c75f3f6ac8f68a4bca58` |
| **`XD4ZH_DEF_8M.bin`** | 8,388,608 | `fcd7dab2d8d7bf1bdb518099f9a81ecf` | `88d19d466c12269c34298ba9498781bebe6ed144d147c46d83815826e1d4f3ad` |
| **`XD4ZH.ROM`** | 16,777,216 | `7ccb8074d6b85b4fc1e63e2a94d88f65` | `1e1b2d7ac4f2c47287444ed9405e9363173d00129d1c0e03efbd18033790f445` |
| **`XD4ZH_DEF.ROM`** | 16,777,216 | `4ebb05e101280a6b9748adc77a9b5fe1` | `ee3dbad48a2b8e2ae0848cb7e5cb4435bde94d7a00be4a67d81dba5b9703b4c1` |
| [`bak/X9XD4001.bin`](bak/X9XD4001.bin) | 16,777,216 | `b8c604d9970de3fe37c001e6965e1007` | `7fdc9b388386dd6f53573ecc545a7f195127e0da92828d207811306b0d563a95` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
