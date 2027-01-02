# Changelog

- Windows kit v6.5 adds local compatibility JSON, opt-in clipboard copying and a standalone hardware checker. No automatic submission.

- Windows kit v6.4 adds full backups, IFD-checked BIOS extraction, ROM-only staging and an isolated FPT catalog.

- Windows kit v6.3 uses a single FLASH_WINDOWS.bat with board.json, dated backups and readback verification. EFI staging is experimental for P8D3 only.

> 中文更新记录: [CHANGELOG.md](CHANGELOG.md) ｜ Portal: [Release Changelog ↗](https://snow930.github.io/changelog/) ｜ Convergence Matrix: [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)

Because each motherboard's one-click flash kit (`*-flash-kit.zip`) is updated in-place under its Release tag, this file tracks **new board additions**, **core firmware fixes & improvements**, **verification status updates**, and **whether existing users need to re-flash** in reverse chronological order.

---

## 2027-01-02

### 🛠️ Flash-Kit `compatible_fids` Support & `Angxun-X99-XD3` V2.2 (`X9XD3004`) Registration

> **Should you re-flash?**: Flash-kit compatibility and metadata update only; **no BIOS image changes or re-flash required**.

* **Added optional `compatible_fids` / `compatibleFids` support** (`common/boards.json` → `tools/board_metadata.py` → `tools/flash_kit.py` → `common/flash-core.ps1` / `common/flash-menu.ps1`):
  * `tools/board_metadata.py` validates entry format, disallows duplicates and the board's primary `fid`, and blocks collisions with any other board's primary `fid` or `compatible_fids`;
  * `Confirm-BoardId` in `common/flash-core.ps1` adds `-AllowCompatible`: **only local backups and restore backups** accept compatible FIDs (8 MiB BIOS-only backup/restore and full-SPI backup), while **target images still strictly check only the primary `fid`** with red high-risk warnings on mismatch;
  * `common/flash-menu.ps1` displays `(兼容: ...)` in the banner, regenerated applicable `一键刷写BIOS.bat` scripts repo-wide, and added regression tests in `tools/test_board_metadata.py`, `tools/test_kits.py`, and `tools/test_flash.ps1`.
* **Registered [`Angxun-X99-XD3`](Angxun-X99-XD3/README_EN.md) `V2.2` (`$FID = X9XD3004`, `2026-12-14`)**: full-ROM module diff confirmed byte-identical lower 8 MB IFD/ME (`b5c3cc2c...2e5e46fe`), FIT/microcode table, `NCT5532D` Super-I/O, and all hardware drivers vs `V2.11` (`X9XD3003`); added `X9XD3004` to `compatible_fids` and updated `expected_product_regex`, `pcb_check_note`, and bilingual docs.

### 🧱 Metadata SSOT Consolidation, `board_metadata` Gate & Precheck Alignment

> **Should you re-flash?**: Tooling, CI validation, and precheck metadata changes only; **no BIOS image changes or re-flash required**.

* **Made `common/boards.json` the SSOT for `flash_precheck`**: removed duplicated hardcoded board precheck tables from `tools/board_pipeline.py` (900+ lines removed) and auto-derived top-level `sockets`, `shared_fid_groups`, and `shared_fid_siblings` in `sync-manifest` (normalizing `sharedFidSiblings` ordering for `Huananzhi-X99-QD4-V1.0/V3.0`, `Jingyue-X99-TITANIUM-D3/D4-V1.21`, `Jingyue-X99M-H-D3`, `Koenao-X99-Turbo-V1.31`, and `TG-X99G581`).
* **Added `tools/board_metadata.py` validator & `precheck_reviewed` review gate**: enforced across `sync-manifest`, `verify-all`, `flash_kit.py`, `--register`, and `.github/workflows/check-hardware.yml`; new board skeletons default to `precheck_reviewed: false`. Added `tools/test_board_metadata.py`, updated regression tests, and normalized the ACL fixture in `tools/test_flash.ps1`.
* **Aligned precheck entries**: synced `Koenao-X99E3-V1.4` (`KLX99114` guard & `X99E V1.3` same-base note) and `TG-X99G581` (`X99H671|H671` regex & same-base note) across `common/boards.json`, `board.json`, and `manifest.json`.

### 📝 Docs: `Koenao-X99-D3M4` MSEOI Rebadged Variant & 4-DIMM Note (PR #90)

* **[KOENAO X99-D3M4](Koenao-X99-D3M4/README_EN.md)**: added the MSEOI `X99M-V5-PLUS-D3` rebadged variant warning and 4-DIMM POST troubleshooting guidance from [PR #90](https://github.com/snow930/SnowMod-X99BIOS/pull/90) (retaining the verified `4×4GB` authentic `X99-D3M4` check-in note and DDR4 cross-flash warning). Docs only; no re-flash required.

### 🔧 Zero-Move Rebuild & Hardening for `Angxun-X99-XD3` (In-Place `PAD (0xF0)` `FV_MAIN` + Cross-Flash Guards + Docs)

> **Should you re-flash?**: `X99-XD3` (`$FID = X9XD3003`) users running any build prior to this zero-move rebuild (including older `v5.5` and early `2027-01-02` `v5.6 RC9`) who experienced "cannot enter BIOS / must clear CMOS every reboot" **should re-flash this build** (always pick `_DEF` for legacy GPUs / MBR drives). Users already running stably can upgrade as needed.

* **[Angxun X99-XD3](Angxun-X99-XD3/README_EN.md)** (`V2.11`, single-socket DDR3, C612 SPS `PCHSTRP0 = 0x41209783`, `$FID = X9XD3003`, `2026-05-07`, `NCT5532D`, 16 MB SPI):
  * Rebuilt both sweet-spot (`XD3ZH_8M.bin` / `XD3ZH.ROM`) and `_DEF` (`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`) variants from `原厂底包/X9XD3003_ZH_16M.bin` using **`FV_MAIN` zero-move in-place `PAD (0xF0)`** packing (7 replaced/removed stock slots padded in-place, updated/added modules appended at stock tail `0xBD44F8` in 16 MB ROM / `0x3D44F8` in 8 MB image), fixing 209 shifted untouched stock modules (plus 1 removed stock Logo slot; now `moved_unchanged = 0`, `gaps = 0`, `1.34 MB` free); keeps all `v5.6 RC9` drivers (`A134C001 v5.6 RC9`, `A134S3Pei v5.6`, `SnowModGopLogoDxe` v2, `SnowModBrandDxe`) and 4-store defaults intact;
  * Added `Angxun-X99-XD3` batch info and cross-flash guard regexes in `tools/board_pipeline.py`, `common/boards.json`, and `Angxun-X99-XD3/board.json` (blocking `X99-XD4`, `X99-DS3`/`DS4`, `X99-QD3`, dual-socket `DD31`/`DD41`/`2D3`, `P3`/`P8D3`/`DM3`, and non-`X9XD3003` variants);
  * Cleaned up typos, stale `v5.5`/`v5.1` notes, and outdated `20–110 mV` ranges in both Chinese/English READMEs and synced MD5/SHA-256 checksums across all manifests.

### ✅ Community Check-in: KOENAO ZX-X99D4M4 V1.11 (X99M4003)

* [Board documentation](Koenao-ZX-X99D4M4-V1.11/README_EN.md): [Website Waline #64](https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin) (2027-01-02): E5-2680 v4 / 32 GB DDR4 / RX580; sweet-spot defaults booted normally, benchmarks ran normally, and GPU-Z reported ReBAR enabled. Exact image, flashing method, v3 all-core turbo and three-domain undervolting remain unverified.
* Verification status and records only; no BIOS image changes or re-flash required.

### ✨ Added 3 Boards (Custom Static `brand_logo.bmp`) + 1 Dedup Note (117 Boards Total)

> **Should you re-flash?**: These are new boards plus dedup metadata for `Jingyue-X99M-PLUS-D3/D4-V4.1`; existing board users **do not need to re-flash**.

* **Added [`Aigo-X99M-D3`](Aigo-X99M-D3/README_EN.md)** (`$FID = A99M4301`, `2023-11-21`, DDR3, non-C612 `ME 9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, stock native ReBAR, `SnowMod v5.6` + `Form 0x0081` + `$SPF` + custom `brand_logo.bmp` + `907` glyphs).
* **Added [`Huananzhi-X99-AD4-V2.0`](Huananzhi-X99-AD4-V2.0/README_EN.md)** (`X99-AD4 V2.0/V2.2`, `$FID = X9AD4008`, `2022-12-08`, DDR4, genuine C612 `SPS 3.1.3.72`, `ALC897`, transplanted & relocated `AD4 V2.3` native ReBAR `PciBus` (`Setup 0x7E→0x7D`, `IntelSetup 0x17EC→0x17CB`, 33 displacements), `SnowMod v5.6` + `Form 0x0081` + `$SPF` + custom `brand_logo.bmp` + `922` glyphs).
* **Added [`Koenao-X99Z-V102-C612RD25`](Koenao-X99Z-V102-C612RD25/README_EN.md)** (`$FID = C612RD25`, `2023-07-14`, actual non-C612 `ME 9.1.37.1002`, `PCHSTRP0 = 0x8020D783`, differs by `45,440 B` from `C612RD24R` lower 8 MB — never cross-flash; removed `ReBarDxe` `A8EE1777` & transplanted native ReBAR `PciBus`, `SnowMod v5.6` + custom `brand_logo.bmp` + `904` glyphs).
* **Dedup update [`Jingyue-X99M-PLUS-D4-V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README_EN.md)**: Quark backup `X99M PLUS D3(V4.1)主板BIOS文件(1).rar` (`JGINYUE_X99M.bin`, MD5 `1F7E630B4FFB5C9D8C18561857261495`, `2022-06-15`) is **100% byte-identical** to `D4-V4.1` stock; no duplicate directory created, relaxed `expectedMemory` to `ANY`, and cross-referenced batches.
* **Pending**: `Supermicro X10DAi` (`X10DAi1.A04.zip` requires Supermicro.com login; ready to add once provided).

### 🚀 Full-Repo SnowMod `v5.6` (RC9) Rollout & Unified Minimal `SnowMod` Boot Logo (113 Boards; 114 Total)

> **Should you re-flash?**: Users who do not disable SVID and don't care about the refreshed boot logo **do not need to re-flash**. Upgrade if you want single-boot cold-boot SVID PowerCut, the P1 deferred-reset hardening, or the new minimal `SnowMod` splash logo (always pick `_DEF` for legacy GPUs / MBR drives).

* **RC9 driver & help-text rollout (111 standard + 2 programmer-only boards; `Gigabyte-GA-X99-UD4-V1.0` stays on `v5.5`)**:
  * Adds the `SmSvidRst` 1-byte NV anti-loop guard (write+readback verified) and single-shot auto warm reset for Haswell-EP (`0x306F2`) cold-boot SVID disable `CC=0x07` (`OC_MB_REBOOT_REQUIRED`), cleared on boot 2 with `DIAG_SVID_RST = 0x00040000`; `A134S3Pei.c` remains zero-reset.
  * Fixed the P1 review edge case: the deferred `gPendingSvidReset = 1` branch now skips boot 1 `OC_LOCK` writes and registers `OnPerfEndDxe` independently in `FinishPerf` (even when `OnPerfReady` registration fails), covered by new `tools/test_v56.py` assertions.
  * Updated `[SVID Support]` / `[SVID Control Enable]` BIOS top-right help text and diagnostic script `0x00040000` decoding; reclaimed interior dead PADs `[208]`/`[211]` on `Huananzhi-X99-TF-V7.0` with zero stock-module moves; updated `ASRock-X99-Extreme3` (`0x17C7`, `OFF_CLR_MIN_RATIO=0x17B5`) in-place at the FV tail keeping bare `_FIT_` byte-identical.
  * Hardware-verified on `HUANANZHI X99-TF V3.0 + E5-2696 v3` cold boot (`TFV30A134Dg = 0x00041BAE`; see [docs/v5.6.md](docs/v5.6.md) and [Convergence Matrix](docs/CONVERGENCE_MATRIX.md)).
* **Unified minimal `SnowMod` boot logo (110 standard boards)**:
  * Losslessly center-cropped `brand_logo.bmp` (`1200×900` 8bpp grayscale) to `492×400` in `common/src/snowmod_logo_492x400.h`, rebuilding and injecting **77 `SnowModGopLogoDxe`** (`LZMA-FFS = 26,319 B`) and **33 static `492×400` BMP** boards while preserving stock logos on `PASN-X99-I9T-V1.3-GUI`, `Supermicro-X10DRi`, `ASRock-X99-Extreme3`, and `Gigabyte-GA-X99-UD4-V1.0`.
* **Metadata cleanup**: Synced stale `v5.5` brand metadata on `ASRock-X99-Extreme3/README.md` and `common/boards.json`, and synced `manifest.json` (incl. `SnowMod-X99-Safe-Flasher`).

### ✨ New Board: JINGSHA `Jingsha-X99SE-D3` (`X94TP001` / non-C612 `ME 9.1.40.1000`, 114 Boards Total)

* Added [JINGSHA `X99SE_D3 V1.0`](Jingsha-X99SE-D3/README_EN.md) from [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) (`@Meeguru`): single-socket dual-channel 4-DIMM DDR3, `$FID = X94TP001`, SMBIOS `JIKE / X99SE_D3 / V1.0` (`10/08/2026`), non-C612 `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`, `NCT5532D`, 16 MB SPI.
* Registered `SHARED_FID_GROUPS["X94TP001"]` cross-flash guard: **never cross-flash with genuine-C612 (`SPS 3.1.3.72`) `Huananzhi-X99-4MT-PLUS-V1.0`**.
* Built with the full `SnowMod v5.6` pipeline (`0x306F2` removed with `FIT`/`MPDT` preserved, clean single-`StdDefaults` `FV[0]`, `A134C001 v5.6` + 3-site `PpmInitialize` + `A134S3Pei v5.6`, stock native ReBAR `PciBus`, unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3`, all 23 controls 4-store synced + `_DEF` variant, `SimSun 16px` 924 glyphs / 0 missing, 3-layer branding + `SnowModGopLogoDxe`).

---

## 2027-01-01

### 🚀 Full-Repo Upgrade to SnowMod `v5.6` (RC7): 110 Standard + 2 Programmer-Only Boards

> **Should you re-flash?**: Users running stably on `v5.5` **do not need to re-flash**. Upgrade if you want `SmPwrSnap v2` telemetry, `SmPerfMode` switching, 16-bit `Tau` fixes, or the unlocked-CPU `OC_LOCK` fix (always pick `_DEF` for legacy GPUs / MBR drives).

* **Unified `v5.6` (RC7, build date `01/01/2027`) driver stack across the repository**:
  * **110 standard boards** (224 `*_8M.bin` images, paired 16 MB `*.ROM` files, 12 dual-socket `*MpAll` companion drivers, and multi-variant boards `HSGM-X99-PF7` / `Huananzhi-X99-T8-V7.0`) rebuilt from `common/src/` with `A134C001 v5.6`, `A134S3Pei v5.6`, `X99MpAll v5.6` (dual-socket), and `SnowModBrandDxe v5.6`; synced all 5 `src/*.efi` directories.
  * **2 programmer-only boards upgraded**: [Supermicro `X10DRi`](Supermicro-X10DRi/README_EN.md) (`0x17CA` dual-socket, `A134C001` + `SmX10MpAll` + `A134S3Pei` + `Brand`) and [ASRock `X99 Extreme3`](ASRock-X99-Extreme3/README_EN.md) (`0x17C7` verified IFR offsets, zero-move `PAD (0xF0)` + tail append keeping the bare `_FIT_` table at `0xDF0000` byte-identical).
  * **1 board intentionally retained**: [Gigabyte `GA-X99-UD4 (rev. 1.0)`](Gigabyte-GA-X99-UD4-V1.0/README_EN.md) (non-standard 14 MB `0x17CD` layout without standard Intel OC fields) remains on its dedicated M.I.T.-safe `v5.5` build.
* **Key improvements (see [docs/v5.6.md](docs/v5.6.md))**:
  * `SmPwrSnap` upgraded to **v2 (168 bytes, first 88 bytes v1-compatible)** with unconditional read-only `EndOfDxe` callback sampling `MSR 0x601/0x610` and PCU CSR (`0x0A0040E8`/`EC`) across four boot stages;
  * Fixed 16-bit read width and bounds checking for `OFF_PL1_TIME_WIN` (`Tau`) in both `A134C001` and `A134S3Pei`, and relaxed the S3 PCU CSR write guard to `e8 != 0xFFFFFFFFU`;
  * Preserved all 4-store defaults (`C0/C1`, `PL1 Auto / Tau 56s`, `Core -30 mV / CLR -20 mV / SA 0 mV`), `PpmInitialize` policies (7 stock-PPM boards unchanged), `IFD/ME` bytes, and `_DEF` parity;
  * Added `性能模式切换.bat` and `分线程测试.bat` to `STAGE_TOOLS` in `tools/flash_kit.py`.

---

## 2026-12-31

### ✅ Community Check-in: JINGSHA `Jingsha-X99-D8I-PLUS` (`X99-D8I` Verified Working on `v5.5` 8MB)

> **Should you re-flash?**: Docs and verification record update only — **no BIOS image changes**, existing users do not need to re-flash.

* **[JINGSHA X99-D8I+ / X99-D8I](Jingsha-X99-D8I-PLUS/README_EN.md)** (`$FID = X99-D007`): QQ group member **2698v3-劲鲨d8i** confirmed on real hardware that flashing the stock BIOS via SPI programmer and then flashing the latest `v5.5` 8 MB custom image works seamlessly on a **JINGSHA X99-D8I** (`E5-2698 v3`), further confirming shared-base compatibility between `X99-D8I` and `X99-D8I+` as well as `v5.5` stability. Removed stale "v5.4 pending feedback" labels across root and board READMEs and fixed legacy `v5.4` note header and `C2` / `0 mV` typos in the board READMEs.

### 🔧 Upgraded `Koenao-X99D4M4` (`V1.13 / X99M4004`) to `v5.6` (Fixes E5-1650 v3 `OC_LOCK` No-POST)

> **Should you re-flash?**: Users with **E5-1650 v3** or other unlocked CPUs who hit no-POST on v5.5 **should re-flash** (use `_DEF` for legacy GPUs / MBR drives); users already running stably do not need to re-flash.

* **[KOENAO X99D4M4](Koenao-X99D4M4/README_EN.md)** (`ZX-X99D4M4 V1.13` / `$FID = X99M4004`, 16 MB SPI):
  * Upgraded both sweet-spot (`D4M4ZH_8M.bin` / `D4M4ZH.ROM`) and `_DEF` (`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`) builds to **`v5.6`** (`A134C001 v5.6` + `A134S3Pei v5.6` + `SnowModBrandDxe v5.6`, `SnowMod-D4M4-v5.6`, `12/31/2026`);
  * Removed the v5.5 `btr + wrmsr 0x194` branch that attempted to clear an already-set `MSR 0x194[20]` (`OC_LOCK`) bit (now logs `DIAG_OC_SKIPPED = 0x10000` and exits safely), eliminating the `#GP(0)` no-POST crash when stock `PpmInitialize` locks `OC_LOCK` on `ocBins == 7` CPUs; adds RAM-only `SmPerfSnap` / `SmPwrSnap` and `EndOfDxe` diagnostic snapshots;
  * Kept stock `IFD/ME`, unmodified stock `PpmInitialize (3FFCAE95)`, stock native-ReBAR `PciBus`, all defaults, and bilingual localization intact; cleaned up stale `C2` / `S3` / `v5.5` wording in READMEs.

### 🔧 Rebuilt & Hardened `Koenao-X99-D3M4` (Zero-Move `PAD (0xF0)` `FV_MAIN` + Stock `PpmInitialize` + `v5.6`)

> **Should you re-flash?**: `X99-D3M4` (`$FID = X99M4005`) users who hit black screens, post-without-display, or shutdowns are advised to re-flash (use `_DEF` for legacy GPUs / MBR drives); users already running stably do not need to re-flash.

* **[KOENAO X99-D3M4](Koenao-X99-D3M4/README_EN.md)** (`$FID = X99M4005`, DDR3, 8-series PCH `PCHSTRP0 = 0x0020D783`, 16 MB SPI):
  * Rebuilt from `bak/X99D3M4_dump.bin` using **zero-move in-place `PAD (0xF0)` `FV_MAIN`** encapsulation (`0` untouched stock modules moved, eliminating the 193-module shift), syncing both sweet-spot (`D3M4ZH_*`) and `_DEF` (`D3M4ZH_DEF_*`) images;
  * **Retained unmodified stock `PpmInitialize (3FFCAE95)`** in-place at `0x0C3B80` (15,008 B, added to `ORIG_PPM_BOARDS`), matching sibling `D4M4 V1.11/V1.13`;
  * Upgraded `A134C001` / `A134S3Pei` / `SnowModBrandDxe` to **`v5.6`** (`SnowMod-D3M4-v5.6`, `SmPerfSnap` + `SmPwrSnap` + `1AF[63]`/`OC_LOCK` hardening); recomputed PE `CheckSum` for `GraphicsConsole (43E7ABDD)` and `CsmVideo (29CF55F8)`;
  * Populated `board.json` batch prechecks (guarding against 8 MB `ZX-X99D3M V1.21` `99D3M006` and DDR4 `D4M4` `X99M4003`/`X99M4004` cross-flashing), and fixed stale `C2` references to `C0/C1` in READMEs.

### 🔧 Corrected `Jingsha-X99-8D3` (PCB `X99 V1.0Y`, `KLX99017`) to Single-Socket 8-DIMM DDR3 & Upgraded to `v5.6`

> **Note**: Verified against the community dump `劲鲨X99-8D3烈焰战神YBIOS.rom` (byte-identical to `bak/X99-8D3.rom` outside runtime NVRAM) and PCB photos (`X99 V1.0Y`), this board is a **single-socket 8-DIMM DDR3** ATX motherboard rather than dual-socket.

* **Single-socket correction & cross-flash guards**: Updated `sockets` to `1` in `common/boards.json`, `board.json`, and `tools/board_pipeline.py`, added cross-flash guards (`danger_bios_date: "2023-04-21"` to block the 2023 `X99 V1.0` `$FID = KLX99018`, plus warnings against single-socket `X99-D8I-PLUS` `$FID = X99-D007` and other `X99-D8` variants), removed obsolete `Jingsha-X99-8D3/src/`, and synced DOS scripts and READMEs.
* **Upgraded to `v5.6`**: Removed the redundant `Js8d3MpAll` (`425CA10D`) in-place with a zero-move `PAD (0xF0)`, and rebuilt both Sweet-Spot and `_DEF` variants (`JS8D3ZH_8M.bin` / `JS8D3ZH.ROM` / `JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`) with `A134C001 v5.6`, `A134S3Pei v5.6`, and `SnowModBrandDxe v5.6` (`SnowMod-JS8D3-v5.6`).

### 🔧 Fixed Hidden Overclocking Menus on 5 X99 Motherboards (Zero-Shift In-Place Unlock, Sweet-Spot & `_DEF` Synced)

> **Should you re-flash?**: If you want to adjust turbo/undervolt/power-limit settings directly in BIOS, re-flash the updated 8 MB image for your board (applied via zero-move updates in `tools/unlock_oc_menu.py`; first-8 MB IFD/ME and default sweet-spot presets are unchanged).

* **[HUANANZHI X99-4MF](Huananzhi-X99-4MF/README_EN.md)** (`$FID = X94MF005`): Patched `Platform` `Form 0x0001` `Ref(0x03F0)` `SuppressIf TRUE (46 02)` in-place to `FALSE (47 02)` (`SystemAccess == 1` grayout kept).
* **[Angxun X99-QD3 V2.0](Angxun-X99-QD3-V2.0/README_EN.md)** (`$FID = X9QD3003`): Patched `Platform` `Form 0x0001` `Ref(0x03F0)` `SuppressIf IntelSetup[0x163D]==0` in-place to `== 0x00FF` (`SystemAccess == 1` grayout kept).
* **[KOENAO ZX-DU99D4 V1.41](Koenao-ZX-DU99D4-V1.41/README_EN.md)** (`$FID = DU994400`): Patched `Platform` `Form 0x0001` `Ref(0x03F0)` `SuppressIf IntelSetup[0x1617]==0` in-place to `== 0x00FF`.
* **[TG-X99G581](TG-X99G581/README_EN.md)** (`$FID = X99H8816`): Patched `Platform` `Form 0x0001` `Ref(0x03F0)` `SuppressIf IntelSetup[0x15F6]==0` in-place to `== 0x00FF`.
* **[EVGA X99 FTW K](EVGA-X99-FTW-K/README_EN.md)** (`$FID = 1ASUX208`, 3-layer unlock):
  1. Patched `Platform` `Form 0x0001` `Ref(0x03F0)` `SuppressIf UINT64(1)` in-place to `UINT64(0)` (the actual `IntelSetup` entry consumed by `A134C001`);
  2. Zeroed the 32B `Platform Form 0x0001` entry in `AMITSE` `gPagesToRemove` (`0x2150..0x216F`) to restore the top-level `Intel Platform Setup` (`IntelRCSetup`) tab;
  3. Patched only `Setup` `Form 0x2712` (`Advanced`) `Ref(0x2855)` (`Performance Tuning`) `SuppressIf` (`QID=0x0010`, `Setup[0x1DF]==1`) to `== 0x00FF` without altering the `Setup[0x1DF]` default, leaving the other 7 hidden entries untouched.

---

## 2026-12-30

### ➕ Added Koenao `ZX99_V1.31` (`KLX99114`, 8MB Pure BIOS) & JGINYUE `X99M GAMING D3 V1.0` (`X9MPS004`) (113 Boards / 17 Brands, `v5.6` Stack) & 2 Dedup Verifications

* **[Koenao ZX99 V1.31 (`ZX99_V1.31` / `KLX99114`)](Koenao-X99-KLX99114/README_EN.md)** (`$FID = KLX99114`, `2024-03-06`, SMBIOS `INTEL / X99`, `NCT5532D`, **8 MB pure BIOS Region**, `⚠️ Untested`):
  * Ships 8 MB images only (`KL114ZH_8M.bin` / `KL114ZH_DEF_8M.bin`) with `X_DOS_BIOS_ONLY.bat` (`-bios`).
  * Stock omits `0x000306F2` but contains legacy `Ser8989_DXETurboHack` (`E7DF4CFA`), now removed; injected `A134C001 v5.6` (`Kl114A134Dg`), 3-site `PpmInitialize` patch (`7 B`), and `A134S3Pei v5.6`; kept native ReBAR `PciBus` (`69,216 B`); Mode 0 `800×600`; safely expanded `Platform .rsrc +0x20`, inserted `Form 0x0081` + `2,111` `$SPF` pointer shifts, unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`; 4-store sync + active `FV[1]` tail alignment; `SimSun 16px` `895` glyphs (`0` missing, Above 4G anti-garbled warning included); `AMITSE` bars + `SnowModBrandDxe` (`SnowMod-KL114-v5.6`) + `SnowModGopLogoDxe`.
* **[JGINYUE X99M GAMING D3 V1.0](Jingyue-X99M-GAMING-D3/README_EN.md)** (`$FID = X9MPS004`, `2024-10-09`, DDR3, genuine C612 `SPS 3.1.3.72`, `PCHSTRP0 = 0x41209783`, `NCT5532D`, 16 MB SPI, 3 top-level FVs, `⚠️ Untested`):
  * Built from stock `X9MPS004.bin` (ignoring legacy `JX_BIOS.bin`); ships `MGD304ZH.ROM` / `MGD304ZH_8M.bin` and `MGD304ZH_DEF.ROM` / `MGD304ZH_DEF_8M.bin` (never cross-flash with `ARGB V3.1` `X9MPS007`).
  * Removed `0x000306F2 (0x3D)`, pinned `MPDT`, updated `FIT[1..3]`; injected `A134C001 v5.6` (`Mgd304A134D`), 3-site `PpmInitialize` patch (`7 B`), and `A134S3Pei v5.6`; kept native ReBAR `PciBus` (`69,376 B`) and stock `800×600` Mode 0; unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` (`Form 0x0081` already open); 4-store sync; `SimSun 16px` `916` glyphs (`0` missing, Above 4G anti-garbled warning included); `UEFIExtract` `0` warnings; `AMITSE` bars + `SnowModBrandDxe` (`SnowMod-MGD304-v5.6`) + `SnowModGopLogoDxe`.
* **Same-Base Dedup Verifications (0 B diff outside runtime NVRAM, no duplicate folders)**:
  * **`科脑X99E V1.3 DDR3版本原BIOS.rom`** (`MD5=619ac038d2e025a68118b42925ef9525`) is 0-byte identical outside runtime NVRAM to [`Koenao-X99E3-V1.4`](Koenao-X99E3-V1.4/README_EN.md) (`StdDefaults` `6,400 B` identical).
  * **`X99H671 DDR3 h81芯片组双通道4插槽原bios.rom`** (`MD5=7dc8ae36b8d6f56185307cc2f7d01fcd`) is 0-byte identical outside runtime NVRAM to [`TG-X99G581`](TG-X99G581/README_EN.md) (`StdDefaults` `6,400 B` identical).

### ✅ Community Check-in: KOENAO `ZX-D3M V1.2` Verified, `V1.2 ↔ V1.21` 8MB Cross-Flash & `KINGBOX X99Ultra-D3` Fix

* **[KOENAO ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README_EN.md)** (`$FID = 99D3M005`): Promoted to `✅ Community-tested` — Bilibili user **风挽寄遥舟** reported real-hardware test results:
  * **Cross-flash compatibility**: The 8 MB BIOS regions of KOENAO `ZX-D3M V1.2` (`99D3M005`) and [KOENAO ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README_EN.md) (`99D3M006`) are cross-flashable with all functions working normally (`V1.21` uses a newer base BIOS).
  * **Cross-brand fix**: **`SYSFAN` fan speed control failure** and **missing `EFI Shell`** on these boards can be resolved by cross-flashing [KINGBOX X99Ultra-D3](Kingbox-X99-Ultra-D3/README_EN.md) (`$FID = X9UD3001`, 8 MB `-bios` region only).
  * **Caution**: Prefer matching your board's native `$FID` first; before any cross-flash, back up the stock BIOS, flash only the 8 MB `-bios` region, and keep an SPI programmer ready (hardware batch differences may apply).
* This update only records the verification status and community feedback; **no BIOS image changes** — existing users do not need to re-flash.

---

## 2026-12-29

### ➕ Added `PASN GAMER I9T V1.3 GUI` (`X99104`) (111 Boards / 17 Brands, `v5.6` Stack)

* **[PASN X99-I9T V1.3 (GUI)](PASN-X99-I9T-V1.3-GUI/README_EN.md)** (`$FID = X99104`, single-socket DDR4, MSI Click BIOS II GUI base, desktop 8-series PCH / `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D783`, `NCT6792D`, `2018-10-11`, `⚠️ Untested`; **same motherboard as classic text-UI `X9I9T006`** — clear CMOS after switching editions):
  * Built from `bak/PASNX99I9T_V1.3_GUI.rom`; ships `I9TGUIZH.ROM` / `I9TGUIZH_8M.bin` (sweet-spot) and `I9TGUIZH_DEF.ROM` / `I9TGUIZH_DEF_8M.bin` (stock defaults).
  * Removed `0x306F2:0x3B` (shifted `0x406F0:0x14`, kept `0x306F1`/`0x406F0`/`0x406F1:0x0B000025`, `MPDT @ 0xF2D200`, cleared `FIT[5]` at `0xDF0050` in `FIT @ 0xDF0000`); injected `A134C001 v5.6` (`I9tA134Dig`) and `A134S3Pei v5.6` (`base=0xFFF2D268`); patched `PpmInitialize` (`15,168 B`) at 3 sites with fixed FFS data checksums; kept untouched stock `PciBus` (MSI `Setup=0x3B6`) and injected `ReBarDxe` (`A8EE1777`) + bundled `ReBarState.exe`; inserted `Form 0x0081` (`QID=0x3852`, `2,104` `$SPF` pointers shifted, `IfrInfo 206968 -> 206983`, `PageParentID 0x71 -> 0xE1`) plus unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`; clean `FV[0]` rebuild + `FV[1]` wiped + 4-store sync; bilingual `SimSun 16px` (`966` glyphs, `0` missing, `UEFIExtract` `0` warnings); `AMITSE` bars + `SnowModBrandDxe` (`SnowMod-I9TGUI-v5.6`), stock `OemLogo`/`MyOemLogo1`/JPEG `Logo.bmp` preserved.

### ➕ Added `PASN I9T V1.3` (`X9I9T006`) & Rebuilt HUANANZHI `X99-T8 V7.0` on Official Clean Stock (110 Boards / 17 Brands, `v5.6` Stack)

* **[PASN I9T V1.3](PASN-X99-I9T-V1.3/README_EN.md)** (`$FID = X9I9T006`, single-socket, desktop 8-series PCH / `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D783`, PEI `NCT6792D` / stock Setup label `NCT5532D`, `2018-01-26`, `⚠️ Untested`):
  * Built from `bak/PASN_I9T_V1.3.rom`; ships `I9TV13ZH.ROM` / `I9TV13ZH_8M.bin` (sweet-spot) and `I9TV13ZH_DEF.ROM` / `I9TV13ZH_DEF_8M.bin` (stock defaults).
  * Removed `0x306F2:0x3B` (kept `0x306F1`/`0x406F0`/`0x406F1:0x0B000025`, `MPDT`, `FIT @ 0xFFD90000`); injected `A134C001 v5.6` (`PasnI9tA134Dig`) and `A134S3Pei v5.6`; patched `PpmInitialize` (`15,168 B`) at 3 sites; kept untouched stock `PciBus` (`Setup=0x12F` / `disp32` `0x80–0x98`) and injected `ReBarDxe` (`A8EE1777`) + bundled `ReBarState.exe`; expanded `Platform.efi` `.rsrc +0x20` and inserted `Form 0x0081` (`QID=0x2852`, `2,111` `$SPF` pointers shifted, `IfrInfo 206930 -> 206945`, `PageParentID 0x37 -> 0xA7`) plus unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`; 4-store sync; bilingual `SimSun 16px` (`917` glyphs, `0` missing); `SnowModBrandDxe` (`SnowMod-I9TV13-v5.6`) + `SnowModGopLogoDxe` (`5A90D302`).
* **[HUANANZHI X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README_EN.md)** (`$FID = HN368206`, DDR3, official `2026-09-11` / `2026-09-14` factory package, `⚠️ Untested`):
  * Replaced previous third-party dump `bak/T8V70stock.rom` with official clean factory default `bak/99t8v70.bin` (`MD5 = 4CBDB60DCBAF08FF236584AD9F7DAE5A`), cleanly removed `0x306F2:0x3D` with `FIT`/`MPDT` synced, and rebuilt all 8 variants (`T8V70ZH*` `918` glyphs + pure-English `T8V70EN*`) on `v5.6` with `SnowModGopLogoDxe` and `Pkg C-State = C0/C1`.

### ➕ Added KOENAO `ZX-X99D4M4 V1.11` (`X99M4003`) (109 Boards / 16 Brands, `v5.6` Driver Stack)

* **[KOENAO ZX-X99D4M4 V1.11](Koenao-ZX-X99D4M4-V1.11/README_EN.md)** (`$FID = X99M4003`, DDR4, desktop 8-series PCH / `ME 9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, `NCT5532D`, `2023-09-05`, `⚠️ Untested`):
  * Built from programmer dump `bak/ZX-X99D4M4-V1.11-X99M4003.bin`; ships `D4M411ZH.ROM` / `D4M411ZH_8M.bin` (sweet-spot) and `D4M411ZH_DEF.ROM` / `D4M411ZH_DEF_8M.bin` (stock defaults).
  * Removed `0x306F2:0x43` (kept `0x306F0`/`0x306F1`/`0x406F0`/`0x406F1:0xB000036`, `MPDT`, `FIT @ 0xFFD90000`, fixed `17088572` FFS header checksum); injected committed `HEAD` `A134C001 v5.6` (`D4m411A134D`) and `A134S3Pei v5.6`; **kept untouched stock `PpmInitialize` (`3FFCAE95`) to prevent D4M4 reboot loops** and stock dual-switch native ReBAR `PciBus`; unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` and inserted `Form 0x0081` memory timing ref into `Form 0x0004` (`QID=0x2852`, `$SPF` `2,111` pointers shifted `+15`, `IfrInfo 206978 -> 206993`, `PageParentID 0x1C -> 0x8C`); 4-store sync incl. active `FV[1]` `attr=0x88` tails & `$SPF CSM 0x272F = 0/0/0`; bilingual `SimSun 16px` (`896` glyphs, `0` missing, Above 4G garbled-screen warning included); `SnowModBrandDxe` (`SnowMod-D4M411-v5.6`) + `SnowModGopLogoDxe` (`5A90D302`).
  * **Cross-Flash Warning**: Do NOT cross-flash with `V1.13` [`Koenao-X99D4M4`](Koenao-X99D4M4/README_EN.md) (`$FID = X99M4004`, `2023-10-30`) or any other X99 model (mutual `danger_version_regex` and README warnings updated).

---

## 2026-12-28

### ➕ Added HUANANZHI `X99-QD3`, Supermicro `X10DRi` (Discussion #80), & MACHINIST `X99-V9S` (`MV872000`) (108 Boards / 16 Brands, `v5.6` Driver Stack)

> **Driver Version Note**: Current repository `HEAD` `common/src/` (`A134C001` / `A134S3Pei` / `X99MpAll` / `SnowModGopLogoDxe`) is at `v5.6` (RC3, adding `SnowPerf.h` / `SmPerfSnap` and the `SnowModGopLogoDxe` same-handle EDID fix; default Mode 0 matches full-dynamic turbo). All 3 new boards are compiled from `HEAD` and honestly stamped **`-v5.6`** (`12/28/2026`), while keeping the standard `v5.5` sweet-spot defaults (`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd=1` / `Auto 1.2x/1.4x TDP` / `Tau=56s`, `Pkg C-State=C0/C1`, `CSM=0`, `Above 4G=1`, `OpROM=UEFI`). All 3 are currently **`⚠️ Untested`**.

* **[HUANANZHI X99-QD3 V1.0](Huananzhi-X99-QD3/README_EN.md)** (`$FID = H81X9903`, DDR3, desktop 8-series PCH / `ME 9.1.30.1008`, `PCHSTRP0 = 0x0020D7A2`, `2023-06-16`):
  * Ships `QD3ZH.ROM` / `QD3ZH_8M.bin` (sweet-spot) and `QD3ZH_DEF.ROM` / `QD3ZH_DEF_8M.bin` (stock defaults).
  * Removed `0x306F2:0x3D` (kept `0x306F1`/`0x406F0`/`0x406F1:0xB000038`, `MPDT`, `FIT @ 0xFFD90000`); injected `A134C001 v5.6` (`Qd3A134Dig`) and `A134S3Pei v5.6`; **kept untouched stock `PpmInitialize` (`15,040 B`) to avoid `12x` clock lock**; ported native ReBAR `PciBus` from `QD4-V1.0`; unlocked hidden `Platform` menus (incl. `0x03A3` PP0 current limit); 4-store sync (incl. `UINT16` `ACPI Sleep State=2`); bilingual `SimSun 16px` (`908` glyphs, `0` missing); `SnowModBrandDxe` + `SnowModGopLogoDxe`.
  * **Cross-Flash Warning**: Shares `$FID = H81X9903` with DDR4 `X99-QD4 V1.0/V3.0` — **NEVER cross-flash between DDR3 and DDR4** (mutual `shared_fid_siblings`, `danger_product_regex`, and README warnings updated).
* **[Supermicro X10DRi](Supermicro-X10DRi/README_EN.md)** ([Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80), `$FID = 00728007`, dual-socket DDR4, genuine C612 / `SPS 3.1.3.72`, official `3.4a` `X10DRI1.816`):
  * **SPI programmer 16 MB full-chip only** (no `_8M.bin`, no Windows `fptw64` script): ships `X10DRIZH.ROM` (sweet-spot) and `X10DRIZH_DEF.ROM` (stock defaults) with `ReBarState.exe`. Rebuilt from clean official `3.4a` (skipped the third-party relabeled dump attached in Discussion #80).
  * Removed `0x306F2:0x46` (kept 4 microcodes incl. `0x406F1:0xB00003E`, `MPDT`, `FIT @ 0xFFDD0000`); injected `A134C001 v5.6` (`SmX10A134Dig`) + **`SmX10MpAll v5.6`** dual-socket companion + signature-matched 3-site `PpmInitialize` (`0x1FAC`/`0x300F`/`0x32DE`, `audit_convergence` label `other`) + `A134S3Pei v5.6`; kept stock `PciBus` and injected `ReBarDxe`; zeroed `AMITSE` `0x1CE0..0x1CFF` (`gPagesToRemove`) to expose the top-bar **`IntelRCSetup`** tab and unlocked hidden `Setup`/`Platform` menus (`ACPI`/`SMART`/`PCI Subsys`/`OC Feature`/`Mem`/`XE`/`PP0 0x03A3`); preserved stock `7BB28B99` logo for BMC/iKVM safety; `SimSun 16px` (`934` glyphs, `0` missing); `AMITSE` copyright updated via `.rsrc` localization; 3-store sync (inverted `OC Lock @ 0x13DC = 1 Disable`).
* **[MACHINIST X99-V9S (`MV872000`)](Juxieshi-X99-V9S-MV872000/README_EN.md)** (`$FID = MV872000`, DDR4, `2026-07-08`, desktop 8-series PCH / `ME 9.1.40.1000`, `PCHSTRP0 = 0x0020D483`, `NCT6796D`):
  * Ships `V9SMVZH.ROM` / `V9SMVZH_8M.bin` (sweet-spot) and `V9SMVZH_DEF.ROM` / `V9SMVZH_DEF_8M.bin` (stock defaults).
  * Removed `0x306F2:0x43` (kept 4 microcodes incl. `0x406F1:0xB000036`, `MPDT`, `FIT @ 0xFFD90000`); injected `A134C001 v5.6` (`V9sMvA134Dig`) + signature-matched 3-site `PpmInitialize` (`sigB`) + `A134S3Pei v5.6`; kept stock dual-switch native ReBAR `PciBus`; unlocked hidden `Platform` menus (incl. `0x03A3`); 4-store sync (incl. `UINT16` `ACPI Sleep State=2`); bilingual `SimSun 16px` (`910` glyphs, `0` missing); `SnowModBrandDxe` + `SnowModGopLogoDxe`.
  * **Cross-Flash Warning**: Distinct revision/SIO from existing [`Juxieshi-X99-V9S`](Juxieshi-X99-V9S/README_EN.md) (`$FID = G796K010`, `2025-09-05`) — **NEVER cross-flash** (mutual `danger_version_regex` and README warnings updated).

### ✅ Community Check-in: HUANANZHI `X99-F8 V5.0` (Issue #78) & `X_DOS.bat` Anti-Brick Warning Fix

* **[HUANANZHI X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README_EN.md)** (`$FID=G3X99916`): Promoted to `✅ Community-tested` — `@kimouser64` confirmed clean boot into Windows in [Issue #78](https://github.com/snow930/SnowMod-X99BIOS/issues/78) after flashing the 16M image via SPI programmer.
* **DOS Script Anti-Brick Fix**: Following the Issue #78 investigation into DOS 8M flashing bricking with `FF` boot loops, updated all **95 `X_DOS.bat`** scripts to remove the stale `*_BIOS_ONLY.bat` fallback hint and add an explicit warning that manual DOS 8M flashes must pass `-bios` (`fpt -f <8M_FILE>.bin -bios`) to avoid overwriting IFD/ME from `0x0`.
* Docs and DOS script hint updates only; **no BIOS image changes** — existing users do not need to re-flash.

### ✅ Community Check-in: KOENAO `ZX-X99D3M V1.21` (Discussion #79)

* **[KOENAO ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README_EN.md)** (`$FID=99D3M006`): Promoted to `✅ Community-tested` — `@TigerShota` verified `_DEF` build `D3M121ZH_DEF_8M.bin` in [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) (`E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G`), confirming clean boot, bilingual BIOS menu, `SmOcSnap` diagnostics, and 10-core full-load all-core turbo at `3.39–3.40 GHz`.
* This update only records the verification status; **no BIOS image changes** — existing users do not need to re-flash.

### ➕ Added KOENAO `ZX-X99D3M V1.21` (`$FID=99D3M006` · 8 MB BIOS-Only · Discussion #79, 105 Boards Total)

* Added [`Koenao-ZX-X99D3M-V1.21/`](Koenao-ZX-X99D3M-V1.21/README_EN.md) (`D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin`), built from the 8 MB pure BIOS Region dump submitted by `@TigerShota` in [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) (`2024-03-05`, `NCT5532D`, `ALC892`). Ships 8 MB images and `-bios` scripts only; never cross-flash with `ZX-D3M V1.2 (99D3M005)` or `Yingjie ZX-X99D3M V2.1 (9D3MR202)`.
* Full **SnowMod v5.5** stack: `0x306F2:0x43` removal with E5 v4 `0x406F1:0x0B000036` / `MPDT` / `FIT` preservation, `A134C001` v5.5, `A134S3Pei` v5.5, 3-site `PpmInitialize` patch, untouched native ReBAR `PciBus`, unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` + `Form 0x0081` & `$SPF` sync, `800×600` Mode 0, clean `FV[0]` StdDefaults, 4-store sync, `SimSun 16px` (894 glyphs, 0 missing), `SnowModBrandDxe`, and `SnowModGopLogoDxe`.

### 🔓 Unlocked BIOS PP0 Current Limit Menu (`Form 0x03A3` / `MSR 0x601`) Across All 104 Boards

* **Scope**: All **104 motherboards / 212 variants / 412 image files** (**3 boards / 6 variants** already unlocked: `Huananzhi-X99-AD4-V2.3`, `Jingyue-X99M-GAMING-D4-ARGB`, `Koenao-X99-EV3-V1.23`; **101 boards / 206 variants** newly unlocked, including Sweet-Spot, `_DEF`, dual-socket, non-`$SPF`, and 14 MB programmer-only `ASRock-X99-Extreme3` / `Gigabyte-GA-X99-UD4-V1.0`).
* **Implementation & Safety Guards**:
  * Flipped the single byte `0x46 → 0x47` (`EFI_IFR_TRUE → EFI_IFR_FALSE`) inside `Form 0x03A0`'s `SuppressIf` block enclosing `Ref(0x03A3)` in `Platform (ABBCE13D)` with zero byte shift — `$SPF` pointers, HII strings, font glyphs, `SnowModBrandDxe` version, and IFD/ME prefixes remain untouched; existing `GrayOutIf (0x19)` on `Form 0x03A0` is preserved.
  * Added [`tools/unlock_pp0_current_limit.py`](tools/unlock_pp0_current_limit.py) (`--dry-run` / `--apply` / `--board`) with **in-place trailing `0xFF` slack write / equal-size `PAD (0xF0)` append** and `assert_fit_intact()` guards to protect `ASRock-X99-Extreme3`'s raw `_FIT_` table at `0xDF0000` inside `FV @ 0x290000`.
  * Updated [`tools/sync_readme_checksums.py`](tools/sync_readme_checksums.py) to iterate all 104 `board.json` directories (fixes skipping `ASRock-X99-Extreme3`) and added `Gigabyte-GA-X99-UD4-V1.0` to `EXCLUDED_DIRS` in [`tools/audit_convergence.py`](tools/audit_convergence.py).
* **Verification**: Idempotent `--dry-run` `0` pending; full read-only check `104 boards, 212 variants, 412 files, 412 FIT pointers, 200 IFD/ME prefixes, 1648 README hashes, 0 errors`; `flash_kit.py --check` `104: 0 changed []`; `test_kits.py` `PASS 104 kits 412 images`; `audit_convergence.py` 102 standard boards `exit=0`; `UEFIExtract` spot checks (incl. `ASRX99E3.ROM`, `ASRX99E3_DEF.ROM`, `GAX99UD4.ROM`, `KBUD4ZH_8M.bin`, `TFZH_V30.ROM`, `E097ZH.ROM`) `exit=0, 0 warnings`.
* **Menu Path & Safety**: `Intel 平台设置 → 高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR` (enable `Current Config`, tune `Current Limitation (TDC)` in `0.125 A` steps; v5.5 drivers clamp `<= 2040` / `255 A` to prevent POST `92`; keep VRM cooling sufficient and never disable `FIVR Faults`).
* **Re-flash Advice**: Optional — re-flash only if you want in-BIOS PP0 current limit tuning.

---

## 2026-12-27

### 🆕 Added Gigabyte `GA-X99-UD4 (rev. 1.0)` Programmer-Only Custom Build (104 Boards / 15 Brands)

* **Gigabyte GA-X99-UD4 (rev. 1.0) (`BIOS F22`)** ([README](Gigabyte-GA-X99-UD4-V1.0/README_EN.md)): `$FID = 8A07AG07`, **non-standard 14 MB BIOS IFD layout + DualBIOS** (`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + `BIOS 14 MB`), SPI programmer 16 MB full-chip flash only (no `_8M.bin` or Windows `fptw64` script; never use Q-Flash / Efiflash). Preserves stock Gigabyte UI/Logo, M.I.T. overclocking menus, clean stock `PpmInitialize`, and `PciBus`; removes `0x000306F2` from `FV[2]` (keeping E5 v4 `0x0406F1` rev `0xB00001B`, pinned `MPDT` & synced `FIT`); adds unconditional bounds guards to `common/src/A134C001.c` (incl. `ApplySvidConfig`/`ApplyCurrentLimit`/`ApplyXeDomain`) and injects `A134C001 v5.5` (`IntelSetup = 0x17CD`, `PL1/PL2 = 1.2x/1.4x TDP`, `Tau = 56s`), `ReBarDxe` (with `ReBarState.exe`), and `SnowModBrandDxe v5.5`; unlocks `Page Policy (0x7D)` and `Memory Training (0x7E)`. Ships `GAX99UD4.ROM` (sweet-spot synced across `FV[0]`, `9221315B`, and IFR) and `GAX99UD4_DEF.ROM` (stock defaults); `UEFIExtract` 0 warnings.

### 🆕 Added KOENAO `X99-Turbo V1.31` (103 Boards / 14 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **KOENAO X99-Turbo V1.31** ([README](Koenao-X99-Turbo-V1.31/README_EN.md), [Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74)): `$FID = X99H8816` (2023-02-24), desktop 8-series PCH (`PCHSTRP0 = 0x0020D7A2` / `ME 9.1.30.1008`), `IT8772E`, 16 MB SPI, `IntelSetup = 0x17A4`, `Setup = 0x5E`. Removed legacy `Ser8989_DXETurboHack`, rebuilt clean `FV[0]` from `9221315B` and erased dirty `FV[1]`; injected `A134C001 v5.5` (`Tb131A134Dg`) + `A134S3Pei v5.5` (`@0x699670`) + 3-site `sigB` `PpmInitialize` patch; transplanted native `PciBus` ReBAR from `TG-X99G581` relocated to `Setup(0x5E)` linked to `Above 4G`; fixed `GraphicsConsole` & `CsmVideo` Mode 0 `640×480 → 800×600`; synced all 4 default stores (`Setup[0x0A]` kept at stock `0`); bilingual `SimSun 16px` UI (895 glyphs / 0 missing). Ships `TB131ZH` (sweet-spot) and `TB131ZH_DEF` (stock defaults).

---

## 2026-12-26

### 🆕 Added HUANANZHI `X99-4MF V1.0` (102 Boards / 14 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **HUANANZHI X99-4MF V1.0** ([README](Huananzhi-X99-4MF/README_EN.md)): `$FID = X94MF005` (2023-11-20), DDR4, desktop 8-series PCH (`PCHSTRP0 = 0x0020D7A2` / `ME 9.1.30.1008`), `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x7E`. Removed `0x306F2:0x3D` from `FV[2]` (keeping `0x306F1`/`0x406F0`/`0x406F1:0xB000038`, pinned `MPDT` at `0x6AEC30`, updated `FIT`); injected `A134C001 v5.5` (`X94MFA134Dg`) + `A134S3Pei v5.5` + 3-site `sigA` `PpmInitialize` patch; kept stock native `PciBus` ReBAR (`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR); unlocked `Form 0x03F0`/`0x007D`/`0x0381` (`0x007E`/`0x0081` already open); synced all 4 default stores (incl. LZMA-wrapped `9221315B`, `FE612B72 ($SPF)` 13+7 base + v5.5 10 controls, and explicit `0x5B` defaults for `CSM`/`ReBAR`); 3-layer branding + bilingual `SimSun 16px` UI (925 glyphs / 0 missing). Ships `X94MFZH` (sweet-spot) and `X94MFZH_DEF` (stock defaults).
* **Verified `X9AD3010.bin`**: Confirmed the submitted `X9AD3010.bin` (`X99 AD3-V4.5`) is byte-identical to existing [Huananzhi-X99-AD3-V3.0/bak/X9AD3010.bin](Huananzhi-X99-AD3-V3.0/bak/X9AD3010.bin) (SHA-256 `a910fe04...`); no duplicate directory needed.

## 2026-12-24

### ✅ Community Check-in: JGINYUE X99 TITANIUM D4 ATX V1.21 / V1.01

* **JGINYUE X99 TITANIUM D4 ATX V1.21 / V1.01** ([README](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md)): Added a real-hardware check-in from QQ group member **亚** — `E5-2696 v4` + 32 GB DDR4 (4×8 GB / 2400 MHz) + `AMD Radeon RX 580 2048SP` (GPT), `SnowMod-TID4-v5.1` flashed successfully and boots cleanly.
* This update only records the verification report; **no BIOS image changes** — existing users do not need to re-flash.

### 🆕 Added JGINYUE `X99M-G D3/ARGB V2.2` (100 Boards / 14 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **JGINYUE X99M-G D3/ARGB V2.2** ([README](Jingyue-X99M-G-D3-ARGB-V2.2/README_EN.md)): `$FID = X9MG3006` (2025-10-31, clean `原版BIOS` from official archive; stock SMBIOS reports `V2.1`), DDR3, `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x7D` (lower 8 MB IFD+ME shared with `X99M-G D4/ARGB V2.3`). Removed `0x306F2:0x3D` from `FV[2]` (keeping `0x306F1`/`0x406F0`/`0x406F1`, pinned `MPDT`, updated `FIT`); injected `A134C001 v5.5` (`Mg3v2A134Dig`) + 3-site `sigB` `PpmInitialize` patch + `A134S3Pei v5.5`; kept stock native `PciBus` ReBAR; unlocked `Form 0x03F0` and `Form 0x0381` (`Form 0x0081` already open); synced 4-store v5.5 sweet-spot defaults (`Above 4G=1`, `ReBAR=1`, `CSM=0`, `OpROM=UEFI`, `Pkg C-State=C0/C1`, `CPU C6=0`, `PCH DMI ASPM=0`, `PL1 Ovrd=1`, `Auto`, `Tau=56s`, `Core=30mV[-]`, `CLR=20mV[-]`, `SA=0mV[-]`); 3-layer branding + bilingual `SimSun 16px` UI (895 glyphs / 0 missing). Ships `MG3V2ZH` (sweet-spot) and `MG3V2ZH_DEF` (stock defaults).

### 🆕 Added JGINYUE `X99 GAMING8 D3` (99 Boards / 14 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **JGINYUE X99 GAMING8 D3** ([README](Jingyue-X99-GAMING8-D3/README_EN.md)): `$FID = KLX99107` (2019-08-28), DDR3, desktop 8-series PCH (`PCHSTRP0 = 0x0020D783`, `ME 9.1.37.1002`), `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17CA`, `Setup = 0x4E`. Removed `0x306F2:0x43` from `FV[3]` (keeping E5 v4 `0x406F1:0xB000036`, pinned `MPDT`, cleared `FIT[5]`); injected `A134C001 v5.5` (`Gm8d3A134Dg`) + 3-site `sigB` `PpmInitialize` patch; ported native `PciBus` ReBAR from `KLX99109` (`Setup=0x4E`, `Above 4G=0x17`); unlocked hidden menus and expanded `.rsrc` to insert `Form 0x0081` with full `$SPF` sync (2,111 `ControlPtr`s, `IfrInfo` `206992->207007`); synced 4-store defaults and active `FV[1]` NVRAM tails; 3-layer branding + `SimSun 16px` bilingual localization (903 glyphs / 0 missing). Ships `GM8D3ZH` (sweet-spot) and `GM8D3ZH_DEF` (stock defaults).

### 🆕 Added HUANANZHI `X99-QD4 V3.0` & Renamed V1.0 Directory (98 Boards / 13 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **HUANANZHI X99-QD4 V3.0** ([README](Huananzhi-X99-QD4-V3.0/README_EN.md)): Official `X99-QD4 V0.1 693H 24-03-09` stock BIOS (`bak/QD4V01.bin`, `$FID = H81X9903`, DDR4, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x53`). Byte-level diff confirms it shares `$FID` with V1.0 and matches IFD+ME (first 8 MB), NVRAM, FIT, microcode, and 264/266 FFS modules — only `$SGN$` (`03/09/2024 Ver: X99-QD4 693H`) and static SMBIOS (`V0.1 693H`) differ. Preserves stock IFD/ME, `$SGN$`, SMBIOS, and stock `PpmInitialize` (avoids 1.2 GHz clock-lock), and injects V3.0-specific `SnowModBrandDxe v5.5`, `A134C001 v5.5`, `A134S3Pei v5.5`, `SnowModGopLogoDxe`, and same-source native ReBAR `PciBus`. Localized with `SimSun 16px` (0 missing glyphs), shipping sweet-spot + `_DEF` builds (`UEFIExtract` 0 warnings).
* **Directory Rename**: Renamed `Huananzhi-X99-QD4` to `Huananzhi-X99-QD4-V1.0` ([README](Huananzhi-X99-QD4-V1.0/README_EN.md)), keeping existing image filenames (`QD4ZH*.ROM`/`_8M.bin`) and Release tag (`X99-QD4-V1.0`) backwards-compatible, and synced `common/boards.json`, `shared_fid_groups["H81X9903"]`, CI workflow, and all repo references.

### 🆕 Added ASRock `X99 Extreme3` Programmer-Only Custom Build (98 Boards / 14 Brands)

* **ASRock X99 Extreme3 (`BIOS 3.70`)** ([README](ASRock-X99-Extreme3/README_EN.md), Discussion #72 `@ouioouiouio`): `$FID = A1219`, **non-standard 14 MB BIOS IFD layout** (`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + `BIOS 14 MB`), SPI programmer 16 MB full-chip flash only (no `_8M.bin` or Windows `fptw64` script; never use Instant Flash). Preserves stock ASRock UI/Logo and `PciBus`; removes `0x000306F2` from `FV[2]` (keeping E5 v4 `0x0406F1` rev `0xB00002A`, pinned `MPDT` & synced `FIT`); injects `A134C001 v5.5` (`IntelSetup = 0x17C7`), custom 3-site ASRock `PpmInitialize` patch (`0x2330/0x336B/0x363A`), `ReBarDxe` (with `ReBarState.exe`), and `SnowModBrandDxe v5.5` (`A134S3Pei` omitted due to 0 B free in `FV[2]`). Ships `ASRX99E3.ROM` (sweet-spot) and `ASRX99E3_DEF.ROM` (stock defaults); `UEFIExtract` 0 warnings.

## 2026-12-23

### 🆕 Added Koenao `ZX-DU99D4 V1.41` Dual-Socket Board (97 Boards / 13 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **Koenao ZX-DU99D4 V1.41** ([README](Koenao-ZX-DU99D4-V1.41/README_EN.md)): Built on CH341 16 MB full backup (`(09/11/2024)ZX-DU99D4 V1.4`, `$FID = DU994400`), dual-socket DDR4, C612 / `SPS 3.1.3.38`, `IntelSetup = 0x17C5`, `Setup = 0x4E`, no `$SPF`. Stock `PciBus` kept byte-identical (native ReBAR bound to `Setup[0x15]/[0x16]`). Removed `0x306F2` from `FV[3]` keeping E5 v4 `0x406F1` (`0xB00002E`), pinned `MPDT` & synced `FIT`. Injected `A134C001 v5.5` + dual-socket `Du99MpAll v5` + `A134S3Pei v5.5` + 3-site `sigB` `PpmInitialize` patch + `SnowModBrandDxe v5.5` + `SnowModGopLogoDxe` (`AMITSE` `.rsrc` banner preserved untouched). Localized with **`900` glyphs / `0` missing**, shipping sweet-spot + `_DEF` builds (`UEFIExtract` 0 warnings).

### 🔧 Fixed `ANGXUN X99-P3 V5.23` DDR3 Pre-Check + Added `X99-P3 V1.6` & `V9.01` (96 Boards / 13 Brands)

* **Fixed `Angxun-X99-P3-V5.23` pre-check** ([README](Angxun-X99-P3-V5.23/README_EN.md)): Corrected `expected_memory` from `DDR4` to `DDR3` in `common/boards.json` and `FLASH_WINDOWS_AXP3_BIOS_ONLY.bat`, and added cross-chipset guards blocking `V1.x`/`V9.x`/`P32`/`P33`/`P3X`.
* **ANGXUN X99-P3 V1.6** ([README](Angxun-X99-P3-V1.6/README_EN.md)): Official `X99-P3V1.6_010_2026-3-11.rar`, `$FID = X99P3010`, DDR3, desktop 8-series PCH / `ME 9.1`, `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x7E`. Keeps stock native ReBAR, adds `A134C001 v5.5` + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch + `SnowModBrandDxe v5.5` + static Logo, `899` glyphs / `0` missing; never cross-flash with `V5.23`/`V9.01`.
* **ANGXUN X99-P3 V9.01** ([README](Angxun-X99-P3-V9.01/README_EN.md)): Official `X99-P3V9.01_002_2025-11-19.rar`, `$FID = X99P3002`, DDR3, desktop 8-series PCH / `ME 9.1`, `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x7D`. Keeps stock native ReBAR, adds `A134C001 v5.5` + `A134S3Pei v5.5` + 3-site `PpmInitialize` patch + `SnowModBrandDxe v5.5` + static Logo, `896` glyphs / `0` missing, `UEFIExtract` `0` warnings; never cross-flash with `V5.23`/`V1.6`.

### 🆕 Added 3 Motherboards (94 Boards / 13 Brands, Unified on `SnowMod-X99BIOS v5.5`)

* **TG-X99G581** ([README](TG-X99G581/README_EN.md), Discussion #71 `@cqwoo`): `$FID = X99H8816`, `H6.1` (`2022-11-02`), `ME 9.1.30.1008`, 16 MB SPI, `IntelSetup = 0x17A4`, `Setup = 0x6C`. Ported native ReBAR `PciBus` from `Jingyue-X99M-H-D3` (reusing `Above 4G`), enabled `Quiet Boot`, `905` glyphs / `0` missing. Shares `$FID` with `Jingyue-X99M-H-D3` / `TITANIUM D3/D4 V1.21` — never cross-flash!
* **ANGXUN X99-QD3 V2.0** ([README](Angxun-X99-QD3-V2.0/README_EN.md), Bilibili `AngelDiDi777`): official `X99-QD3-V2.0_003_2026-10-13`, `$FID = X9QD3003`, DDR3, C612 / `SPS 3.1.3.72`, `NCT5532D`, 16 MB SPI, `IntelSetup = 0x17EC`, `Setup = 0x7E`. Kept stock native ReBAR (`Setup[0x48]/[0x49]`), `924` glyphs / `0` missing. Never cross-flash with `X99-QD4` or other revisions.
* **EVGA X99 FTW K (`151-BE-E097`)** ([README](EVGA-X99-FTW-K/README_EN.md), Bilibili `不要踩井盖儿`): official `E097_flashtool_208.zip` (BIOS `2.08`, `2019-06-28`), `$FID = 1ASUX208`, DDR4, `ME 9.1.35.1006`, 16 MB SPI, `IntelSetup = 0x17CB`, `Setup = 0x27A`, no `$SPF`. Applied custom 3-site `PpmInitialize` anti-overwrite patch (`0x20DC/0x337F/0x364E`), kept stock `PciBus` safely (`disp32 [rsi+0x1E0]`), injected `SnowModBrandDxe v5.5` + `SnowModGopLogoDxe` (`AMITSE` banner resides inside `.rsrc` and was left untouched), `935` glyphs / `0` missing. Never cross-flash with `151-HE-E997` or other EVGA models.
* All 3 boards ship sweet-spot + `_DEF` companion builds (6 × 16 MB `.ROM` + 6 × `_8M.bin`), passing `UEFIExtract` (0 warnings), `x99_rom_inspect.py verify` (7/7 `[PASS]`), `x99_bios_localize.py verify` (all `[PASS]`), and independent `dsh --readonly` audit.

### ✅ Community Check-ins (Bilibili Comments): 5 New Real-Hardware Check-ins across 4 Boards

* **JGINYUE X99M-G D4/ARGB V2.3** ([README](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md)): two new check-ins — Bilibili user [你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952), 12-22 07:39: "successfully booted after flashing yesterday" (previously reported not finding the overclock master switch); [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185), 12-23 16:44: "All good now, power readings display normally".
* **ANGXUN X99-XD3** ([README](Angxun-X99-XD3/README_EN.md)): Bilibili user [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016), 12-22 21:35: "Angxun XD3 succeeded"; followed up at 23:59 about high voltage and AVX2 throttling.
* **HUANANZHI X99-TF V3.0** ([README](Huananzhi-X99-TF-V3.0/README_EN.md)): Bilibili user [脑容量](https://www.bilibili.com/video/BV1bi1RzKEr2#reply327849167456), 12-23 09:06: "2696v4 tuned — OK now, turbo frequency normal".
* **KOENAO / MACHINIST X99Z V102** ([README](Koenao-X99Z-V102/README_EN.md)): Bilibili user [黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001), 12-23 19:02: "flashed and usable", asked whether the core-disable feature is gone after flashing (couldn't find it after searching).
* This update only refreshes verification status and notes; **no BIOS image changes** — existing users do not need to re-flash.

---

### 🚀 Full-Repo Upgrade: All 91 Boards Unified on `SnowMod-X99BIOS v5.5`

* **Scope**: All **91 motherboards** (**186 `_8M.bin` images, 178 paired 16 MB `.ROM` files**, excluding 4 pure-8MB BIOS boards, covering both sweet-spot and `_DEF` variants) upgraded to **`SnowMod-X99BIOS v5.5`** (`A134C001 v5.5` + `A134S3Pei v5.5` + dual-socket `X99MpAll v5.5` + `SnowModBrandDxe v5.5`, build date `12/23/2026`).
* **Core engine improvements**:
  * **Direct `MSR 0x150` OC Mailbox takeover for unlocked XE / 16xx v3 CPUs**: Fixes stock `OcInit` skipping non-CRB X99 boards. When `ocBins == 7` (E5-1650/1660/1680 v3, i7-5xxx), `A134C001 v5.5` and `A134S3Pei v5.5` directly program `MaxOcRatio`, Fixed Override voltage, and `[+]`/`[-]` offsets (unified `0x50`/80x bound), while preserving stock / per-core `XE Ratio Limit` when `Core Max OC Ratio = 0` (see [docs/E5_16XX_V3_OC_GUIDE.md](docs/E5_16XX_V3_OC_GUIDE.md)).
  * **`MSR 0x601 <= 2040` (255 A) clamp & dual-socket mirror**: Prevents VR12.5 SVID overflow and POST `92` hangs when `2048` is entered, and mirrors `MSR 0x601` to Socket 1 in `X99MpAll v5.5`.
  * **`SmOcSnap` 56 B BS|RT runtime snapshot**: Enables read-only Windows verification via `tools/SNOWMOD_OC_CHECK.bat` (now bundled in `build-flash-kits.yml`).
* **v5.5 4-store sweet-spot defaults (non-`_DEF` images only; `*_DEF` stays stock)**: `Package C State = C0/C1 (0)`, `PL1 Ovrd = Enabled (1)`, `PL1/PL2 = Auto (1.2x/1.4x TDP)`, `PL1 Tau = 56s`, `Core -30 mV`, `CLR -20 mV`, `SA 0 mV`. Also improved tight-FV in-place replacement in `tools/converge_roms.py` (`nice_len=273`, adjacent `FFS_PAD` coalescing, and PAD-slot fallback relocation).
* **Community verification credits**: Promoted [HUANANZHI X99-AD4 V2.3](Huananzhi-X99-AD4-V2.3/README_EN.md) to `✅ Community-tested` (thanks to **陈 2698bv3-昂讯xd4**), and thanks to **精粤X99 GAMING D4/ARGB E5 1650V3** for assisting with `E5-1650 v3` testing on [JGINYUE X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md).
* **Verification**: 186/186 images passed DEPEX, FIT, microcode, `$SPF`, NVRAM, DXE, localization (Chinese variants), `SmOcSnap`, `A134S3Pei` PE CheckSum, and v5.5 4-store checks; `audit_convergence.py` reported **0 anomalies across 91 boards**.
* **Re-flash advice**: Recommended for E5-16xx v3 / XE users or users wanting v5.5 sweet-spot defaults & `SmOcSnap`; optional for already-stable E5-26xx v3 users.

---

## 2026-12-22

### ✅ Community Verification: `Huananzhi-X99-TF-V7.0` Promoted to `Community-tested` & Boot Logo Fix

* **HUANANZHI `Huananzhi-X99-TF-V7.0` verified on real hardware** (thanks to lcz.me user [Pitt](https://lcz.me/topic/3799/16) in [分享一个B站挺火的X99-TF 定制BIOS](https://lcz.me/topic/3799/16) for real-hardware testing and helping troubleshoot and verify the boot logo issue).
* **Boot logo fix (commit `3a126c6`)**:
  * Removed the nested `05CA020B` stock logo on `Huananzhi-X99-TF-V7.0` to resolve custom boot logo display issues.
  * Audited and replaced stock static logos across **21 boards** repo-wide (added `tools/inject_static_logo.py`).
* **Re-flash advice**: This docs update only syncs the community verification status; existing users only need to re-flash if they want the updated boot logo display.

### ✅ Community Verification: `HSGM-X99-YF3` Promoted to `Community-tested` & Repo-Wide Microcode Bypass Advisory Update

* **HSGM `HSGM-X99-YF3` verified on real hardware** (thanks to QQ group member **小手不要抖**):
  * Verified `E5-2696 v3` (12C/24T) hits stable all-core `3.7 GHz` turbo without enabling the Windows microcode bypass, and the `1N` Command Timing patch works as expected.
  * Confirmed across both old and new BIOSes that enabling `WIN10_11_MCUPDATE_TOGGLE.bat` increases memory latency from ~**`71–71.9 ns`** to **`83 ns`** (+~`11–12 ns`).
* **Repo-wide docs, scripts, and diagnostic advisory updated**:
  * Updated root `README.md` / `README_EN.md`, board `README.md` / `README_EN.md` files, all 91 `WIN10_11_MCUPDATE_TOGGLE.bat` scripts, and `tools/SNOWMOD_DIAG.bat` to recommend: **check CPU-Z / HWiNFO first — skip the microcode toggle if all-core turbo is already active; run it only if turbo fails to activate**.
  * Verification status, documentation, and helper script prompt update only — no BIOS image changes, existing users do not need to re-flash.

### 🔧 Eliminated All Hidden BIOS Menus Across the Repo (20 Boards: Unlocked `0x03F0`/`0x007D`/`0x007E`/`0x0381` & Restored `0x0081`) + 7 Boards Upgraded to `SnowMod-X99BIOS v5.4`

* **Root cause**: User feedback reported hidden overclocking menus on `Jingyue-X99M-G-D4-ARGB-V2.3`. A full 91-board scan (all variants) identified **20 boards** with remaining locked menus or missing `Form 0x0081` entries:
  * **`0x03F0` (OverClocking Feature) + `0x007D`/`0x007E`/`0x0381` locked (3 boards)**: `Jingyue-X99M-G-D4-ARGB-V2.3`, `Koenao-X99E3-V1.4` (`U64(1) → U64(0)`), and `Huananzhi-X99-BD4-V1.35` (`TRUE → FALSE`).
  * **`0x007D` (Page Policy) / `0x007E` (Memory Training) / `0x0381` (XE Ratio Limit) locked (10 boards)**: `Angxun-X99-2D3-V1.0`, `HSGM-X99-CF4`, `HSGM-X99-PF4`, `Huananzhi-X99-TF-V7.0` (in-place LZMA BT4 zero-relocation fit), `Jingyue-X99-9D3`, `Jingyue-X99-TITANIUM-D3-V1.21`, `Jingyue-X99M-GAMING-D4-ARGB`, and `Koenao-X99-KLX99115` (`TRUE → FALSE`); `HSGM-X99-S680` and `Koenao-X99Z-V102` (`EQUAL(1,1) → EQUAL(0,1)`; `Koenao-X99-EV3-V1.23` was already `NOT_EQUAL(1,1)` = unlocked).
  * **`0x007D`/`0x007E`/`0x0381` locked AND `Form 0x0081` missing (2 boards)**: `Huananzhi-X99-CH8-V3.0` and `Jingyue-X99-GAMING9`.
  * **Missing `Form 0x0081` (Memory Timings & Voltage Override) `EFI_IFR_REF` + `$SPF` entry (4 boards)**: `Jingyue-X99I-SERVER`, `Jingyue-X99M-D-D3`, `Juxieshi-X99-MR9D-PLUS-V2.1`, and `Koenao-ZX-D3M-V1.2`.
* **Upgraded to `SnowMod-X99BIOS v5.4`**: Upgraded the 7 non-v5.4 boards (`Huananzhi-X99-BD4-V1.35`, `HSGM-X99-S680`, `Koenao-X99-EV3-V1.23`, `Jingyue-X99I-SERVER`, `Jingyue-X99M-D-D3`, `Juxieshi-X99-MR9D-PLUS-V2.1`, `Koenao-ZX-D3M-V1.2`) to **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`** (`12/22/2026`), and synced `A134C001 v5.4`, `A134S3Pei v5.4` (and dual-socket `2D3V10MpAll v5.4`) across all 20 boards.
* **Verification**: All 40 `_8M.bin` and 40 `.ROM` images (primary + `_DEF`) passed `x99_rom_inspect.py verify`, `UEFIExtract_win64.exe` (0 warnings), `$SPF` integrity, DXE audit, localization, and `outer DXE_DEPEX` preservation; full 91-board re-scan confirmed **0 locked, 0 missing**.

### ⚡ Upgraded HUANANZHI `X99-TF V3.0` to `SnowMod-X99BIOS v5.4` and Unified Naming (formerly `V3R`)

* **Upgrade & Rename**: Unified the hardware-verified baseline board from `Huananzhi-X99-TF-V3.0-ReBAR-Native` (`V3R`) to **`Huananzhi-X99-TF-V3.0`** (images `TFZH_V30.ROM`, `TFZH_V30_8M.bin`, `TFZH_V30_DEF.ROM`, `TFZH_V30_DEF_8M.bin`, flash scripts `FLASH_WINDOWS_V30_*.bat`, Release tag `X99-TF-V3.0`, diagnostic variable `TFV30A134Dg`), and upgraded to **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`** (`SnowMod-TF-V30-v5.4`, `12/22/2026`).
* **Features**: XE / 16xx v3 (`ocBins == 7`) OC bypass for `0x1AD..0x1AF` and `OC_LOCK`, direct `MSR 0x601` PP0 current limit control, and removal of the `-110 mV` artificial undervolt cap (keeping the OC Mailbox 11-bit overflow guard `<= 1000 mV`), while preserving the native ReBAR `PciBus` engine and proven `V3.0` hardware base.
* **Verification**: Both `.ROM` images passed `x99_rom_inspect.py verify` (`$FID=G3X99916`, `FIT ok`, `MPDT=True`), `x99_bios_localize.py verify` (`965` glyphs, `0` missing), `outer DXE_DEPEX` preservation, XIP base (`0xFFE93768`), and PE CheckSum checks.

### ⚡ Upgraded 7 `FormId: 0x3F0`-Unlocked Boards to `SnowMod-X99BIOS v5.4`

* **Scope**: Of the 11 boards from the `FormId: 0x3F0` unlock batch, `MGD4A`, `HSGM-X99-CF4`, `HSGM-X99-PF4`, and `Koenao-X99-KLX99115` were already on `v5.4`; this upgrades the remaining **7 `v5.1` boards** (**14 `.ROM` + 14 `_8M.bin`**) to **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`** (`12/22/2026`): `Angxun-X99-2D3-V1.0`, `Huananzhi-X99-CH8-V3.0`, `Huananzhi-X99-TF-V7.0`, `Jingyue-X99-9D3`, `Jingyue-X99-GAMING9`, `Jingyue-X99-TITANIUM-D3-V1.21`, and `Koenao-X99Z-V102`.
* **Features**: XE / 16xx v3 (`ocBins == 7`) OC bypass for `0x1AD..0x1AF` and `OC_LOCK`, direct `MSR 0x601` PP0 current limit control, and removal of the `-110 mV` undervolt cap (keeping the OC Mailbox 11-bit overflow guard `<= 1000 mV`), while preserving the `FormId: 0x3F0` unlock.
* **Verification**: 14/14 `.ROM` images passed `x99_rom_inspect.py verify`, `x99_bios_localize.py verify`, `outer DXE_DEPEX` preservation, and PE CheckSum checks; also synced `HSGM-X99-CF4`'s `common/boards.json` brand tag to `v5.4`.

### 🔧 Unlocked Hidden `OverClocking Feature` Menu (`FormId: 0x3F0`) on 11 Boards + `MGD4A` Upgraded to `v5.4`

* **Root cause**: User feedback on `Jingyue-X99M-GAMING-D4-ARGB` (`SnowMod-MGD4A-v5.1`) reported that the overclocking menu was missing under `Intel Platform Setup`. Inspecting `ABBCE13D` (Platform Setup) IFR confirmed that `OverClocking Feature` (`FormId: 0x3F0`) in `FormId: 0x1` was still wrapped by stock `SuppressIf EqIdVal val=0x0`, hiding the entire entry on locked Xeon E5 v3 CPUs.
* **Fix**: Patched the `EqIdVal` byte from `0x00` to `0xFF` (never hidden) across all **11 affected boards** (both sweet-spot and `_DEF` stock-defaults variants, **44 images total**): `Jingyue-X99M-GAMING-D4-ARGB`, `Angxun-X99-2D3-V1.0`, `HSGM-X99-CF4`, `HSGM-X99-PF4`, `Huananzhi-X99-CH8-V3.0`, `Huananzhi-X99-TF-V7.0` (zero-move in-FV `PAD` split), `Jingyue-X99-9D3`, `Jingyue-X99-GAMING9`, `Jingyue-X99-TITANIUM-D3-V1.21`, `Koenao-X99-KLX99115`, and `Koenao-X99Z-V102`. Repo-wide re-scan confirmed **0 remaining** suppressed entries.
* **`MGD4A` upgraded to `SnowMod-X99BIOS v5.4`**: `Jingyue-X99M-GAMING-D4-ARGB` also received `A134C001 v5.4` (XE OC bypass, direct `MSR 0x601` PP0 current limit control, `-110 mV` undervolt cap removed), `A134S3Pei v5.4`, and `SnowModBrandDxe` / `AMITSE` `SnowMod-MGD4A-v5.4` (`12/22/2026`).

### ⚡ Unified HSGM `CF4 / PF4 / PF7 / YF3` to `SnowMod-X99BIOS v5.4`

* **`PF7` (incl. `NATIVE` & `_DEF`) and `YF3` (incl. `_DEF`)** upgraded from `v5.2 / v5.1` to **`A134C001 v5.4` + `A134S3Pei v5.4`** (`Pf7A134Dig` / `Yf3A134Dig`, `SnowModBrandDxe` set to `v5.4` / `12/22/2026`), adding **direct `MSR 0x601` (PP0 ICC current limit) control**, **removal of the `-110 mV` undervolt cap**, and **`XE OC bypass`** (`PL1/PL2` remain `Auto` by default for safety; manual up to `300W / 350W`).
* **`CF4`** already had the `v5.4` engine; aligned its `SnowModBrandDxe` string from `v5.1` to `SnowMod-CF4-v5.4` (`12/22/2026`). **`PF4`** was already full `v5.4`.
* All **10 `.ROM` + 10 `_8M.bin`** images retain the Plan B `UncoreInitPeim` `3N` Command Timing unlock below, passed `x99_rom_inspect.py verify` (10/10 PASS), and triggered GitHub Releases for all 4 boards.

### 🔧 Fixed Factory `UncoreInitPeim` Hardcoded `3N` Command Timing on HSGM `CF4 / PF4 / PF7 / YF3` (Plan B)

* **Root cause**: Community feedback on `HSGM-X99-YF3` reported that selecting `1N / 2N` Command Timing in `Form 0x0081` still booted at `3N`. Disassembly confirmed that **stock `UncoreInitPeim` (`D71C8BA4-4AF2-4D0D-B1BA-F2409F0C20D3`, offset `0x8E261`) hardcoded `mov byte ptr [esi+0x3d5], 3`**, completely ignoring `IntelSetup+0x1245`. A repo-wide audit found all 4 homologous HSGM boards (`HSGM-X99-CF4`, `HSGM-X99-PF4`, `HSGM-X99-PF7`, `HSGM-X99-YF3`) affected (`HSGM-X99-S680` reads `0x1245` properly; this also resolves the underlying root cause for `PF4` [Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68)).
* **Fix (Plan B)**: Patched all **20 images** (10 `.ROM` + 10 `_8M.bin`, including `PF7ZH_NATIVE` and all `_DEF` variants) with a 27-byte `.text` trampoline stub at `0x926C0` jumped from `0x8E261`: **`Auto (0)` (or invalid `>3`) safely falls back to `3N` for compatibility, while manual `1N / 2N / 3N` genuinely takes effect**.
* **Verification & upgrade advice**: All 10 `.ROM` files passed stock first-8 MB byte-identity checks, Capstone disassembly verification, and `x99_rom_inspect.py verify` (0 errors); per-board READMEs and MD5/SHA-256 checksums are synced. **Users who want manual `1N / 2N` Command Timing should re-flash**; users satisfied with `3N` do not need to re-flash.

---

## 2026-12-21

### 🆕 Added `Jingyue-X99M-G-D4-ARGB-V2.3` & `HSGM-X99-PF4` (88 Boards Total)

* **[JGINYUE X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md)**: Built from official stock `X99MG007.bin` (`$FID = X99MG007`, `2025-10-31`, `NCT5532D`); removed `0x306F2` while preserving `0x406F1`/`MPDT`/`FIT`, injected `A134C001 v5.4` + 3-site `PpmInitialize` + `A134S3Pei`, kept stock native ReBAR `PciBus` (`0x47/0x48` enabled on sweetspot), 3-layer branding + `SimSun 16px` 0-missing-glyph Chinese UI + `_DEF` companion.
* **[HSGM X99-PF4](HSGM-X99-PF4/README_EN.md)** ([Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68)): Built from community stock `HSGM_PF4.rom` (`$FID = G3X99911`, `2021-06-28`, shared FID with `PF7`/`YF3`); restored the missing `Form 0x0004 -> Form 0x0081` entry and synced `$SPF` (2,112 shifted pointers + `CONTROL_INFO` + `PageParentID`) to unlock `Command Timing (1N/2N/3N)`, `CAS Latency`, and memory voltage; verified `ECC Support (0x11FF)` is unlocked (default `Auto`); transplanted verified same-source `YF3` native ReBAR `PciBus` (`0x53` / `0x1E/0x1E`); injected `A134C001 v5.4` + 3-site `PpmInitialize` + `A134S3Pei`, 3-layer branding, `SimSun 16px` 0-missing-glyph Chinese UI, and `_DEF` companion.
* **Status**: Both `⚠️ Untested`; all 4 images passed `x99_rom_inspect.py verify`, `x99_bios_localize.py verify`, and `UEFIExtract`.

### 🆕 Added `Jingyue-X99-GAMING9` (86 Boards Total)

* **Stock baseline**: Built from the clean factory restore image `JGINYUE_X99M.bin` inside JGINYUE's official `2024-06-22` archive (`id/64`; the two older links are 404). Unique `$FID = X9GM9001` (`2023-02-10`), genuine **C612** (`PCHSTRP0=0x41209783`, `SPS 3.1.3.72`), `NCT5532D`, ATX `V2.0` (`DDR3/DDR4`), `Setup=0x7D` / `IntelSetup=0x17CB`.
* **Key mods (`SnowMod-GM9-v5.1`)**: Removed `0x306F2:0x3D` while preserving E5 v4 `0x406F1:0xB000038`, `MPDT`, and `FIT`; injected `A134C001 v5.1` (`Gm9A134Dig`) + 3-site `PpmInitialize` (`sigB`) + `A134S3Pei`; stock `PciBus` (`0x7F79`) matches `MR9D-PLUS-V2.1` byte-for-byte (no native ReBAR), so transplanted `F8D-V2.0` native `PciBus` bound to `Above 4G` offset `0x48`; unlocked 2 hidden `Platform` IFR checks; synced 4-way sweet-spot defaults (`FV[0]` + LZMA `9221315B` + `$SPF` + `IFR`, including inverted `Overclocking Lock = Disabled` at `0x13DC=1`, plus `_DEF` companion); 3-layer branding (`AMITSE` pre-`.rsrc` banners, `SnowModBrandDxe`, `SnowModGopLogoDxe`) + `SimSun 16px` bilingual localization (915 glyphs, 0 missing, 0 blacklist hits). All 4 images passed `x99_bios_localize`, `x99_rom_inspect`, and `UEFIExtract` (0 warnings).
* **Status**: `⚠️ Untested` ([details](Jingyue-X99-GAMING9/README_EN.md)).

### ✅ Community Check-in: JGINYUE `Jingyue-X99M-GAMING-D4-ARGB` Promoted to `✅ Community-tested`

* **JGINYUE `Jingyue-X99M-GAMING-D4-ARGB` promoted to `✅ Community-tested`** ([README](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md)): GitHub user [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) check-in (`E5-2690 v3` + 2×8GB DDR4-2400 (DIMM_B1 / D1) + Intel Arc A770, Windows 11 26200 UEFI, Sweet-Spot Default / `_DEF` Stock Defaults): booted normally, full-load all-core 3.5 GHz (% Processor Performance 134.6%), GPU-Z Resizable BAR enabled; also reported post-flash RAPL power-reading anomalies (PKG 1.5W / DRAM 7.7W) and PawnIO MSR read `0xC0000096`.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### ✅ Community Check-in (Bilibili comments): KOENAO / MACHINIST X99Z V102, ANGXUN X99-DS3 V4.0, JGINYUE X99M-G D4/ARGB V2.3 Promoted to `✅ Community-tested`

* **KOENAO / MACHINIST X99Z V102 promoted to `✅ Community-tested`** ([README](Koenao-X99Z-V102/README_EN.md)): Bilibili user [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) comment at 12-21 21:34: flashed, no issues so far (previously reported missing `_DEF` ReBAR option passed after the update).
* **ANGXUN X99-DS3 V4.0 promoted to `✅ Community-tested`** ([README](Angxun-X99-DS3-V4.0/README_EN.md)): Bilibili user [DPP8425](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323820049297) comment at 12-21 14:49: succeeded, −100 mV stable.
* **JGINYUE X99M-G D4/ARGB V2.3 promoted to `✅ Community-tested`** ([README](Jingyue-X99M-G-D4-ARGB-V2.3/README_EN.md)): Bilibili user [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) reported success at 12-21 20:03 (only low power readings); corrected the board to JGINYUE X99M-G D4/ARGB at 22:38 (official `id/302`).
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

## 2026-12-20

### 🔧 Fix `Koenao-X99Z-V102` Hidden `PCI Subsystem Settings` (Above 4G Decoding) Submenu

* **Root cause**: In `Koenao-X99Z-V102` (`Setup` module `899407D7-99FE-43D8-9A21-79EC328CAC21`), the `Form 0x2712` (`Advanced`) goto entry targeting `Form 0x272D` (`PCI Subsystem Settings`, containing `Above 4G Decoding @ Setup[0x3A]`) was wrapped in a stock `SUPPRESS_IF (UINT64(1) == UINT64(1))`, preventing `_DEF` stock-default users from manually enabling `Above 4G Decoding` in BIOS Setup.
* **Fix**: Patched the `SUPPRESS_IF` condition at `0x8FA4` to always-false (`UINT64(1) == UINT64(0)`), rebuilt `X99ZZH_8M.bin` / `X99ZZH.ROM` and `X99ZZH_DEF_8M.bin` / `X99ZZH_DEF.ROM`, synced README/manifest checksums, and verified all builds with `x99_rom_inspect.py verify`, `x99_bios_localize.py verify`, and `UEFIExtract` (0 warnings).
* **Re-flash advice**: Recommended for `_DEF` users who need manual `Above 4G Decoding` access; optional for sweet-spot users whose native ReBAR is already active.

### 🆕 Batch Added 7 Unique-`$FID` Motherboards (85 Boards Total) & 12-Request Binary Dedup

* **Deduplication**: Verified all 12 community-supplied stock dumps; excluded 5 duplicates/already-covered entries (`Juxieshi-X99-K9-D3` matches `X9XK9007` SHA-256 byte-for-byte, `Jingyue-X99-TITANIUM-D3-V1.21` `id/81` matches `X99H8816` byte-for-byte and `id/65` holds older builds, `Angxun-X99-DS3-V4.0` matches version/date, `Jingyue-X99M-PLUS-V1.0` already exists with dead link, `Jingsha-X99-D8I` is explicitly covered by `D8I-PLUS`).
* **7 new boards (`SnowMod v5.1`, `A134C001 v5.1` + 3-site `PpmInitialize` + `A134S3Pei`, 3-layer `AMITSE`/`SnowModBrandDxe`/`SnowModGopLogoDxe` branding, `SimSun 16px` 0-missing-glyph bilingual UI, `_DEF` companion; all 14 images passed `x99_bios_localize`, `x99_rom_inspect`, and `UEFIExtract` 0 warnings; all currently ⚠️ untested)**:
  * **[aigo X99M D4 MAX V1.0](Aigo-X99M-D4-MAX-V1.0/README_EN.md)** (`$FID = X9MDM001`, `2024-06-05`, C612, native stock ReBAR, S3 enabled)
  * **[KOENAO ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README_EN.md)** (`$FID = 99D3M005`, `2023-10-25`, 8-series `0x0020D783`, native stock ReBAR, no stock S3 option)
  * **[MACHINIST X99-MR9D PLUS V2.1 (ALC897)](Juxieshi-X99-MR9D-PLUS-V2.1/README_EN.md)** (`$FID = X9D48002`, `2022-06-25`, C612, transplanted `F8D-V2.0` native ReBAR bound to `0x48`, S3 enabled)
  * **[HUANANZHI X99-CD3 GAMING V1.0](Huananzhi-X99-CD3-GAMING/README_EN.md)** (`$FID = X9CDG002`, `2025-02-12`, C612, native stock ReBAR, no stock S3 option; **do not flash CD4 `X9CD4002`**)
  * **[JGINYUE X99I-SERVER](Jingyue-X99I-SERVER/README_EN.md)** (`$FID = X990A006`, `2022-04-26`, 8-series `0x0020D783`, transplanted & relocated `F8D-V2.0` native ReBAR `Setup=0x87/+7/+8` bound to `0x50`, S3 enabled)
  * **[JGINYUE X99M-D D3 V1.0](Jingyue-X99M-D-D3/README_EN.md)** (`$FID = X99VG002`, `2023-10-27`, 8-series `0x0020D7A2`, native stock ReBAR, unlocked `OverClocking Feature` `Uint64 1`, no stock S3 option)
  * **[ANGXUN X99-XD4 V2.12](Angxun-X99-XD4-V2.12/README_EN.md)** (`$FID = X9XD4006`, `2026-06-05`, C612, native stock ReBAR, no stock S3 option; standalone entry preserving `V2.0 X9XD4001`)

### 🆕 New Board: `Koenao-X99Z-V102` (78 Boards Total) & Discussions #58/#59/#62 Audit/Dedup

* **New board ([Discussion #58](https://github.com/snow930/SnowMod-X99BIOS/discussions/58))**: **[Koenao / MACHINIST X99Z V102](Koenao-X99Z-V102/README_EN.md)** (`$FID = C612RD23`, SMBIOS `MACHINIST X99Z V102 / C612RD24`, `2020-11-02`, verified non-C612 `ME 9.1.37.1002`, `NCT5532D`). Ships `SnowMod v5.1` (`A134C001 v5.1` + 3-site `PpmInitialize` + `A134S3Pei`), ported `HSGM-X99-S680` native ReBAR `PciBus` (stock `68,704 B` byte-identical, bound to `Setup[0x3A]`), 18 hidden menu unlocks, LZMA-wrapped `9221315B` nested `StdDefaults` sync, `SnowModBrandDxe` + `SnowModGopLogoDxe` (`5A90D302`), `SimSun 16px` `885`-glyph 0-missing-glyph bilingual UI, and `_DEF` companion.
* **Dedup ([Discussion #59](https://github.com/snow930/SnowMod-X99BIOS/discussions/59))**: `JGINYUE X99M PRO D3` stock `JGINYUE_X99M.bin` (`$FID = X9MP2009`, `06/15/2022`, MD5 `1F7E630B4FFB5C9D8C18561857261495`) is **100% byte-identical** to [`Jingyue-X99M-PLUS-D4-V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README_EN.md); annotated compatibility instead of duplicating.
* **Dedup ([Discussion #62](https://github.com/snow930/SnowMod-X99BIOS/discussions/62))**: `MACHINIST X99-K9 D4 V5.1` official `X9XK9007.bin` (`2023-12-25`, MD5 `42937D6AF595DC84F233E61255004DC5`) matches [`Juxieshi-X99-K9-D3`](Juxieshi-X99-K9-D3/README_EN.md) on **309/310 FFS modules** (only `DAF4BF89` SMBIOS model string differs; identical first 8MB IFD/SPS); cross-referenced on both `K9` and `K9-D3` READMEs.

### ✅ Community Check-in: JGINYUE `Jingyue-X99-TITANIUM-D4-V1.21` (V1.01 Compatible) Promoted to `✅ Community-tested`

* **JGINYUE `Jingyue-X99-TITANIUM-D4-V1.21` promoted to `✅ Community-tested`** ([README](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md)): GitHub user [Zhyupe2468](https://github.com/snow930/SnowMod-X99BIOS/discussions/61) check-in (V1.01 stock board cross-flashed cleanly with identical `$FID = X99H8816` and ME checksum; `E5 2690 v3` + DDR4 12G (8+4) + GT 720/P106-100, Sweet-Spot Default booted, dynamic all-core 3.5 GHz, IA `-60 mV` / CLR `-50 mV` / SA `-30 mV` stable; `Above 4G` enabled, keep CR 2T for mixed RAM).
* Verification status & V1.01 compatibility note only — **no BIOS image changes**; existing users do not need to re-flash.

### 🆕 New Board Support: JGINYUE `Jingyue-X99M-PLUS-D3-ARGB` (77 Boards Total)

* **New board**: **[JGINYUE X99M-PLUS D3 ARGB](Jingyue-X99M-PLUS-D3-ARGB/README_EN.md)** (`$FID = X9MP2016`, SMBIOS `X99M PLUS D3/ARGB` / `V5.31` / `2024-03-22`, single-socket quad-channel DDR3, non-C612 8-series desktop PCH Intel ME `9.1.30.1008`, 6×5V 3-pin ARGB; no stock S3 sleep module, S3 stays disabled).
* **Key features**: `SnowMod v5.1`, `A134C001 v5.1` (`IntelSetup = 0x17CB`, `Sm17CBA134D`) + 3-site `PpmInitialize` anti-overwrite patch, stock native `PciBus` ReBAR (out-of-the-box on Sweet-Spot, no `ReBarState.exe`), hidden OC/C-State menu unlocks, precision `0x306F2` removal preserving E5 v4 `0x0406F1 rev 0x0B000038` and trailing `MPDT`, `FV[0] StdDefaults` + `9221315B` + IFR default sync, `SnowModBrandDxe` + `SnowModGopLogoDxe` (exact-size `PAD` replacing `7BB28B99`), `SimSun 16px` 900-glyph 0-missing-glyph bilingual UI, and `_DEF` stock-defaults companion.

### 🐛 Dual-Socket Fix & Folder Rename: `Angxun-X99-2D3` (V1.02) Adds `2D3MpAll` Companion DXE & Fixes Labeling

* **Root cause**: Binary comparison confirmed `Angxun-X99-2D3-V1.0` (`$FID = X92D3002`, `2025-05-06`) and the former `Angxun-X99-2D3-V1.02` (renamed to **`Angxun-X99-2D3`** with `V1.02` noted in docs, `$FID = X92D3006`, `2026-07-08`) share an identical 8 MB IFD/ME region (C612 / `SPS 3.1.3.72`) and identical 310 FFS modules — two official BIOS revisions of the same **dual-socket X99-2D3** motherboard. Previously, `V1.02` was mislabeled as single-socket (`sockets: 1`, missing `*MpAll`).
* **Image fix**: Compiled **`2D3MpAll` (`425CA10D`)** from `common/src/X99MpAll.c` (`INTEL_SETUP_SIZE=0x17EC`, `MP_VAR_PREFIX="2D3"`, `MP_ENABLE_SA_CSR=1`) and appended it to both `2D3ZH` sweetspot and `2D3ZH_DEF` stock-defaults images (`audit-ffs 425CA10D`, `x99_rom_inspect verify`, and `UEFIExtract` all pass).
* **Metadata & docs**: Renamed folder `Angxun-X99-2D3-V1.02` → `Angxun-X99-2D3` (`V1.02` kept in descriptions; existing Release tag `X99-2D3-V1.02` preserved to avoid broken links), added to `DUAL_SOCKET_BOARDS`, updated `common/boards.json` & `manifest.json` (`sockets: 2`, `2D3MpAll`, new hashes), and corrected `.bat` pre-check notes and README/matrix wording across both `Angxun-X99-2D3` (V1.02) and preserved early-revision `Angxun-X99-2D3-V1.0` (`X92D3002`).
* **Re-flash advice**: Dual-socket `X99-2D3` (V1.02) users should re-flash the updated build to enable Socket 1 turbo/undervolt/power-limit sync.

## 2026-12-19

### 🆕 Batch Added 7 Motherboards (76 Boards Total, incl. Dual-Socket `Angxun-X99-2D3-V1.0`)

* **New boards (all built on `SnowMod v5.1`, `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden menu unlocks, 4-way default sync incl. `$SPF` & 3-rail `Offset Prefix = [-]`, `SnowModBrandDxe` + `SnowModGopLogoDxe`, `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[JGINYUE X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README_EN.md)** (`$FID = X9MPA005`, `2026-01-13` DDR4, C612 / `SPS 3.1.3.72`);
  * **[JGINYUE X99-9D3 V1.0](Jingyue-X99-9D3/README_EN.md)** (`$FID = X99D3003`, `2025-04-15` DDR3, C612 / `SPS 3.1.3.72`);
  * **[JGINYUE X99 TITANIUM D3 ATX V1.21](Jingyue-X99-TITANIUM-D3-V1.21/README_EN.md)** (`$FID = X99H8816`, `2023-10-16` DDR3, 8-series `ME 9.1.30.1008`);
  * **[HUANANZHI X99-BD4 V1.35](Huananzhi-X99-BD4-V1.35/README_EN.md)** (`$FID = X9BD4006`, `2023-11-18` DDR4, 8-series `ME 9.1.30.1008`);
  * **[HUANANZHI X99-TF V7.0](Huananzhi-X99-TF-V7.0/README_EN.md)** (`$FID = HN368206`, `2026-09-11`, 8-series `ME 9.1.40.1000`);
  * **[HUANANZHI X99-CH8 V3.0](Huananzhi-X99-CH8-V3.0/README_EN.md)** (`$FID = G3X99018`, `2022-08-27` DDR4, AST2300/2400 compatible, 8-series `ME 9.1.40.1000`);
  * **[ANGXUN X99-2D3 V1.0 (Dual-Socket)](Angxun-X99-2D3-V1.0/README_EN.md)** (`$FID = X92D3002`, `2025-05-06` DDR3 dual-socket, C612 / `SPS 3.1.3.72`, `X99MpAll` v5.1 companion DXE).
* **Tooling fixes**: added `Angxun-X99-2D3-V1.0` to `DUAL_SOCKET_BOARDS`, curated all 7 boards in `CURATED_BOARD_META`, and updated `SHARED_FID_GROUPS` (`X99H8816`, `HN368206`) in `tools/board_pipeline.py`.

### ✅ Community Check-in: HUANANZHI `Huananzhi-X99-8M-T-V1.3` Promoted to `✅ Community-tested`

* **HUANANZHI `Huananzhi-X99-8M-T-V1.3` promoted to `✅ Community-tested`** ([README](Huananzhi-X99-8M-T-V1.3/README_EN.md)): GitHub user [qianyexiuci](https://github.com/snow930/SnowMod-X99BIOS/discussions/65) check-in (`E5 2666 V3` + ADATA DDR3 2133MHz 8G×2 (running at 1866MHz) + AMD RX570 4G, Windows 10 22H2 UEFI, Sweet-Spot Default): booted normally, all-core turbo, GPU-Z Resizable BAR enabled.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### 🐛 28 Boards: Default `Core / CLR / SA` Offset Prefix Set to `[-]`; `SnowModGopLogoDxe` Injected on 23 Safe Boards

* **28 boards: default `Core / CLR / SA` offset prefix set to `[-]`**: sets the default `偏移符号` (`Offset Prefix`) for the three voltage-offset rails to `[-]` (negative) so undervolts apply without manually switching the prefix. Boards: `Aigo-X99L-D3`, `Angxun-X99-2D3`, `Angxun-X99-DD31-V1.1`, `Angxun-X99-DD41-V1.0`, `Angxun-X99-P8D3`, `Angxun-X99-XD3`, `Angxun-X99-XD4`, `HSGM-X99-PF7`, `HSGM-X99-YF3`, `Huananzhi-X99-8M-T-V1.3`, `Huananzhi-X99-AD3`, `Huananzhi-X99-BD3`, `Huananzhi-X99-F8D-PLUS-V1.3`, `Huananzhi-X99-F8D-V2.0`, `Huananzhi-X99-QD4`, `Jingsha-X99-D8I-PLUS`, `Jingyue-X99-8D3-2.5G`, `Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`, `Jingyue-X99-TITANIUM-D4-V1.21`, `Jingyue-X99M-GAMING-D3-ARGB`, `Jingyue-X99M-PLUS-D3-V4.0`, `Jingyue-X99M-PLUS-D3-V4.1`, `Jingyue-X99M-PLUS-D4-V5.X`, `Koenao-X99-EV3`, `Koenao-X99-EV3-V1.23`, `Koenao-X99-EV3-V2.0`, `Koenao-X99D4M4`, `Koenao-ZX-X99D3-V1.5`.
* **`SnowModGopLogoDxe` injected on 23 safe boards**: injects the `SnowModGopLogoDxe` (`5A90D302`) adaptive high-resolution boot logo driver on 23 safe boards, with affected images rebuilt and README hashes updated.

### 🐛 16 Boards: Truncated `AMITSE` Strings Restored; `SnowModGopLogoDxe` Injected on 14 Safe Boards; Validator Hardened

* **16 boards: truncated `AMITSE` `en-US` string package restored**: restores the truncated `AMITSE` `en-US` strings (`Enabled` / `Disabled` / `Yes` / `No` core strings restored), with affected images rebuilt and README hashes updated. Boards: `Aigo-X99L-D3`, `Angxun-X99-DS3-V4.0`, `Angxun-X99-DS4-V1.6`, `HSGM-X99-S680`, `Huananzhi-X99-4MT-PLUS-V1.0`, `Huananzhi-X99-8M-T-V1.3`, `Huananzhi-X99-F8D-PLUS-V1.2`, `Huananzhi-X99-T8D-V2.4`, `Huananzhi-X99-TF-V1.0`, `Jingyue-X99M-PLUS-D3-V5.1`, `Jingyue-X99M-PLUS-V1.0`, `Juxieshi-X99-K9-D3`, `Koenao-ZX-X99D3-V1.2`, `Koenao-ZX-X99D3-V1.5`, `Koenao-ZX-X99D3T-V1.01`, `Yingjie-ZX-X99D3M-V2.1`.
* **`SnowModGopLogoDxe` injected on 14 safe boards**: injects the `SnowModGopLogoDxe` (`5A90D302`) adaptive high-resolution boot logo driver on 14 safe boards; `tools/inject_goplogo.py` also pads conflicting `B62EFBBB` OEM badging providers in place and prefers the FV containing `AMITSE`.
* **Validator hardened**: `tools/x99_bios_localize.py` now checks `AMITSE` `en-US` string package integrity (at least 100 strings and the `Enabled` / `Disabled` / `Yes` / `No` core strings).

## 2026-12-16

### 🆕 Batch Added 3 Motherboards (Issues #42 / #55 / #57, 69 Boards Total)

* **New boards (all built on `SnowMod v5.1`, `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden menu unlocks, 4-way default sync, `SimSun 16px` 0-missing-glyph bilingual UI while `T8V70EN*` keeps stock pure-English UI & font, and `_DEF` stock-defaults variants)**:
  * **[HUANANZHI X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README_EN.md)** (Issue #42, `$FID = HN368206`, `2026-09-11` DDR3, non-C612 `ME 9.1.40.1000` family, `NCT6796D`, `FV[0]`/`FV[1]` dirty NVAR cleanup, S3 + `Other PCI devices = UEFI` enabled on Sweet-Spot, **plus bundled pure-English companion images `T8V70EN*` with interactive `[1/2/3/4]` flasher menu**);
  * **[JGINYUE X99-8D4/2.5G Dual-Socket V1.41](Jingyue-X99-8D4-2.5G-V1.41/README_EN.md)** (Issue #55, `$FID = J9984402`, `2024-09-19` DDR4 8-slot dual-socket, genuine C612 `SPS`, `NCT5532D`, cleanly rebuilt on official "mass-production BIOS", `0x306F2` cleanup preserving `FIT`/`MPDT`, `Jy8d4MpAll` dual-socket sync, stock `Setup` lacks S3);
  * **[JUXIESHI MACHINIST X99-V9S](Juxieshi-X99-V9S/README_EN.md)** (Issue #57, `$FID = G796K010`, `2025-09-05` DDR4, non-C612 `ME 9.1.40.1000` family, `FV[0]`/`FV[1]` dirty NVAR cleanup, `0x306F2` cleanup preserving `FIT`/`MPDT`, S3 resume preserved).

## 2026-12-15

### 🐛 JINGSHA `Jingsha-X99-D8I-PLUS` `v5.4`: Complete FV1 NVRAM default tail sync

* **JINGSHA `Jingsha-X99-D8I-PLUS` `v5.4`** ([README](Jingsha-X99-D8I-PLUS/README_EN.md)): Fixes the v5.3 NVRAM default sync gap — the `FV[1]` `Setup` (5 B) / `IntelSetup` (25 B) tails were still stock values (`CSM=Enabled`, `Above4G=Disabled`, `Video=Legacy`) while `FV[0]` and both `StdDefaults` were sweet-spot values, causing boot options to reappear after Restore Defaults but vanish after saving a setting. `v5.4` syncs both FV1 tails to their respective `StdDefaults` (`_DEF` = stock defaults) and bumps the version string to `SnowMod-JSD8I-v5.4` / date `12/15/2026`; all 4 images (16MB+8MB) rebuilt. **v5.3 users should re-flash v5.4 and clear CMOS.** (pending feedback)

### 🆕 Batch Added 2 Dual-Socket C612 Motherboards (66 Boards Total)

* **New boards (both built on `SnowMod v5.1`, `A134C001 v5.1` + `*MpAll` dual-socket sync, 3-site `PpmInitialize` patch, `A134S3Pei`, ported `X99-F8D V2.0` native `PciBus` ReBAR, `0x306F2` microcode cleanup with `FIT`/`MPDT` preserved, `Form 0x0081` & `$SPF` sync, WOL preserved, `SimSun 16px` 921-glyph 0-missing bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[HUANANZHI X99-F8D PLUS V1.2 Dual-Socket](Huananzhi-X99-F8D-PLUS-V1.2/README_EN.md)** (`$FID = X9F8P003`, `2022-12-10` DDR4, C612 `SPS 3.1.3.72`, dual Realtek GbE, `F8dp12MpAll`, stock S3 preserved);
  * **[HUANANZHI X99-T8D V2.4 Dual-Socket](Huananzhi-X99-T8D-V2.4/README_EN.md)** (`$FID = X9T8D003`, `2022-07-12` DDR3, C612 `SPS 3.1.3.72`, expanded `Platform` `.rsrc` slack for `Form 0x0081`, S3 enabled on Sweet-Spot, `T8d24MpAll`).

### 🆕 Batch Added 4 Single-Socket Motherboards with Ported Native ReBAR (64 Boards Total)

* **New boards (all built on `SnowMod v5.1` with `capstone`-relocated native `PciBus` ReBAR ported from `X99-TF V3R`, `0x306F2` microcode cleanup & `MPDT`/`FIT` maintenance, 3-site `PpmInitialize` patch, `A134S3Pei`, `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[HSGM X99-S680](HSGM-X99-S680/README_EN.md)** (`$FID = FLX99011`, `2022-05-07` DDR3, ME `9.1.37.1002`, dirty NVAR cleanup, `Setup=0x72` native ReBAR + S3 resume);
  * **[KOENAO ZX-X99D3T V1.01](Koenao-ZX-X99D3T-V1.01/README_EN.md)** (`$FID = X993T001`, `2020-07-02` DDR3, ME `9.1.37.1002`, dirty NVAR cleanup, `640×480 → 800×600` Mode 0 fix, `Form 0x0081` added, lacks stock S3);
  * **[KOENAO ZX-X99D3 V1.2](Koenao-ZX-X99D3-V1.2/README_EN.md)** (`$FID = KLX99109`, `2020-12-23` DDR3, **8MB pure BIOS Region `-bios` flash ONLY**, dirty NVAR cleanup, `800×600` fix, expanded `Platform` `.rsrc` slack for `Form 0x0081`, lacks stock S3);
  * **[HUANANZHI X99-TF V1.0](Huananzhi-X99-TF-V1.0/README_EN.md)** (`$FID = G3X99016`, `2021-10-01`, QQ-group `tfjix30.bin`, stripped `XFMod` & repaired broken 2021 `FIT[3]`/`FIT[4]`, `Form 0x0081` added, S3 resume).

### 🆕 Batch Added 6 Native-ReBAR Single-Socket Motherboards (60 Boards Total)

* **New boards (all built on `SnowMod v5.1` with stock native `PciBus` ReBAR, `0x306F2` microcode cleanup + `MPDT`/`FIT` preservation, 3-site `PpmInitialize` patch, zero-shift `FV_MAIN` `PAD` packing, `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[JGINYUE X99M-PLUS D3 V5.1](Jingyue-X99M-PLUS-D3-V5.1/README_EN.md)** (`$FID = X9MP2014`, `2024-01-17` DDR3, ME `9.1.30.1008`; shares `$FID` with DDR4 `D4-V5.X` — separate directory preserving D3 SMBIOS and cross-flash warning; lacks stock S3 modules);
  * **[ANGXUN X99-DS4 V1.6](Angxun-X99-DS4-V1.6/README_EN.md)** (`$FID = X9DS4006`, `2025-11-17` DDR4, ME `9.1.30.1008` + `A134S3Pei`);
  * **[ANGXUN X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README_EN.md)** (`$FID = X9DS3009`, `2026-06-30` DDR3, ME `9.1.30.1008` + `A134S3Pei`);
  * **[JGINYUE X99M-PLUS V1.0](Jingyue-X99M-PLUS-V1.0/README_EN.md)** (`$FID = X9MPS002`, `2023-11-27`, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`);
  * **[MACHINIST X99-K9-D3 V1.0](Juxieshi-X99-K9-D3/README_EN.md)** (`$FID = X9XK9007`, `2023-12-25` DDR3, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`);
  * **[HUANANZHI X99-4MT PLUS V1.0](Huananzhi-X99-4MT-PLUS-V1.0/README_EN.md)** (`$FID = X94TP001`, `2024-12-26` DDR3, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`).

### ✅ Community Check-in: HUANANZHI `Huananzhi-X99-BD3` Promoted to `✅ Community-tested`

* **HUANANZHI `Huananzhi-X99-BD3` promoted to `✅ Community-tested`** ([README](Huananzhi-X99-BD3/README_EN.md)): GitHub user [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) check-in (`2666v3` + DDR3 1600 16GB×4 + GTX 1080, Windows 10 Pro UEFI, Sweet-Spot Default): booted normally, all-core 3.5 GHz, IA -70 mV / CLR -20 mV / SA 0 mV; GPU-Z Resizable BAR not enabled (GTX 1080 does not support ReBAR).
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### 🐛 KOENAO `Koenao-X99-EV3-V1.23` `v5.3` Full Hidden Power-Management Menu Unlock & Sweet-Spot Default `Power Technology = Custom` (Issue #2 Follow-up)

* **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)):
  * **9 In-Place `Platform` IFR Unlocks (Zero IFR Length Change, `$SPF` Pointers Remain Valid)**: Unlocked all 1–24 core `XE Ratio Limit` ratios, 6 `CPU - Advanced Power Management Tuning` submenus (including `Program PowerCTL_MSR` and `Program PP0_CURT_CFG_CTRL_MSR`; entering `2048` as the MSR `0x601` current limit removes the ICC limit), `CPU C State Control` / `CPU T State Control`, `CPU C State` switch & `Enhanced Halt State (C1E)`, `CPU Thermal Management`, `CPU PM Tuning`, `Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim`, `Uncore (SA Voltage)`, and `SVID/FIVR`;
  * **Sweet-Spot 4-Store Default Sync for `Power Technology = Custom (2)`**: Updated `IntelSetup[0x135A]` to `2` across `Platform` IFR (`OneOfOption Value=2 Default`), `FV[0]/FV[1] StdDefaults` plus the active `FV[1] IntelSetup` tail node, `9221315B`, and `AMITSE $SPF` (`DefaultId=0`, keeping `MfgDefault=1`); `EV3V123ZH_DEF` keeps the stock default `1` (`Energy Efficient`);
  * **Bumped to `SnowMod-EV3-V123-v5.3`** (`12/15/2026`): Recomputed `Platform` / `SnowModBrandDxe` PE CheckSum and repacked `Platform`, `9221315B`, and `$SPF` LZMA sections (explicit uncompressed size + `Attributes & 0x01`, preserving `Platform` outer `0x13 DXE_DEPEX` and `$SPF` inner `0x18 + 0x15` wrappers); the grown `$SPF` uses `FV[2]` zero-shift in-place `PAD (0xF0)` + tail append with zero untouched stock FFS moved; synced all 4 image hashes and bilingual docs;
  * **Existing `v5.2` users should re-flash and clear CMOS** (`EV3V123ZH_DEF*` also receives the menu unlocks and `v5.3` brand version).

### 🆕 New Board Support: HUANANZHI `Huananzhi-X99-AD4-V2.3` (`$FID = X9AD4010`)

* **HUANANZHI `Huananzhi-X99-AD4-V2.3`** ([README](Huananzhi-X99-AD4-V2.3/README_EN.md)):
  * Built from official `X99_AD4V2.32023-11-20.rar` (`X9AD4010.bin`, `2023-11-21`, genuine Intel C612 server PCH `SPS 3.1.3.72` / `PCHSTRP0 = 0x41209783` / DDR4 / `NCT5532D`, 16MB SPI Flash);
  * Removed Haswell-EP `0x306F2` microcode while preserving E5 v4 `0x0406F1 rev 0x0B000038`, strictly locking `MPDT` at stock `ffs_end - 0x10` and syncing `FIT`;
  * Integrated `SnowMod v5.1`: `A134C001` v5.1 (`IntelSetup = 0x17EC`, `Sm17ECA134D`) + 32-bit XIP `A134S3Pei` in `FV[2]` for S3 resume persistence + 3-site `PpmInitialize` (`sigA`) anti-overwrite patch;
  * Retained stock native `PciBus` ReBAR (disassembly-verified on `Setup[0x48]` / `Setup[0x49]`), unlocked hidden OC/Memory/XE Ratio menus (`Form 0x0081` natively exposed), synced all 4 default stores, and shipped the `_DEF` stock-defaults companion;
  * Packed with strict zero-shift in-place `PAD (0xF0)` in `FV_MAIN`, full bilingual Chinese–English UI + `SimSun 16px` 927-glyph zero-missing font + `SnowModBrandDxe` (`SnowMod-AD4V23-v5.1`), passing `x99_rom_inspect`, `x99_bios_localize`, `audit_dxe_driver`, and `UEFIExtract` (0 warnings); repository expanded to **11 brands / 54 boards**.

### ✅ Community Check-in: JGINYUE `Jingyue-X99-8D3-2.5G` & HUANANZHI `Huananzhi-X99-TF-V6.0` Promoted to `✅ Community-tested` (+ 7 Detail-Line Status Fixes)

* **JGINYUE `Jingyue-X99-8D3-2.5G` promoted to `✅ Community-tested`** ([README](Jingyue-X99-8D3-2.5G/README_EN.md)): Bilibili user `拖延派再快点` reports a successful flash (3060m cannot enable ReBAR; 580 works).
* **HUANANZHI `Huananzhi-X99-TF-V6.0` promoted to `✅ Community-tested`** ([README](Huananzhi-X99-TF-V6.0/README_EN.md)): Bilibili user `義束红杏涩过墙` reports the V6 board works fine.
* Fixed residual `⚠️ untested on real hardware` text in the detail download lines of 7 already-`✅ Community-tested` boards: Jingyue X99M PLUS D3, Koenao X99-D3M4, Jingyue X99M GAMING D3/ARGB, Koenao X99-D4M4, Koenao ZX-X99D3 V2.0, Huananzhi X99-T8 GAMING V6.0, Koenao X99-EV3.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### ✅ Community Check-in: KINGBOX `Kingbox-X99-Ultra-D3` & MACHINIST `Juxieshi-F-X9D-D4` Promoted to `✅ Community-tested`

* **KINGBOX `Kingbox-X99-Ultra-D3` promoted to `✅ Community-tested`** ([README](Kingbox-X99-Ultra-D3/README_EN.md)): confirmed on real hardware by community users.
* **MACHINIST `Juxieshi-F-X9D-D4` promoted to `✅ Community-tested`** ([README](Juxieshi-F-X9D-D4/README_EN.md)): confirmed on real hardware by community users.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

## 2026-12-14

### 🐛 JINGSHA `Jingsha-X99-D8I-PLUS` `v5.3` POST `79` Fix (Promoted to Verified) & Repo-Wide 3-Board `MPDT` Tail Fix

* **JINGSHA `Jingsha-X99-D8I-PLUS` (`X99-D8I+ / X99-D8I`)** ([README](Jingsha-X99-D8I-PLUS/README_EN.md)):
  * **Fixed POST `79` Boot Hang**: Orthogonal A/B hardware testing against stock base isolated the POST `79` hang to legacy `FV[2]` compaction (shifting 150+ untouched stock modules) and the microcode `MPDT` tail marker drifting off the FFS end (`0xeaa260 → 0xe9ba60`);
  * **Zero-Compaction Rebuild & Real-Hardware Verification**: Rebuilt directly on `bak/Jingsha_X99-D8I-PLUS_orig.rom` using **in-place `PAD (0xF0)` slots (zero untouched `FV[2]` modules moved)**, strictly preserved `MPDT` at `0xeaa260` (`end - 0x10`), and aligned `AMITSE` `DataDirectory[2].Size` (`0x2258 → 0xA609`); full native `PciBus` ReBAR (`Above 4G @ Setup+0x1E`) + `A134C001 v5.1` + `A134S3Pei` + 3-site `PpmInitialize` patch + `SimSun 16px` Chinese–English UI booted cleanly on real hardware, promoting the board to **`✅ Community-tested`**;
  * **Bumped to `SnowMod-JSD8I-v5.3`**: Rebuilt both `D8IZH` and `D8IZH_DEF` (16MB/8MB, 4 images) and fixed the README `Above 4G` offset typo (`0x1D → 0x1E`); **users stuck on POST `79` with older builds should flash the new 16 MB `.ROM` via SPI programmer and clear CMOS**.
* **Repo-Wide 54-Board Microcode `MPDT` Audit & 3-Board Fixes**:
  * **ANGXUN `Angxun-X99-P8D3`** ([README](Angxun-X99-P8D3/README_EN.md)), **HUANANZHI `Huananzhi-X99-F8-V5.0`** ([README](Huananzhi-X99-F8-V5.0/README_EN.md)), & **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md)): Restored shifted `MPDT` markers in microcode FFS `17088572` back to exact stock tail `ffs_end - 0x10` (`0xea6930 → 0xeaed30` / `0xe93700 → 0xe9bb00` / `0xe97210 → 0xe9f610`), updated all 12 images (Sweet-Spot + `_DEF`, 16MB/8MB) and README hashes, bringing the entire 54-board repository to 0 `MPDT` anomalies (`x99_rom_inspect.py verify` + `UEFIExtract` 0 warnings).

### 🐛 HUANANZHI `X99-TF V1.1` Switched to V3R-Compat Architecture & Repo-Wide 5-Board `PciBus` Relocation Fixes

* **HUANANZHI `Huananzhi-X99-TF-V1.1`** (legacy directory archived/removed):
  * Resolved the POST `A6` hang caused by an un-relocated `0x0e778` (`Link Training Timeout` shrunk to `1 uS`) in the transplanted `PciBus` on the legacy 2020-05 (`GHX99014`) base;
  * Switched to a **"Stock V1.1 first 8 MB IFD/ME (`9.1.37.1002` / `PCHSTRP0=0x0020D403`) + hardware-verified `X99-TF V3R (v5.1)` rear 8 MB BIOS"** hybrid architecture (4 images: Sweet-Spot & `_DEF`, 16MB/8MB), bringing 2021 Realtek UEFI UNDI, newer 14.3 KB `Nvme` + `NvmeDynamicSetup`, proven native ReBAR, and `A134C001 v5.1` (`PL1/PL2/Tau` + `SVID=Disabled` 145W fuse-wall bypass); updated `DangerVersionRegex` in the Windows flash script so V1.1 boards already on `V3R/G3X99916` can upgrade cleanly.
* **Repo-Wide 54-Board Transplanted `PciBus` Audit & 5-Board Bug Fixes**:
  * **aigo `Aigo-X99L-D3`** ([README](Aigo-X99L-D3/README_EN.md)) & **HUANANZHI `Huananzhi-X99-8M-T-V1.3`** ([README](Huananzhi-X99-8M-T-V1.3/README_EN.md)): Relocated the missed 16-bit `Link Training Timeout (uS)` read at `0x0e778` (`0x2e → 0x26` / `0x57`) and corrected `SR-IOV` (`0x18` / `0x48`) and `BME DMA` (`0x49`) offsets;
  * **JINGSHA `Jingsha-X99-8D3`** ([README](Jingsha-X99-8D3/README_EN.md)), **JINGSHA `Jingsha-X99-V1.0`** ([README](Jingsha-X99-V1.0/README_EN.md)), & **JINGYUE `Jingyue-X99M-H-D3`** ([README](Jingyue-X99M-H-D3/README_EN.md)): Fixed un-relocated `GetVariable("Setup")` buffer sizes (`0x56 → 0x70` / `0x53 → 0x6c`) that previously caused `EFI_BUFFER_TOO_SMALL` and fell back to hardcoded defaults;
  * All 6 boards (Sweet-Spot + `_DEF`, 16MB + 8MB) passed the 54-board `PciBus` relocation scan (0 issues), `x99_rom_inspect.py verify`, and `UEFIExtract` (0 warnings); **existing users on these boards should re-flash and clear CMOS**.

### 🐛 KOENAO `Koenao-X99-EV3-V1.23` `v5.2` Fix (POST `02` Hang & Missing `IntelRCSetup` Tab · Issue #2)

* **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)):
  * **Fixed POST `02` Boot Hang**: Based on `lemp1e`'s real-hardware confirmation on `EV3V123ZH_DIAG_ORIGPCIBUS_DEF.ROM`, restored the stock `PciBus` (`3C1DE39F`, PE32 MD5 `d5d6c8a76e292b80cf8b9d304e527dd0`) instead of the `X99-TF-V6.0` transplant, injected `ReBarDxe` (`A8EE1777`), and bundled `ReBarState.exe` (plus synced `fparts.txt` with `FM25W128`);
  * **Fixed Missing `IntelRCSetup` Tab & Overclocking Menus**: Repaired the 6-byte `0xFF` corruption at `Platform` (`ABBCE13D`) FormPkg `0x163..0x168` (which broke HII FormSet parsing at `OverClocking Feature`) and fixed expression stacks on `Page Policy (0x007D)` / `XE Ratio Limit (0x0381)`, aligned `AMITSE` `DataDirectory[2].Size`, and verified the full FormSet with `ifrextractor`;
  * **Bumped to `SnowMod-EV3-V123-v5.2`**: Rebuilt both `EV3V123ZH` and `EV3V123ZH_DEF` (16MB/8MB, 4 images); **existing `EV3-V1.23` users should re-flash and clear CMOS**.

### ✅ Community Verification & Microcode Toggle Script Title Fixes

* **HUANANZHI `Huananzhi-X99-F8D-PLUS-V1.3` Promoted to `✅ Community-tested`** ([README](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) · [Issue #34](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453)):
  * Verified on real hardware by GitHub user `GaleFu`: dual-socket boot ✅, 38x all-core turbo unlock ✅, native ReBAR variant ✅, normal thermals ✅ (~30x under full load with default `PL = Auto` is normal factory fused-TDP power-limit behavior).
* **KINGBOX `Kingbox-X99-Ultra-D4` Promoted to `✅ Community-tested`** ([README](Kingbox-X99-Ultra-D4/README_EN.md)):
  * Verified on real hardware by Bilibili commenter `蓝雨地` (confirmed working without issues).
* **Fixed `WIN10_11_MCUPDATE_TOGGLE.bat` Window Titles & Banners**:
  * Fixed `Huananzhi-X99-F8D-PLUS-V1.3` showing `X99-F8 V5.0 (G3X99916)` (corrected to `HUANANZHI X99-F8D PLUS V1.3 (X9F8P009)`), and audited/corrected copy-pasted titles and banners in `WIN10_11_MCUPDATE_TOGGLE.bat` across 14 additional boards (`F8D-V2.0`, `Angxun-X99-XD4`, `Jingyue-X99-TITANIUM-D4-V1.21`, `Aigo-X99L-D3`, `Angxun-X99-A3-V1.2`, `Huananzhi-X99-8M-T-V1.3`, `Huananzhi-X99-TF-V1.1`, `Huananzhi-X99-TF-V6.0`, `Jingsha-X99-V1.0`, `Koenao-X99-EV3-V2.0`, `Koenao-ZX-X99D3-V1.5`, `Koenao-ZX-X99D3-V2.0`, `Koenao-ZX-X99D3-V2.0-X99D3201`, and `Yingjie-ZX-X99D3M-V2.1`). **BIOS image binaries are untouched; existing users do not need to re-flash.**

### ✨ 4 New Boards Adapted (Total: 50 → 54 Boards)

* **HUANANZHI `Huananzhi-X99-TF-V1.1`** (legacy directory archived/removed):
  * Built on early `X99-TF V1.1` stock 16 MB `bak/HNX99TF_200525_original_E5C88C6F.bin` (`$FID = GHX99014`, `2020-05-25`, 8-series ME `9.1.37.1002`, `PCHSTRP0 = 0x0020D403`; ⚠️ **NEVER cross-flash with `X99-TF V3.0 (G3X99916)`, `X99-TF V6.0 (HN368001)`, or shared-FID Koenao `EV3 V1.23`**).
  * Removed `0x306F2 rev 0x3D` (keeping E5 v4 `0x0406F1 rev 0x0B00002E` & `FIT`/`MPDT`), integrated `SnowMod v5.1` (`A134C001` v5-C `0x17CB` + `A134S3Pei` S3 resume + 3-site `sigB` `PpmInitialize` patch), transplanted native `PciBus` ReBAR (`SetupSize=0x72`, bound to `Setup[0x3A]`), unlocked `0x03F0`/`0x0381`, synced 4-way defaults (`TF_V11ZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`894` glyphs, 0 missing).
* **HUANANZHI `Huananzhi-X99-8M-T-V1.3`** ([README](Huananzhi-X99-8M-T-V1.3/README_EN.md)):
  * Built on official `X99-8M-T V1.3 22-12-1` stock 16 MB `bak/8MTV13.bin` (`$FID = X98MT005`, `12/01/2022`, ME `9.1.30.1008`, DDR3, `NCT5532D + ALC897`).
  * Removed `0x306F2 rev 0x3D` (keeping E5 v4 `0x0406F1 rev 0x0B000038` & `FIT`/`MPDT`), integrated `SnowMod v5.1` (`A134C001` v5-C `0x17CB` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), transplanted native `PciBus` ReBAR (`SetupSize=0x7D`, bound to `Setup[0x47]`), unlocked dual-gate `0x03F0` and inserted `Form 0x0081` (`$SPF` synced), synced 4-way defaults (`8MTZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`907` glyphs, 0 missing).
* **KOENAO `Koenao-ZX-X99D3-V1.5`** ([README](Koenao-ZX-X99D3-V1.5/README_EN.md)):
  * Built on `ZX-X99D3 V1.5` **8 MB pure BIOS Region** `bak/afuwin.rom` (`$FID = KLX99117`, DDR3; 8M images & `-bios` flash scripts only; ⚠️ **NEVER cross-flash with `ZX-X99D3 V2.0` or YINGJIE `ZX-X99D3M V2.1`**).
  * Rebuilt 1,606 dirty NVARs into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]`, aligned `GraphicsConsole`/`CsmVideo` Mode 0 from `640×480` to `800×600`, removed `0x306F2 rev 0x43` (keeping `0x0406F1 rev 0x0B000036`), integrated `SnowMod v5.1` (`0x17CA`), preserved stock native `PciBus` ReBAR, inserted `Form 0x0081` (`.rsrc` expanded + `$SPF` synced), synced 4-way defaults (`ZXD3V15ZH_8M` + `_DEF`), and built SimSun 16px Chinese–English UI (`887` glyphs, 0 missing).
* **aigo `Aigo-X99L-D3`** ([README](Aigo-X99L-D3/README_EN.md)):
  * Built on `aigo X99L D3 V1.0` stock 16 MB `bak/AGX99111_stock.rom` (`$FID = AGX99111`, 8-series ME `9.1.37.1002`, DDR3; ⚠️ **NEVER cross-flash with C612 `X99-D3MAX`**).
  * Rebuilt 494 dirty NVARs into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]`, removed `0x306F2 rev 0x43` (keeping `0x0406F1 rev 0x0B000036`), integrated `SnowMod v5.1` (`0x17CA`), transplanted native `PciBus` ReBAR (`SetupSize=0x4F`, bound to `Setup[0x17]`), inserted `Form 0x0081` (`.rsrc` expanded + `$SPF` synced), synced 4-way defaults (`X99LD3ZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`887` glyphs, 0 missing).

### ✨ New Board Adapted: `Yingjie-ZX-X99D3M-V2.1` (Total: 49 → 50 Boards, Brands: 10 → 11)

* **YINGJIE `Yingjie-ZX-X99D3M-V2.1`** ([README](Yingjie-ZX-X99D3M-V2.1/README_EN.md) · Issue #24):
  * Built on user-submitted stock 16 MB hardware dump `bak/yijieX99D3MBIOS.rom` (`$FID = 9D3MR202`, `2026-01-29`, 8-series ME `9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, quad-channel DDR3; ⚠️ **NEVER cross-flash with Koenao `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)`**).
  * Rebuilt 186 dirty NVARs in live-dumped `FV[0]` into a clean single-`StdDefaults` active volume and erased `FV[1]`; removed `0x306F2 rev 0x43` microcode with `FIT`/`MPDT` updated (preserving E5 v4 `0x0406F1 rev 0x0B000036`).
  * Integrates `SnowMod v5.1` (`A134C001` v5-C `IntelSetup=0x17CA` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), stock native `PciBus` ReBAR (no `ReBarState.exe`), `GraphicsConsole`/`CsmVideo` Mode 0 `800×600`, hidden menu unlocks (`0x03F0`/`0x007D`/`0x007E`/`0x0381`) + `Form 0x0081` inserted (`2,111` `$SPF` offsets shifted), 4-way default sync (Sweet-Spot `YJD3MZH` + Stock-Defaults `_DEF`), SimSun 16px UI (`901` glyphs, 0 missing), SnowMod banners/SMBIOS branding, and Windows/DOS one-click flash kits with `FM25W128` support.

### ✨ New Board Adapted: `HSGM-X99-YF3` (Total: 48 → 49 Boards)

* **HSGM `HSGM-X99-YF3`** ([README](HSGM-X99-YF3/README_EN.md)):
  * Built on stock English 16 MB `X99YF3.bin` (`$FID = G3X99911`, `2021-06-28`, SMBIOS `HSGM / X99`; ⚠️ **Strictly for HSGM X99-YF3, NEVER cross-flash onto other brands or non-G3X99911 revisions**).
  * Rebuilt live-dumped dirty NVRAM into clean `StdDefaults`-only `FV[0]`, removed `0x306F2` microcode with `FIT`/`MPDT` preserved (keeping E5 v4 `0x0406F1 rev 0x0B000038`).
  * Integrates `SnowMod v5.1` (`A134C001` v5-C `IntelSetup=0x17CB` + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch), homologous transplanted native `PciBus` ReBAR (bound to `Setup+0x1E`, no `ReBarState.exe`), hidden menu unlocks (`0x03F0`/`0x007D`/`0x007E`/`0x0381`) + `Form 0x0081` inserted (`2,112` `$SPF` offsets shifted), 4-way default sync (Sweet-Spot `YF3ZH` + Stock-Defaults `_DEF`), SimSun 16px UI (`900` glyphs, 0 missing), SnowMod banners/SMBIOS branding, and one-click Windows/DOS flash kits with `FM25W128` support.

### ✨ 3 New Boards Adapted (Total: 45 → 48 Boards)

* **HUANANZHI `Huananzhi-X99-F8D-PLUS-V1.3`** ([README](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) · Issue #34):
  * Built on stock `F8DPV13.bin` (`$FID = X9F8P009`, `2023-12-12`, C612 SPS `3.72.0.0`, dual RTL8125BG 2.5GbE; ⚠️ **NEVER cross-flash onto X99-F8D V2.0 or V3.x**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 + dual-socket `F8dpMpAll` + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch), stock native ReBAR (`69,312 B` `PciBus`), `0x306F2` microcode cleanup (preserving E5 v4 & `FIT`/`MPDT`), full hidden menu unlocks, Sweet-Spot `F8DPZH` + Stock-Defaults `_DEF`, and SimSun 16px Chinese–English UI (`913` glyphs, 0 missing).
* **ANGXUN `Angxun-X99-XD4`** ([README](Angxun-X99-XD4/README_EN.md) · Issue #40):
  * Built on stock `X9XD4001.bin` (`$FID = X9XD4001`, `2025-01-04`, C612 SPS `3.72.0.0`, single-socket DDR4; ⚠️ **NEVER cross-flash onto XD3 or DD41**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 + `A134S3Pei` + 3-site `PpmInitialize` patch), stock native ReBAR (`69,376 B` `PciBus`), `0x306F2` microcode cleanup, full hidden menu unlocks, Sweet-Spot `XD4ZH` + Stock-Defaults `_DEF`, and SimSun 16px UI (`912` glyphs, 0 missing).
* **JGINYUE `Jingyue-X99-TITANIUM-D4-V1.21`** ([README](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md) · Issue #45):
  * Built on JGINYUE's 2024-05-08 ATX V1.21 `JGINYUE_X99M.bin` (`$FID = X99H8816`, `2023-12-06` 8-series desktop ME native ReBAR base; ⚠️ **NEVER cross-flash onto DDR3 or other shared-FID boards**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 with `IntelSetup 0x17A4` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), stock native ReBAR (`69,440 B` `PciBus`), `0x306F2` microcode cleanup (preserving E5 v4 `0x0406F1` `0xB00002E`), full hidden menu unlocks, Sweet-Spot `TID4ZH` + Stock-Defaults `_DEF`, and SimSun 16px UI (`889` glyphs, 0 missing).
* All 3 boards bundle `fparts.txt` with `FM25W128` definitions, Windows/DOS flash kits, `WIN10_11_MCUPDATE_TOGGLE.bat`, and CI Release workflow entries.

> **Recommendation for existing users**: These 3 boards are newly added (`⚠️ Untested on real hardware`). Back up the stock BIOS first and prefer `*_BIOS_ONLY.bat` (8 MB BIOS region only).

---

## 2026-12-13

### 🔧 Restore `Memory Timings & Voltage Override` (`Form 0x0081`) in `$SPF` Cache Across 16 Boards & Bump to `-v5.2`

- **Scope (16 boards / 34 firmware images)**:
  - **Huananzhi**: `Huananzhi-X99-AD3`, `Huananzhi-X99-F8D-V2.0`
  - **Jingyue**: `Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`, `Jingyue-X99M-PLUS-D3-V4.0`, `Jingyue-X99M-PLUS-D3-V4.1`, `Jingyue-X99M-PLUS-D4-V4.1`
  - **Jingsha**: `Jingsha-X99-8D3`, `Jingsha-X99-D8I-PLUS`, `Jingsha-X99-V1.0`
  - **Koenao**: `Koenao-X99-D3M4`, `Koenao-X99-EV3`, `Koenao-X99-EV3-V2.0`, `Koenao-X99D4M4`, `Koenao-ZX-X99D3-V2.0`, `Koenao-ZX-X99D3-V2.0-X99D3201`
  - **`HSGM-X99-PF7`**: `PF7ZH` / `PF7ZH_DEF` / `PF7ZH_NATIVE` / `PF7ZH_NATIVE_DEF`
- **Root Cause & Binary Fixes**:
  - When `$SPF` (`FE612B72`) `IfrInfo` matches the live `Platform` (`ABBCE13D`) FormSet length, `AMITSE` (`B1DA0ADF`) uses the static cache fast path instead of re-parsing IFR. Fifteen boards already had the `Form 0x0081` `EFI_IFR_REF` and updated `IfrInfo` length, but lacked its `CONTROL_INFO` inside `$SPF` `Page Form 0x0004` (`Memory Configuration`) and had `Page Form 0x0081`'s `PageParentID` still pointing to `Page Form 0x0001` (accounting for earlier reports of missing memory timing menus on `ZX-X99D3 V2.0`, `X99D4M4`, and `TI D3/D4 PLUS`).
  - **15 `$SPF`-affected boards**: Inserted the `Form 0x0081` `CONTROL_INFO` (`0x40 B`) into `$SPF` `Page Form 0x0004` in IFR order and updated `Page Form 0x0081`'s `PageParentID` to `Page Form 0x0004`. Also deduplicated colliding `QuestionId` (`0x0C7B -> 0x2852`) on `Jingsha-X99-8D3` and `Jingsha-X99-V1.0`, fixed the stale `Form 0x1C` `ControlPtr` (`0x32833 -> 0x32842`) on `Jingsha-X99-8D3`, and synced `$SPF` for the existing `0x2163D` `REF` (`QID=0x2FFF`) on `Koenao-X99-D3M4`.
  - **`HSGM-X99-PF7`**: Inserted the 15-byte `Form 0x0081` `EFI_IFR_REF` into `Platform` IFR (`ABBCE13D`, preserving the outer `DXE_DEPEX`), shifted subsequent `$SPF` `ControlPtr` offsets, updated `IfrInfo` (`207024 -> 207039`), and populated `$SPF` `CONTROL_INFO` + `PageParentID`.
  - **Branding & Verification Gates**: Bumped `SnowModBrandDxe` (`5A90D301`) to **`-v5.2` (`12/13/2026`)** across all 16 boards (34 images + `F8D-V2.0` / `EV3-V2.0` `src/SnowModBrandDxe.efi`), and tightened `$SPF` `Form 0x0081`, parent ID, QID uniqueness, and `ControlPtr` checks in `audit_convergence.py`, `converge_roms.py`, and `x99_rom_inspect.py`.
- **Advice for existing users**: Existing users on these boards who missed the timing/voltage submenu only need to re-flash the 8 MB BIOS region (`*_BIOS_ONLY.bat`). After opening **`内存配置` (`Memory Configuration`) → `内存时序与电压手动调节` (`Memory Timings & Voltage Override`)**, change **`DIMM 配置文件` (`DIMM profile`)** from `禁用` (`Disabled`) to `MANUAL` to reveal timing and voltage controls. Confirm the updated build via `CPU-Z` showing `12/13/2026` / `-v5.2`.

### 🛠️ Board-Specific Fixes: JGINYUE X99M-H D3 No-POST & MACHINIST X99-K9 Revision Guard
- **[JGINYUE X99M-H D3](Jingyue-X99M-H-D3/README_EN.md) (no POST after flashing)**: Padded the misaligned 2nd inner section (`0x10f44..0x10f56`, +2 bytes) inside the decompressed `PciBus` (`3C1DE39F`) stream to 4-byte alignment and re-wrapped the LZMA FFS; restored stock bytes at `0xFFD000..0xFFD00F` and normalized the empty `FIT[4]` entry to `0xFF`. `UEFIExtract` now reports 0 `parseSections` warnings. Re-exported all 4 images (Sweet-Spot / `_DEF` × 16MB / 8MB) and refreshed checksums; fixed the leftover `HUANANZHI X99-QD4` model text in the flash script. Bricked boards should be recovered by writing the full 16MB `.ROM` with an SPI programmer, then clearing CMOS.
- **[MACHINIST X99-K9](Juxieshi-X99-K9/README_EN.md) (black screen / no response)**: This firmware only targets **V5.2 (C612 PCH / SPS 3.1.3.72 / `X9XK9008` / 2025-05-05 / 16MB SPI)**. Same-name B85/H81/Q87 desktop-PCH or V1/V2 revisions must NOT be cross-flashed. Added this to README and both flash scripts (`$NoticeLines` + `PcbCheckNote`), removed leftover `HUANANZHI X99-QD4` text, and clarified that SPI programmers must write the full 16MB `.ROM` (never the `_8M.bin`).
- **Repo-wide flash-script template cleanup**: 10 more boards (`Aigo-X99-D3MAX`, `Angxun-X99-P3`, `Angxun-X99M-DM3-V3.2`, `Huananzhi-X99-AD3-V3.0`, `Huananzhi-X99-CD4-GAMING`, `Huananzhi-X99-T8-V2.0`, `Jingsha-X99-V1.0`, `Jingyue-X99M-GAMING-D4`, `Jingyue-X99M-PLUS-D4-V4.1`, `Juxieshi-F-X9D-D4`) still had `Built for HUANANZHI X99-QD4 V1.0 (H81X9903)` in their `FLASH_WINDOWS_*_BIOS_ONLY.bat` English notice; replaced with each board's real model and `$FID`.

### ✅ Community Check-ins (7 Newly Verified Boards from Bilibili BV1mQCqz5ExC) & `FM25W128` Added to `fparts.txt`
- **Promoted 7 boards to `✅ Community-tested` (from Bilibili video [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) comments)**:
  - **[JGINYUE X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README_EN.md)** ([肆肆幺零](https://space.bilibili.com/393610056): disabled Core Isolation + added `FM25W128` to resolve Error 103, stable at `3.5 GHz` all-core on `E5-2696 v3` with `IA -70 / CLR -50` under AIDA64);
  - **[JGINYUE X99M-PLUS D3 V3.1 / V4.0](Jingyue-X99M-PLUS-D3-V4.0/README_EN.md)** (Destroy毁海: V3.1/V4.0 `X9MP2004` 6-phase quad-channel DDR3 memory OC working; 本心依旧在: V3.1 flashed & running FPU);
  - **[HUANANZHI X99-T8 GAMING V6.0](Huananzhi-X99-T8-V6.0/README_EN.md)** (z栎樗z: kit flashed cleanly; all features working except onboard debug POST LED stays off);
  - **[KOENAO X99-D3M4](Koenao-X99-D3M4/README_EN.md)** (3 users: 米咻丶, 新时代的废弃物 with ReBAR enabled, 起笔就很愁);
  - **[KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README_EN.md)** (大西瓜没你甜: 8M Sweet-Spot `JX9D3205` working normally; isolated reports noted missing memory timing menu or garbled BIOS UI on other revisions);
  - **[KOENAO X99D4M4](Koenao-X99D4M4/README_EN.md)** (激棍浩克: Windows flash running normally; isolated reports noted black screen/missing timings/logo mismatch—use `_DEF` for non-GOP GPUs);
  - **[KOENAO X99-EV3](Koenao-X99-EV3/README_EN.md)** (梅麗阿泰斯: earlier `ZX-99EV3 V1.31` runs `X99-EV3 V1.51` normally).
- **Additional check-ins on already-verified boards**:
  - **[ANGXUN X99-XD3](Angxun-X99-XD3/README_EN.md)** (3 users: 魔力小鱼人, 我的一切呢, 柳橙飞 on `E5-2698B v3` at `IA -60 / Ring -30`);
  - **[JGINYUE X99-TI D3 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md)** (评论不存在ljbz: memory OC/timings and v5 SA undervolt working);
  - **[HUANANZHI X99-AD3](Huananzhi-X99-AD3/README_EN.md)** (修理锅的钢: 10-phase booted into Win11, GPU-limited ReBAR) & [X99-TF V3.0](Huananzhi-X99-TF-V3.0/README_EN.md) (DPP8425: all features normal except 40HX mining card without ReBAR).
- **Synced `FM25W128` and extra 16MB SPI flash entries across 13 `fparts.txt` files**: Updated the 13 board directories that previously omitted `FM25W128, 0xA12818, 0x8000000, 0x1000, 0x20, 64, 0` (including `Jingyue-X99M-GAMING-D3-ARGB`, `Koenao-X99-D3M4`, `Huananzhi-X99-TF-V3.0`, `Huananzhi-X99-AD3`, etc.) to prevent FPT `Error 103`.

### 🔧 `Angxun-X99M-DM3-V3.2` (H81 Chipset): Restore Stock `PpmInitialize`, Add Single-Variable `diag/` Build & Fix Flash Notice
- **Restored unmodified stock `PpmInitialize (3FFCAE95)` (aligned with `X99-QD4` H81 / `Koenao-X99D4M4`)**: Following a reboot black-screen report on this H81 board, added [`Angxun-X99M-DM3-V3.2`](Angxun-X99M-DM3-V3.2/README_EN.md) to `ORIG_PPM_BOARDS`, reverting `PpmInitialize` to the byte-identical stock `bak/X9DM3008.bin` module while retaining `A134C001` v5.1, `A134S3Pei`, native ReBAR, unlocked OC menus, and bilingual SimSun bitmap localization. Bumped `SnowModBrandDxe` to **`SnowMod-AXDM311-v5.1`** (`12/13/2026`).
- **Added single-variable no-`A134S3Pei` comparison images (`diag/`)**: Generated [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](Angxun-X99M-DM3-V3.2/diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) / `_8M.bin` directly from `AXDM3ZH_DEF` (removing ONLY `A134S3Pei` from `FV[2]`, byte-identical everywhere else) for **SPI programmer** A/B isolation if needed.
- **Fixed flash script notice & synced docs**: Fixed the leftover `HUANANZHI X99-QD4` string on line 45 of `FLASH_WINDOWS_AXDM3_BIOS_ONLY.bat`, and synced `common/boards.json`, `docs/CONVERGENCE_MATRIX.md`, and GitHub Release `X99M-DM3-V3.2`.
- **Update advice**: Users with a working system do not need to re-flash; for black-screen / no-POST recovery, use an **SPI programmer** to write the full 16MB `AXDM3ZH_DEF.ROM` (or `AXDM3ZH.ROM` for UEFI GOP GPUs) and clear CMOS, then test `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM` if still black-screen.

---

## 2026-12-12

### ⚡ Full 45-Board `v5.1` Upgrade: S3 Resume Persistence, PL1 `Tau` / `SVID` Control, Unified `v5.1` & `PL1/PL2 = Auto`
- **Restored stock-matching `Auto` for `PL1 / PL2` (CPU factory fused TDP)**: [`common/src/A134C001.c`](common/src/A134C001.c) and [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) no longer override `Auto` (`0`) with `205W / 230W`; instead, they read `MSR 0x614[14:0]` and run at the CPU's factory fused TDP (`1.0x / 1.2x`), only applying and clamping (`≤300W / ≤350W`, `PL2 >= PL1`) when manually specified in BIOS. Updated `Platform` IFR help strings across boards and `tools/SNOWMOD_DIAG.bat` bitmask decoding (`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`).
- **Unified all 45 boards onto `v5.1` (removed Classic / `*_V5` split)**: The 7 previously Classic-primary community-verified boards (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) are now unified directly onto **`v5.1`** with redundant `*_V5` variants and flash-script menu entries removed (`X99-QD4` and `Koenao-X99D4M4` retain stock `PpmInitialize` for hardware compatibility).
- **Dual-socket `X99MpAll.c` `Tau` mirroring**: Updated [`common/src/X99MpAll.c`](common/src/X99MpAll.c) so Socket-1 `PCU CSR 0x0A0040E8` mirrors `MSR 0x610[23:17]` (`Tau`) alongside the low-16-bit PL1 wattage.
- **Repo-wide S3 sleep/wake state restoration ([`common/src/A134S3Pei.c`](common/src/A134S3Pei.c))**: Injected XIP 32-bit PEIM `A134S3Pei` (`A134C001-0002-...`) into `FV[2]` (splitting the `PAD` right before `VTF` with zero movement to `17088572` microcode, `FIT`, or `VTF`) across all **45 boards** (including `_DEF` variants). On `BOOT_ON_S3_RESUME (0x11)`, it restores `MSR 0x1AD/1AE/1AF`, `MSR 0x620`, `MSR 0x150` (IA/CLR/SA + SVID), and `MSR 0x610` / PCU CSR `0xE8/0xEC` before `S3Resume2Pei` / SMM lock `OC_LOCK`. Enabled `ACPI Sleep State = S3` across all 4 default stores on S3-capable sweetspot builds, while leaving boards without an S3 IFR option untouched.
- **Restored `PL1 Tau` (`1–56 s`) & direct `SVID Support` OC Mailbox control**: Covers all 5 verified `IntelSetup` offset profiles (`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`); hardware-validated on `X99-TF V3.0 + E5-2696 v3` for S3 resume persistence and `56 s` Tau window.
- **Unified `-v5.1` (`12/12/2026`) branding**: Rebuilt `SnowModBrandDxe` across all 45 boards and synced `common/boards.json`, `docs/CONVERGENCE_MATRIX.md`, and all board README MD5/SHA-256 tables.

> [!CAUTION]
> **VRM & Power Delivery Safety Warning**: With `v5.1` fixing the `PL1 Time Window (Tau)`, manually raising PL1/PL2 or extending PL1 Tau (e.g., to `56 s`) significantly increases FPU/AVX2 clocks and power draw (e.g., ~237W on E5-2696 v3 with rapid heating). **On X99 boards with weak VRM cooling, no airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for long stress tests — risk of VRM burnout!** Keep the default `Auto` / `1 s` window (or manually cap wattage lower) on air-cooled/older boards.

---

## 2026-12-11

### 🔧 Core Firmware Convergence & Fixes
- **Fixed `MSR 0x620` Dynamic Uncore bitfield order in `A134C001` v5**: All **38 `v5` primary images**, companion `_DEF` variants, and **7 optional `*_V5` images** were rebuilt with the C-compiled `v5-C` driver fixing `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` (including `Soyo-X99E-D3` with dedicated `SoyoA134Dig` diagnostics and 6 earlier `v5-early` upgrades).
- **Unified `PpmInitialize` power-limit unlock patches & PE CheckSum**: Applied the 3-site overwrite-bypass patch and recomputed PE OptionalHeader `CheckSum` across all 38 `v5` primary images and 7 optional `*_V5` images; the 7 community-verified Classic primary builds intentionally retain stock `PpmInitialize` and classic `A134C001`.
- **Synced active NVRAM across all 45 boards**: Verified and converged active `FV0/FV1` `StdDefaults` and `Setup`/`IntelSetup` tail nodes across all 45 motherboards so defaults apply on first flash without relying on a CMOS clear; see [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md).

### 🆕 New Boards, Tools & Docs
- Added **[HUANANZHI X99-F8D V2.0 Dual-Socket](Huananzhi-X99-F8D-V2.0/README.md)** (`F8dv2MpAll` dual-socket sync + native ReBAR ported from `F8DV311`, ref [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)).
- Added **[KOENAO ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)** (`$FID = 99EV3408`, native ReBAR + full `SimSun 16px` font, ref [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)).
- Added Windows runtime diagnostic script [`tools/运行态诊断.bat`](tools/运行态诊断.bat) (formerly `SNOWMOD_DIAG.bat`) (no UEFI Shell required), plus diagnostics/ReBAR documentation updates for `Koenao X99-EV3 V1.23` and `Angxun X99-XD3` (refs [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2), [#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)).
- Added deep-dive technical comparison on E5 fused TDP limits, dynamic uncore, and turbo unlock mechanisms in [README.md](README.md#power-limit-deep-dive).

> [!IMPORTANT]
> **Do existing users need to re-flash?**
> - **Users on `v5` primary builds (38 boards, including `X99-TF V3R`, `AD3 V3.0`, and all untested boards) or optional `*_V5` builds**: **Recommended when convenient** — download the latest flash kit and re-flash the 8MB BIOS region (`*_BIOS_ONLY.bat`) to get the `MSR 0x620` dynamic uncore fix, unified `PpmInitialize` patch, and active NVRAM sync.
> - **Users on the 7 verified Classic primary builds** (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) **running stably**: **No re-flash needed**.

---

## 2026-12-10

- Added **[KOENAO ZX-X99D3 V2.0 (`X99D3201`)](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)** (ref [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)) and synced its active `FV[1]` NVAR tail nodes (`V11`).
- Added **[KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** and **[Angxun X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**.
- Standardized directory naming to `Kingbox-X99-Ultra-D3`.

---

## 2026-12-09

- Added **[KOENAO X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)** (based on `GHX99014`), and fixed `FV_MAIN` PAD FFS headers and Guided LZMA `ProcessingRequired` flags.
- Marked **[HUANANZHI X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** as `✅ Community-tested`, added missing `X99-TF V6.0` files, and synced board counts.

---

## 2026-12-08

- Added **12 motherboards**: [Huananzhi X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md), [Huananzhi X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md), [Huananzhi X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md), [Jingyue X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md), [Jingyue X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md), [Jingyue X99M-H D3](Jingyue-X99M-H-D3/README.md), [Angxun X99-P3](Angxun-X99-P3-V5.23/README.md), [Angxun X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md), [Juxieshi X99-K9](Juxieshi-X99-K9/README.md), [Juxieshi F-X9D D4](Juxieshi-F-X9D-D4/README.md), [Aigo X99-D3MAX](Aigo-X99-D3MAX/README.md), and [Jingsha X99 V1.0](Jingsha-X99-V1.0/README.md).
- Upgraded 10 untested boards to `A134C001` v5 and added optional `*_V5` builds for 7 verified boards.
- Marked **[Huananzhi X99-AD3](Huananzhi-X99-AD3/README.md)** and **[Jingyue X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** as `✅ Community-tested`; documented D4 compatibility for **[Jingyue X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)**.
- Reorganized the root README tables by brand, integrated community check-in links, adaptive logos, and portal auto-dispatch (`.github/workflows/notify-portal.yml`), and archived legacy non-native-ReBAR `Huananzhi-X99-TF-V3.0`.

---

## 2026-12-07

- Added **`_DEF` stock-defaults companion variants** (`*_DEF.ROM` / `*_DEF_8M.bin`) across all boards (preserving modded features while keeping CSM Enabled for legacy GPUs without UEFI GOP); updated **[Huananzhi X99-TF V3R](Huananzhi-X99-TF-V3.0/README_EN.md)** to `SnowMod v5`.
- Added **[Soyo X99E-D3](Soyo-X99E-D3/README.md)** (with `_DEF` variant).
- Promoted **[Huananzhi X99-QD4](Huananzhi-X99-QD4-V1.0/README.md)** (`SnowMod-QD4-12` with stock `PpmInitialize` + classic `A134C001`) and marked it `✅ Community-tested`.
- Synced CSM and UEFI OpROM defaults across four storages on `Koenao X99-EV3`; upgraded Windows flash and microcode toggle `.bat` scripts with PowerShell colored UI and restructured board READMEs.

---

## 2026-12-06

- Added **[Huananzhi X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**, **[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)**, and **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**.
- Added native `PciBus` ReBAR variant `PF7ZH_NATIVE` for **[HSGM X99-PF7](HSGM-X99-PF7/README.md)**.
- Refined Chinese localization and synced checksums across all boards; fixed `X99-AD3` Memory Timings `EFI_IFR_REF` target (`FormId 0x0081`), bound `X99-QD4` ReBAR policy byte to `Above 4G Decoding`, and synced AMITSE `$SPF` defaults across 8 boards.

---

## 2026-12-04 – 2026-12-05

- Added **[Huananzhi X99-QD4 V1.0](Huananzhi-X99-QD4-V1.0/README.md)**, **[Jingyue X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**, **[Angxun X99-DD41 V1.0 Dual-Socket](Angxun-X99-DD41-V1.0/README.md)**, **[Angxun X99-P8D3](Angxun-X99-P8D3/README.md)**, **[Huananzhi X99-BD3](Huananzhi-X99-BD3/README.md)**, **[Koenao X99-D3M4](Koenao-X99-D3M4/README.md)**, **[Jingsha X99-8D3 Dual-Socket](Jingsha-X99-8D3/README.md)**, and **[Jingsha X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**.
- Patched LZMA unknown uncompressed size headers in `D4M4`, `X99M-PLUS D4`, and `8D3-2.5G` ROMs.

---

## 2026-12-02 – 2026-12-03

- Rebranded repository to **Snow X99 (`SnowMod-X99BIOS`)** with unified branding, SMBIOS DXE, and boot logo; standardized `Envinda → KOENAO` across directories, docs, scripts, and CI.
- Added **[Jingyue X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**; enforced CRLF line endings for Windows `.bat` scripts and `fparts.txt`.
