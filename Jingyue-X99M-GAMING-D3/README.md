# 精粤 JGINYUE X99M GAMING D3 V1.0（`X9MPS004`，定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `MGD304ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `MGD304ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `MGD304ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `MGD304ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `MGD304ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `MGD304ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：精粤 JGINYUE X99M GAMING D3 V1.0（单路 LGA2011-3 DDR3，正统 C612 服务器南桥 / `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`，`NCT5532D`，`$FID = X9MPS004`，`2024-10-09`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-GAMING-D3/Jingyue-X99M-GAMING-D3-flash-kit.zip) · [📄 原厂未鸡血底包](原厂底包/X9MPS004.bin) ｜ [English](README_EN.md)

基于原厂 `X99M GAMING D3主板BIOS文件.rar` 内 **`X9MPS004` 原厂未鸡血底包** [`原厂底包/X9MPS004.bin`](原厂底包/X9MPS004.bin)（`$FID = X9MPS004`，SMBIOS `JGINYUE / X99M GAMING D3 / V1.0 / MB-202410092024`，`2024-10-09`；已弃用压缩包内旧版固定鸡血 `JX_BIOS.bin`）深度定制，完整保留原厂前 8 MB IFD/SPS、静态 SMBIOS/DMI 与原厂原生 Resizable BAR `PciBus`；采用 **`SnowMod v5.6`** 全动态鸡血与三路独立负压引擎。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **严禁与 `ARGB V3.1` 批次（`X9MPS007`）混刷**：本固件**仅限精粤 `X99M GAMING D3 V1.0`（`$FID = X9MPS004`，`2024-10-09`）**；**严禁与仓库已有 [`Jingyue-X99M-GAMING-D3-ARGB`](../Jingyue-X99M-GAMING-D3-ARGB/)（`V3.1`，`$FID = X9MPS007`，`2026-03-18`）或 `GAMING D4` 等其他型号混刷！**
> 2. **选对版本**：MBR 系统盘或无 GOP 老显卡/矿卡**必选 `MGD304ZH_DEF_8M.bin`**。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\MGD304\`），管理员运行 `一键刷写BIOS.bat`，仅刷后 8 MB 不动原厂 IFD/SPS。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。

---

## 🔧 底层技术细节与校验清单

- **原厂基底**：`原厂底包/X9MPS004.bin`（`16,777,216 B`，`$FID = X9MPS004`，`2024-10-09`，正统 C612 `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`，`NCT5532D`，`Setup = 0x7E`，`IntelSetup = 0x17EC`，**3 顶级 FV**，原厂 `GraphicsConsole` / `CsmVideo` 已原生对齐 `800×600`）
- **微码 / FIT / MPDT**：精准移除 `0x000306F2 (rev 0x3D)`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x14)` 与 E5 v4 `0x0406F1 (0x0B000038)`；`MPDT` 固定于 `ffs_end - 0x10`，`FIT[1..3]` 与校验和同步更新，`FIT[4]` 清为 `0xFF`。
- **驱动栈与功耗墙**：`A134C001 v5.6`（`Mgd304A134D`，默认模式 0 等同全动态鸡血，支持 `SmPerfSnap`）+ `PpmInitialize` 三点防覆写补丁（`7 B`）+ `A134S3Pei v5.6`（原厂 `ACPI Sleep State` 仅开放 `Suspend Disabled`，保持 `0`）。
- **原厂原生 ReBAR 双开关**：逐字节保留原厂 `PciBus`（`69,376 B`，与 `X99M GAMING D3/ARGB` 逐字节一致），甜点预设版默认启用 `Above 4G Decoding @ Setup[0x48]` 与 `Re-Size BAR Support @ Setup[0x49]`、禁用 `CSM @ Setup[0x75]`，**无需 `ReBarState.exe`**。
- **菜单解锁与字库**：解锁 `0x03F0`（`GRAYOUT_IF`）、`0x007D`/`0x007E`、`0x0381`、`0x03A3 (PP0_CURT_CFG_CTRL_MSR)`；原厂 `Form 0x0081` 已开放无需插入或平移 `$SPF`；`SimSun 16px` **`916` 字形**（`103` 窄 + `813` 宽），**0 缺字**、术语黑名单 **0** 命中、含 `[Above 4G Decoding]` 防乱码警示。
- **四重默认存储同步**：甜点预设版全量同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（`21/21`）与 `Setup`/`Platform` IFR（`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`[-]`、`PL1 Ovrd=启用` / `Auto` / `Tau=56s`、`C0/C1`、关 `C3/C6` / `ASPM` / `L1 Substates` / `MemTest`、关 `CSM`、开 `Above 4G` / `ReBAR`、`OpROM = UEFI`）；`_DEF` 保留原厂 V1.0 默认值。
- **品牌印记**：`AMITSE` 顶底栏 `SnowMod-X99BIOS` + `SnowModBrandDxe`（`SnowMod-MGD304-v5.6`，`01/01/2027`，保留 Type 2 原厂 `JGINYUE / X99M GAMING D3`）+ `SnowModGopLogoDxe`（`5A90D302`，已将原厂 `7BB28B99` 替换为等长 `PAD`）。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| **`MGD304ZH.ROM`** | `16,777,216` | `bcdad65c493b73c8c47861f199c41020` | `66c2218741b03b05f52e659ecb09976f4624ce239244123687f002ab4b879812` |
| **`MGD304ZH_8M.bin`** | `8,388,608` | `7a7b58f465430a8409421aa3a7a5757d` | `b256bec0fd474dedbaf5be2ef9d509b37c7c315127c3ffb18f7c431a3de3515e` |
| **`MGD304ZH_DEF.ROM`** | `16,777,216` | `1979469f51277b9b4f07866d12399c9d` | `8b2fa58321e419c05a66a02f47163124a6d7c09a5064177ac5a9bdfdf3072f51` |
| **`MGD304ZH_DEF_8M.bin`** | `8,388,608` | `a095296b33635933d523333a4a5c793b` | `34884f1cd126cd5ba13e1a386551a4e664aed092a40cf5d69104bc1aac071a99` |
| [`原厂底包/X9MPS004.bin`](原厂底包/X9MPS004.bin) | `16,777,216` | `f7ff8f5b393460c50931c1202a40b831` | `d14d655761d0b968c1a1d4233f8f3ccb9f8c31dff7e5dbec641346f23239c153` |

## 刷写说明

- **Windows 首选（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\MGD304\`），右键 **`一键刷写BIOS.bat`** → 以管理员身份运行。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat` 或 `X_DOS_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `MGD304ZH.ROM`（或 `MGD304ZH_DEF.ROM`），刷后断电清 CMOS。
