# 科脑系 X99（`KLX99115`）— SnowMod-X99BIOS v5.6

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `KL115ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `KL115ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `KL115ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `KL115ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `KL115ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `KL115ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> ⚠️ **未实机测试**｜基于玩家提供的 16 MB 未知主板备份 `YBIOS.rom`（`$FID = KLX99115`，`12/03/2024`，SMBIOS `INTEL / X99`）适配。经与全仓底包查重无重复，与科脑 `KLX99` 系列（`ZX-X99D3 V1.5` / `EV3 V2.0` / `D3M4`）高度同源。**已彻底清洗原备份中残留的 904+856 条运行 NVRAM 变量**，由原厂 `9221315B` 干净工厂模板重构 `FV[0]` 并清空 `FV[1]`。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 科脑系 X99（PCB 丝印待确认，`$FID = KLX99115`，单路，`NCT5532D`） |
| `$FID` | `KLX99115`（独立 FID，SMBIOS `INTEL / X99`） |
| 原厂 BIOS 日期 | `12/03/2024`（8 系桥 ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783`） |
| 原厂镜像归档 | [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom)（16 MB，`MD5=2818862936a6b2146e517bb0e3387fcd`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 魔改特性

- **彻底清洗运行期脏 NVRAM**：原备份 `FV[0]` 含 904 条、`FV[1]` 含 856 条运行变量。本固件已完全擦除，基于原厂 `9221315B` 重建纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`。
- **修复原厂 `FIT` 微码指针偏差（`+0x210`）**：原厂 `YBIOS.rom` 已不含 `0x000306F2` 微码（保留 `0x406F0` / `0x406F1 rev 0x0B000036` / `0x306F0` / `0x306F1` 与 `MPDT`），但 `FIT[1..4]` 全部偏早 `-0x210` 字节；本固件已修复全部 4 个 `Type=0x01` 指针至真实微码地址并重算 `FIT` 校验和。
- **保留原厂原生 Resizable BAR (`PciBus`)**：反汇编确认原厂 `PciBus`（`69,216 B`）已原生支持 ReBAR（`Setup[0x1D]` Above 4G / `Setup[0x1E]` Re-Size BAR），保持零改动并在甜点预设版四重默认中同时启用，无需 `ReBarState.exe`。
- **`A134C001` v5.6 + `PpmInitialize` 三点防覆写 + `A134S3Pei`**：注入 `A134C001` v5.6（`IntelSetup = 0x17CA`，支持三路独立 `[-]` 负压），应用 `PpmInitialize` (`3FFCAE95`) 三点防覆写补丁并在 `FV[3]` 注入 `A134S3Pei`（原厂 `Setup` IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，保持 `0`）。
- **解锁隐藏菜单、`Form 0x0081` + `.rsrc` 扩容与 `$SPF` 同步**：解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`；扩容 `Platform` `.rsrc`（`+0x20` 并平移 `.reloc`）后在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID=0x2852`），同步平移 `$SPF` 2,111 处指针并补齐 `CONTROL_INFO` 与 `PageParentID`。
- **显示模式对齐 + 四重默认同步 + `_DEF` 伴随版 + 品牌双语汉化**：`GraphicsConsole` / `CsmVideo` Mode 0 对齐为 `800×600`；甜点预设版默认关闭 CSM、OpROM 统一 UEFI、开启 Above 4G/ReBAR/C0/C1 封装 C 状态、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`（符号默认 `[-]`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`）、反向 `Overclocking Lock = 1`（Disable）；`KL115ZH_DEF` 全量恢复原厂默认兼容无 GOP 老显卡。内置 `AMITSE` 顶底栏、`SnowModBrandDxe` (`5A90D301`)、`SnowModGopLogoDxe` (`5A90D302`) 与 `SimSun 16px` 双语汉化（890 字形，0 缺字）。

> [!CAUTION]
> **避免中文 BIOS 乱码**：使用 `_DEF` 版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。若已乱码，断电清 CMOS 即可恢复。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`KL115ZH.ROM`** | `16,777,216 B` | `883fe056bed5df3506e34cb55bda008c` | `0998de218ecba2e4dd4b19710d47f8b1cf533b1f3b51a435ff24a8ed1e1d70b1` |
| **`KL115ZH_8M.bin`** | `8,388,608 B` | `689d6d9df6261d5b75a3dfb85468c73e` | `9c507e11fe94598bb4ec4a9eec0b6b09d739f7d7b28f933b70a9b35e8b7afe55` |
| **`KL115ZH_DEF.ROM`** | `16,777,216 B` | `8a743b2d19e5ef1ca9dfb1ae99ca845c` | `f32312fa65451d5ece14ff03b1be709b831fd4179f59c7ce8b0166683a2b41cc` |
| **`KL115ZH_DEF_8M.bin`** | `8,388,608 B` | `6688888c03e70f05652830fc6629e0aa` | `ea8b209fef34750e10185133dffc9e355ee55702b7787873d1e18d9f1d92e2ce` |
| [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) | `16,777,216 B` | `2818862936a6b2146e517bb0e3387fcd` | `4415c9d866c51d49f17517bf50217358dc1512f74daec78ced698d47a0573867` |

## 4. 刷写说明

- **防混刷提示**：请确认主板 `$FID = KLX99115`（`12/03/2024`，8 系桥 `ME 9.1.37.1002`，`NCT5532D`），严禁与 `KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205` 等混刷！
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat` 或 `X_DOS_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `KL115ZH.ROM`（或 `KL115ZH_DEF.ROM`），刷后断电清 CMOS。
