# HUANANZHI X99-4MF (V1.0, Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `备份/` and `日志/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `X94MFZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `X94MFZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-4MF V1.0 (Single-Socket LGA2011-3 DDR4, 8-series PCH / ME `9.1.30.1008`, NCT5532D, 16MB SPI Flash, `$FID = X94MF005`) ｜ **Verification Status**: 🧪 Static verification passed; awaiting community hardware feedback  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94MF/Huananzhi-X99-4MF-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official HUANANZHI `X99-4MF` package [`X99-4MF2023-11-20.rar`](https://huananzhi.com/attach/Drive/X99-4MFDrive/X99-4MF2023-11-20.rar) (`图形LOGO_X99-4MF V1.0增加Resizable BAR_005_2023-11-20`, `$FID = X94MF005`, SMBIOS `HUANANZHI / X99-4MF / HNZ-202311202023`, `BIOS Message: X94MF Ver:005 11/20/2023 14:08:13`), preserving stock IFD/ME, drivers, and factory board model. Built for no-external-tool use: tune independent IA/CLR/SA undervolting and all-core turbo in the bilingual BIOS UI with native Resizable BAR out of the box.

---

## ✨ What You Get After Flashing

* **Bilingual Reference & Annotation Menus + `SimSun 16px` Bitmap Font**: Concise Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` behavior notes on key items; built-in **925 glyphs** (103 narrow + 822 wide), 0 missing glyphs.
* **E5 v3 All-Core Turbo Unlock + IA/CLR/SA Undervolting (`A134C001` v5.6)**: Built-in `A134C001` v5.6 (with 3-site `PpmInitialize` anti-overwrite patch + `A134S3Pei` v5.6). Sweet-spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd = Enabled` / `Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Package C State = C0/C1` (`_DEF` retains conservative `0 mV` stock defaults). Supports driverless `SmOcSnap` telemetry and unlocked E5-16xx v3 tuning; E5 v4 works drop-in.
* **Stock Native ReBAR Out of the Box (No Tool Needed)**: Retains stock native `PciBus` ReBAR (`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR). Sweet-spot enables both and disables `CSM` across all 4 default stores — clear CMOS after flashing and **no `ReBarState.exe` needed**.
* **Hidden Menus Unlocked + Stability Tuning**: Unlocks `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, and `XE Ratio Limit (0x0381)` (`Memory Training (0x007E)` and `Memory Timings & Voltage Override (0x0081)` are already open in stock). Disables C3/C6, PCH DMI ASPM, PCIe L1 Substates, and MemTest by default to reduce idle freezes and GPU drop-outs.
* **3-Layer Branding**: Updates `AMITSE` top/bottom banners and `SnowModBrandDxe` (`5A90D301`) SMBIOS (preserving stock Type 2 vendor/model `HUANANZHI / X99-4MF`), plus adaptive `SnowModGopLogoDxe` (`5A90D302`) splash logo.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Strict Board & PCH Match**: Strictly for **HUANANZHI X99-4MF V1.0** (DDR4, 8-series desktop PCH `PCHSTRP0=0x0020D7A2` / `ME 9.1.30.1008`, `$FID=X94MF005`, 16MB SPI). **NEVER cross-flash with DDR3 `X99-4MT PLUS (X94TP001)` or C612 `X99-AD3 V3.0/V4.5 (X9AD3010)`!** Cross-flashing causes a black screen / brick.
> 2. **Pick the Right Variant**: **MBR OS drives and non-GOP/legacy GPUs MUST use `X94MFZH_DEF_8M.bin`.**
> 3. **Flash 8MB BIOS Region Only on Windows**: Extract to a short ASCII path (e.g. `C:\X94MF\`) and run **`一键刷写BIOS.bat`** as administrator to flash only the upper 8MB BIOS region.
> 4. **Avoid Garbled Chinese Text**: Never enable `Above 4G Decoding` while `CSM → Video = Legacy`. For modern UEFI GOP GPUs, flash the sweet-spot edition and clear CMOS, or change settings in order: **set `Video = UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. If garbled text occurs, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

1. Extract to a short ASCII path (e.g. `C:\X94MF\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**, confirm the exact board model, and enter `Y` (auto-backs up to `备份/` and verifies readback).
2. Reboot and **clear CMOS once** (or press `F3` to Load Optimized Defaults + `F4` to Save & Exit). Tune undervolting under **`Intel 平台设置 → 超频设置`** (**ensure `Offset Prefix` is `[-]`**; on boards with weak VRM cooling, lower `PL1 Tau` to `1s` or use `_DEF`).
3. Check CPU-Z / HWiNFO first to verify all-core turbo: **if already active, skip the microcode toggle**. Only if turbo fails to activate on Win10/11, run `微码开关工具.bat` as administrator and press `Y` to enable the Microsoft-signed bypass (press `R` anytime to restore; never manually delete `mcupdate_GenuineIntel.dll`).

> [!CAUTION]
> **⚡ v5.5 Power & VRM Safety**: Sweet-spot defaults use `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto (1.2x / 1.4x TDP)`, `PL1 Tau = 56s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`. `_DEF` retains stock conservative defaults (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1s`). On boards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1s` / disable `PL1 Ovrd` or flash `_DEF`.

---

## 🔧 Technical Details, Files & Checksums

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod details</summary>

1. **Stock Base & `SnowMod-X99BIOS` Branding**: First 8MB (IFD + ME `9.1.30.1008`) is byte-for-byte identical to [`原厂底包/X94MF005.bin`](原厂底包/X94MF005.bin); `AMITSE` top/bottom banners updated to `SnowMod-X94MF-v5.6`; `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0/1, Type 2 Version (`V1.0 / SnowMod-v5.5`), and first Type 11 at `ReadyToBoot` (preserving stock Type 2 vendor/model); injected adaptive `SnowModGopLogoDxe` (`5A90D302`) with equal-length `PAD` replacing `7BB28B99`.
2. **`A134C001` v5.6 + `A134S3Pei` v5.6 + `PpmInitialize` 3-Site Patch**: Built for `IntelSetup (0x17CB)` (`14,848 B` PE, diag var `X94MFA134Dg`) with `A134S3Pei` v5.6 (splitting `PAD` before `VTF` in `FV[2]`); standard 3-site anti-overwrite patch applied to `PpmInitialize (3FFCAE95)` with recalculated PE CheckSum.
3. **Surgical Microcode Removal**: Removed only `0x000306F2 rev 0x3D` from `FV[2]` `17088572`, retaining `0x0306F1`, `0x0406F0`, `0x0406F1 rev 0x0B000038`, pinned `MPDT` (`0x6AEC30`), and updated `FIT Type 0x01`.
4. **Native `PciBus` ReBAR + 4-Store Sync**: Disassembly verified `Setup` read size `0x7E`, `Setup[0x47]` = Above 4G Decoding, `Setup[0x48]` = Re-Size BAR Support; synced across `FV[0] StdDefaults`, LZMA-wrapped `9221315B`, `FE612B72 ($SPF)` (Setup 7 + IntelSetup 13 base + v5.5 10 controls), and `Setup/Platform IFR` (incl. explicit `0x5B` defaults for `CSM Support` and `Re-Size BAR`). `X94MFZH_DEF*` keeps all mods/localization with stock defaults restored.
5. **Bilingual UI & Font**: `Setup` (left `696` / help `156`), `Platform` (left `4319` / help `860`), `AMITSE` (`164` strings); `SimSun 16px` `925` glyphs (103 narrow + 822 wide), 0 missing, 0 blacklist hits, 100% format-specifier parity.

</details>

<details>
<summary>📦 Click to expand: Directory listing & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-4MF/
├─ X94MFZH_8M.bin                       # 8MB BIOS region (Windows -bios primary)
├─ X94MFZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (MBR / legacy GPU safe)
├─ X94MFZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS)
├─ X94MFZH_DEF.ROM                      # Stock-defaults 16MB full image (programmer recovery)
├─ 一键刷写BIOS.bat                      # SnowMod v6.5
├─ board.json                           # Board policy, variants & SHA-256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat       # DOS: 16MB full-flash scripts
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md             # Chinese / English docs
└─ 原厂底包/
   └─ X94MF005.bin                      # Stock 16MB factory ROM ($FID = X94MF005)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X94MFZH_8M.bin`** | `8,388,608` | Sweet-spot 8MB BIOS region (Windows `-bios` primary) | `203c439b4dea11b215a38857299b5717` | `a022eaa4ef06f57ef8ae285e0c1186c6a7cdcd5d38b1af6d5e2815e0f0136f1e` |
| **`X94MFZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS region (MBR / legacy GPU safe) | `854b43e40bf879a14f810e9df5fddcb0` | `77499138f394ecb52b73be2c00e101de868978a23fa890d484ed6767b0fecd8a` |
| **`X94MFZH.ROM`** | `16,777,216` | Sweet-spot 16MB full image (stock IFD/ME + modded BIOS) | `0db44d8005b0bcb0a1c238db1099e1b4` | `544cce2a7417b20e243a3244b285232cd03993562582b0e41a85b57ffc96bdb0` |
| **`X94MFZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (programmer recovery) | `915a6d480055fb1853dad5442fa8008d` | `7f731426c545b2b8e0ed3d4770327d04e39225352b44a6836b91fa6c166ac980` |
| [`原厂底包/X94MF005.bin`](原厂底包/X94MF005.bin) | `16,777,216` | Stock 16MB factory ROM (`X94MF005`, 2023-11-20) | `3288856e228388f4e9d511df74da115a` | `c7b5c61340770cde6a07d38064607c51005a08c6298a6a4713a47037f1870702` |

</details>
