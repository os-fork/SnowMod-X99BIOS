# HUANANZHI X99-QD4 V3.0 (Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `QD4V30ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `QD4V30ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Board**: HUANANZHI **X99-QD4 V3.0** (Single-socket LGA2011-3, 16MB SPI Flash, `$FID = H81X9903`, stock SMBIOS `V0.1 693H` / `2024-03-09`) | **Status**: ⚠️ Untested  
> **Vendor Page**: [X99-QD4 V3.0 - HUANANZHI](https://huananzhi.com/list_6/152.html)  
> **Quick Link**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V3.0/X99-QD4-V3.0-flash-kit.zip)

Custom modded BIOS built directly on the official HUANANZHI **X99-QD4 V3.0** 16MB stock image [`bak/QD4V01.bin`](bak/QD4V01.bin) (`X99-QD4 V0.1 693H 24-03-09`). Preserves stock IFD/ME, `$SGN$` (`03/09/2024`), SMBIOS/DMI (`V0.1 693H`), stock `PpmInitialize` (avoids 1.2 GHz clock-lock on this base), and all untouched hardware drivers.

---

## Key Features

* **Bilingual Chinese/English Menu + SimSun 16px Font**: Concise Chinese labels with `[Original English Name]` and `[本固件]` hints; 0 missing glyphs.
* **E5 v3 All-Core Turbo + IA/CLR Undervolt (`v5.5`)**: Built-in `A134C001` v5.5 DXE + `A134S3Pei` S3 resume. Sweet-spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`, `C0/C1`. `_DEF` variant keeps stock `0 mV` / `1.0x/1.2x TDP` / CSM enabled. E5 v4 Broadwell-EP microcode (`0x0B000038`) preserved.
* **Native Resizable BAR (Tool-Free)**: Same-source native `PciBus` bound directly to `Above 4G Decoding`; no `ReBarState.exe` required after clearing CMOS.
* **Stability Tuning**: `C0/C1` package limit, `C3/C6` report disabled, `ASPM/L1 Substates/MemTest` disabled.
* **Win10/11 Microcode Bypass Script**: Includes `微码开关工具.bat` (reversible; never delete `mcupdate_GenuineIntel.dll` manually).

---

## Before Flashing

> [!CAUTION]
> 1. **Shared `$FID = H81X9903` Notice**: Shares `$FID = H81X9903` with [`Huananzhi-X99-QD4-V1.0`](../Huananzhi-X99-QD4-V1.0/README_EN.md). Byte-level diff confirms IFD+ME, NVRAM, FIT, microcode, and 264/266 FFS modules are identical; only `$SGN$` (`03/09/2024 Ver: X99-QD4 693H`) and static SMBIOS (`V0.1 693H`) differ. **Status is currently ⚠️ Untested** — keep backups and prefer the 8MB BIOS-only flash script.
> 2. **Choose the Right Variant**:
>    * **`[1]` Sweet-spot (`QD4V30ZH_8M.bin`)**: Modern UEFI/GOP GPUs with GPT OS boot.
>    * **`[2]` Stock Defaults (`QD4V30ZH_DEF_8M.bin`)**: Legacy/non-GOP GPUs or MBR boot (keeps CSM enabled for safe first boot).
> 3. **Avoid Garbled Chinese Text**: On `_DEF` or with CSM enabled, do NOT enable `Above 4G Decoding` while `CSM Video = Legacy`.

---

## Flashing (Windows)

1. Extract the kit to a short ASCII path (e.g. `D:\QD4V30\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `backups/` and verifies readback.
4. Reboot, enter BIOS, press `F3` (Load Optimized Defaults) and `F4` (Save & Exit) or clear CMOS.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

---

## File List & Checksums (MD5 / SHA-256)

| File | Size (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| `bak/QD4V01.bin` (Stock 16MB) | `16,777,216` | `b40a9908c496d1e36c77761d6a44a490` | `7c7abaf8c33041e4272da4bb65020b31692279ef81b9ad01faead5fd7258711d` |
| `QD4V30ZH.ROM` (16MB Sweet-spot) | `16,777,216` | `903c95262563946d601c6a4b1198d315` | `70188e1291d1f61a1670a27b3cb90c818460695c899012ccb092f4e18d6b9d65` |
| `QD4V30ZH_8M.bin` (8MB Sweet-spot · Recommended) | `8,388,608` | `e78527920c8bc1a210ab695e25327d82` | `583da59027e3e27825aecdacecdec1c335baf102c0dcce8c69bf7466f441fa7a` |
| `QD4V30ZH_DEF.ROM` (16MB Stock Defaults) | `16,777,216` | `7d6bdac8f20e8cb19096604587518646` | `5a880adc2e6da10998a431c8e2c603eb323a9361fb9e2d1ccf6962deaa46ba12` |
| `QD4V30ZH_DEF_8M.bin` (8MB Stock Defaults) | `8,388,608` | `d91e52213ae841553cb5c5c26681443f` | `521d4eb90040301c80916a42da3142d0e389a516418052d78f4d5fd6d78fafb2` |
