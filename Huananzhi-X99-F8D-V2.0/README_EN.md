# HUANANZHI X99-F8D V2.0 Dual-Socket (Custom BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `本机备份/` and `日志/` (legacy `备份/` auto-detected on restore). Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `F8DV2ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `F8DV2ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: HUANANZHI X99-F8D V2.0 Dual-Socket (16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-F8D V2.0** base image [`原厂底包/F8DV27.bin`](原厂底包/F8DV27.bin) (`$FID = X9F8D006`, `2023-03-22`), fully preserving stock IFD/ME, SMBIOS/DMI hardware identifiers, Super I/O (`GenericSio` / `SioDxeInit`), and onboard dual Gigabit LAN DSDT/UNDI support; provides Chinese–English reference & annotation UI, dual-socket dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, and single-switch native Resizable BAR (transplanted from homologous `F8DV311` native `PciBus`).

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `813` wide, `916` glyphs total) with **0 missing glyphs** and no blank bitmaps.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.6 main engine and `F8dv2MpAll` dual-socket sync driver, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decouples `PpmInitialize` overwrites so PL1/PL2 (default fallback `205W/230W`, clamped at `300W/350W`) take effect from the BIOS menu; automatically skips turbo multiplier unlock on E5 v4 while preserving voltage tuning.
- **Native Resizable BAR from Homologous `F8DV311`**: Transplanted native ReBAR `PciBus` (with PCIe ExtCap `0x15` enumeration) from HUANANZHI's newer homologous `F8DV311` (`$FID = X9F8D012`) and instruction-level relocated `GetPolicy` to match `F8DV27`'s actual `Setup` (`0x7D` bytes), bound to **`大于 4G 地址解码` (`Above 4G Decoding`)** — enabled out of the box with `CSM` disabled, no need to run `ReBarState.exe`.
- **Preserves Stock Super I/O / WOL / ACPI Stack & Unlocks Hidden Menus**: Retains `F8DV27`'s stock `GenericSio`, `SioDxeInit`, onboard Realtek dual-NIC (`RTLG`/`RTLA`) `_PRW`, and **`Lan Wake up Control = Enabled`** default; defaults OC On, Package `C2`, `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest` Disabled, and unlocks `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and the stock-omitted `Memory Timings & Voltage Override` (`Form 0x81`).
- **Win10/11 Microcode Safe Bypass**: Bundles `微码开关工具.bat`, using a Microsoft WHQL-signed placeholder file to prevent the automatic repair boot loop caused by deleting the file directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status**: Confirm your board is **HUANANZHI X99-F8D V2.0 Dual-Socket (16 MB SPI Flash)** before flashing. All containers, PE checksums, relocations, IFR forms, and font coverage checks have passed, but this build is **untested on real X99-F8D V2.0 hardware** — always back up first.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**:
>    - For modern UEFI GOP-capable GPUs + GPT OS drives (including ESXi/PVE UEFI hypervisor boots), choose **`[1]` Sweet-Spot Default** (`F8DV2ZH_8M.bin`, CSM off, Above 4G/native ReBAR on by default);
>    - For legacy GPUs, non-GOP display cards, legacy MBR boot, or if unsure of compatibility, choose **`[2]` Stock-Defaults Variant** (`F8DV2ZH_DEF_8M.bin`, keeps all modded features and menu unlocks while enabling CSM by default).
> 3. **Strongly Recommend Flashing Only the 8 MB BIOS Region**: Run **`一键刷写BIOS.bat`** first (auto-backs up to `本机备份/<run>-BIOS备份.bin`, enforces 8MB boundary guard, and runs `SHA256` read-back verification), leaving stock IFD and ME untouched.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Huananzhi-X99-F8D-V2.0` folder in a **short ASCII-only path** (e.g., `D:\F8DV2\`).
2. Run `一键刷写BIOS.bat` as administrator. Check the board, PCB revision and boot mode.
3. Select by filename, confirm the exact board ID and enter `Y`. The tool backs up to `本机备份/` and verifies readback.

> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After flashing, power off and clear CMOS once, or enter BIOS, press `F3` to Load Optimized Defaults, and press `F4` to Save & Reboot.
2. If using **ESXi / Proxmox VE virtualization or Wake-on-LAN (WOL)**, pay special attention to the key `WOL` and high-latency troubleshooting notes below.
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed (only needs to be set once on dual-socket — [`F8dv2MpAll`](src/README.md) automatically syncs across both CPUs):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled, the driver modifies no MSRs |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; manually cap ratio under heavy sustained loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stability testing at `-50 mV` (valid range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = Auto) | Stepping down 1–2 bins improves stability with large multi-channel memory under full load |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Valid range `5–110 mV`; must select **`[-]`** |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` (`Uncore Voltage Offset` / `Offset Prefix`) | `0` ~ `30` / **`[-]`** | Safely skipped automatically if retail Xeon CPUs fuse off Domain 3 |
| `CPU C 状态控制 → 封装 C 状态 / C3 / C6` (`CPU C State Control → Package C State / C3 / C6`) | `C0/C1 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`) | Reduces droop freeze risk on load swings and inter-core wakeup latency |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit 1/2`) | `220` / `250` (clamped at `300` / `350`) | `0` falls back to `205W/230W`, ensuring `PL2 ≥ PL1` |

> [!WARNING]
> **`偏移符号` (`Offset Prefix`) MUST be set to `[-]` for all three voltage domains!** The driver only processes negative offsets; `[+]` positive offsets are ignored.

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds stay at stock conservative defaults** (`0 mV`, `1.0x / 1.2x TDP`, `Tau = 1 s`). **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Win10/11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)

- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.

---

## ❓ FAQ, ESXi WOL & High-Latency NIC Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`F8DV2ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`F8DV2ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`F8DV2ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: How do I troubleshoot Wake-on-LAN (WOL) failing after shutdown under ESXi / Linux?**
  1. **Verify BIOS Side**: Enter `Boot / 启动 → 板载网卡网络唤醒 (WOL)` (`Lan Wake up Control`, `Setup[0x73]`) and confirm it is `Enabled` (**enabled by default** on both Sweet-Spot and Stock-Defaults variants); under `Chipset / PCH → 断电恢复状态 (AC Power Loss)`, `Power Off` or `Last State` is recommended (setting `Power On` can affect S5 standby power switching on some revisions); optionally check `ErP / Deep Sx` under `Advanced → USB Configuration` (stock base keeps non-deep sleep by default).
  2. **Verify OS/Driver Side (Critical)**: Under ESXi, **`r8168` / Realtek drivers commonly do not configure the PHY for Magic Packet listening on graceful shutdown** (or clear PME Enable), whereas in-band shutdowns (Windows `Wake on Magic Packet = Enabled` / Linux `ethtool -s eth0 wol g`) succeed:
     - For ESXi S5 WOL, use a driver supporting `WakeOnMagicPacket` (`esxcli system module parameters set -m r8168 -p ...` or community `r8111`/`r8168` options), and verify via `esxcli network nic set` / before AC power loss that the NIC amber/green link LED **remains lit or blinking** in S5 shutdown. If the port LED goes completely dark after shutdown, the OS shutdown path cut PHY power (not a missing board `_PRW` — this board's `DSDT` already defines `RTLG` (`RP05`) and `RTLA` (`RP07`) `_PRW (0x0D, 0x04)` and `Lan Wake up Control`).
- **Q: How do I troubleshoot "periodic ~990ms extreme NIC latency / jitter" on ESXi / soft routers?**
  1. **PCIe ASPM / L1 Substates (Disabled by Default in Sweet-Spot)**: Realtek 8111/8168 NICs easily trigger nearly `1s` (~990ms) L1/CLKREQ link-recovery stalls in virtualized environments when `PCH DMI ASPM` / `PCIe L1 Substates` are enabled; Sweet-Spot disables `DMI ASPM` and all 8 `RP L1 Substates` by default.
  2. **Deep CPU C-States & C2/C6 (Capped at `C2` with `C3/C6` Off by Default in Sweet-Spot)**: In ESXi, also check `Power.CpuPolicy` (set to `High Performance`) and disable `USB/onboard serial idle power-saving` to prevent interrupt coalescing / DMA wakeup timeouts.
  3. **NIC EEE (Energy-Efficient Ethernet) & ESXi Driver Compatibility**: Check `ethtool --show-eee` (Linux) or whether your switch negotiated `EEE / Green Ethernet` with the onboard `RTL8111H`, and verify you are not running an older `vmklinux` `r8168` with known stalls (test disabling `tso`/`lro`, adjusting `InterruptThrottleRate`, or comparing with a passed-through discrete Intel NIC).
- **Q: Why wasn't `F8DV311` used directly as the base image?**
  - Per-module disassembly comparison showed that besides adding 4 Intel `SpsPei/SpsSmm/SpsDxe` modules, `F8DV311` (`2024-11-08`) differs from `F8DV27` in `GenericSio` (`27,872 → 28,064` B), `SioDxeInit` (`9,888 → 10,112` B), and IFD page `0x0`, likely corresponding to a different board hardware/SIO revision. Therefore, we kept the field-proven **`F8DV27`** base and safely transplanted only `F8DV311`'s native ReBAR `PciBus` (same vendor family, zero SIO coupling at the PE layer), combining stability with native ReBAR.
- **Q: How do I roll back to the stock BIOS?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & checksums</summary>

1. **Dual-Socket Driver Architecture (`A134C001` v5.6 + `F8dv2MpAll`)**:
   - `F8DV27` contains the AMI variant `EFI_MP_SERVICES_PROTOCOL` (`{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`); `F8dv2MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`) supports probing and `RegisterProtocolNotify` for both `…3D08` and `…3C08`, syncing Socket 0 `MSR 0x150` (IA/CLR/SA undervolt), `0x1AD..0x1AF`, `0x620`, `0x610`, Socket 1 PCU CSR `0x0A0040E8/EC`, and `0x194[20]` to Socket 1 before `ExitPmAuth` lock; see [`src/README.md`](src/README.md) for details.
2. **3-Site `PpmInitialize` (`3FFCAE95`) Patch**:
   - `+0x1F98` (`72 08 → EB 08`): never set lock bit `0x0A0040EC[31]`;
   - `+0x2FFB` (`0F 83 → 90 E9`): skip `MSR 0x610` power-limit overwrite;
   - `+0x32CA` (`0F 83 → 90 E9`): skip PCU CSR `0x0A0040E8/EC` power-limit overwrite.
3. **Homologous Port of `F8DV311` Native `PciBus` (`3C1DE39F`)**:
   - `0xE5A4` read size `0x7E → 0x7D`; `0xE6DC` `Re-Size BAR Support` offset `0x49 → 0x48` (bound to `Above 4G Decoding`); all other 32 `[rsi+0x4A..0x6B]` field reads shifted `-1` to realign with `F8DV27`'s `Setup` layout; `Setup[0x73] Lan Wake up Control` remains completely unaffected.
4. **Precision Microcode Removal in `FV_BB`**:
   - Removed `0x306F2` rev `0x3D` (`0x8400` B) inside `17088572` (`0xE91118`), compacted `0x406F0` / `0x406F1` forward, kept `0x306F1`, `0x406F0`, `0x406F1` (E5 v4), and `MPDT` intact, and updated `FIT` (`0xD90000`) pointers in sync.
5. **Hidden Menu Unlocks & `$SPF` Sync**:
   - Unlocked `0x03F0 OverClocking Feature` (`12 06 DA 13 FF 00`), `0x007D Page Policy`, `0x007E Memory Training`, and `0x0381 XE Ratio Limit`; restored the stock-omitted `Form 0x81 Memory Timings & Voltage Override` entry inside `Form 0x4` (`0x38A4C`), with `2,114` IFR offsets in `FE612B72 ($SPF)` automatically shifted `+15`.
   - **`SnowMod-F8D-V2.1` Fix Note**: Restored missing `0x18` Freeform Subtype GUID and `0x15` UI section wrappers inside `$SPF` (`FE612B72`) with exact LZMA uncompressed length, and fixed `A134C001` little-endian `DEPEX`.

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DV2ZH_8M.bin`** | 8,388,608 | `b1a130158df7c1c00cd90b960cd00b9a` | `f5b23543113305cf7db40f23c195da77dc4e5f4ec49bd5285035f0cbe66ea106` |
| **`F8DV2ZH_DEF_8M.bin`** | 8,388,608 | `4fb2ebe35ea73225d8b4a78a4377a1df` | `407fbe9860efcb5bf84c3b8419fc0e4bac338d3a7efbbd744ddcb5e5faff3a02` |
| **`F8DV2ZH.ROM`** | 16,777,216 | `95176a8716722ffe991e17936ea4e32a` | `db175117433ddfc7fcdd5abfc770ac555ec564d65a20aa8a34be3eb622daa49e` |
| **`F8DV2ZH_DEF.ROM`** | 16,777,216 | `e4de214769bc25ca738943bcf76cc494` | `2366093abd481f048191556cb833a8e8be185b495ff6226a9291e24acb2f8ba2` |
| [`原厂底包/F8DV27.bin`](原厂底包/F8DV27.bin) | 16,777,216 | `ff1890bd5dd163b29a25ff2a17cff29b` | `b83be0b49c0bfc036a9fa4d5c4491375f190edb485be444ddc1f61bcd4395e30` |
| `src/A134C001.efi` | 18,944 | `cd8df9265b514b3746b451f066aee42d` | `cdfd28654130ecf1c0c690221927742aee3eabd8497e2338c5ad940b992efbd6` |
| `src/F8dv2MpAll.efi` | 9,728 | `e2054e29f5dfd296832726a5b28a4793` | `2e0c805936b3bec25c26c4cdd1e2c0c371b3c99fe93318fc5c197c7c384ae5f0` |
| `src/SnowModBrandDxe.efi` | 4,096 | `6fb764a6e24efdc9fc9b28926180cfb9` | `f77450701a276fed5d5fae6c46957a7e01f0dcd4c0410350dfcb77ff3200b7e9` |
| `fparts.txt` | 10,025 | `b316ac839117feb6f46c9573f73f1f24` | `27182b76b42a296d9f927c4c7361f55de43d9401911cc8b6c648a50b7033c99d` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
