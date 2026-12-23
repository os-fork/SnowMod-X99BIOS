# 科脑系 X99（`KLX99115`）— SnowMod-X99BIOS v5.5

> ⚠️ **未实机测试**｜基于玩家提供的 16 MB 未知主板备份 `YBIOS.rom`（`$FID = KLX99115`，`12/03/2024`，SMBIOS `INTEL / X99`）适配。经与全仓底包查重无重复，与科脑 `KLX99` 系列（`ZX-X99D3 V1.5` / `EV3 V2.0` / `D3M4`）高度同源。**已彻底清洗原备份中残留的 904+856 条运行 NVRAM 变量**，由原厂 `9221315B` 干净工厂模板重构 `FV[0]` 并清空 `FV[1]`。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 科脑系 X99（PCB 丝印待确认，`$FID = KLX99115`，单路，`NCT5532D`） |
| `$FID` | `KLX99115`（独立 FID，SMBIOS `INTEL / X99`） |
| 原厂 BIOS 日期 | `12/03/2024`（8 系桥 ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783`） |
| 原厂镜像归档 | [`bak/YBIOS.rom`](bak/YBIOS.rom)（16 MB，`MD5=2818862936a6b2146e517bb0e3387fcd`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 魔改特性

- **彻底清洗运行期脏 NVRAM**：原备份 `FV[0]` 含 904 条、`FV[1]` 含 856 条运行变量。本固件已完全擦除，基于原厂 `9221315B` 重建纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`。
- **修复原厂 `FIT` 微码指针偏差（`+0x210`）**：原厂 `YBIOS.rom` 已不含 `0x000306F2` 微码（保留 `0x406F0` / `0x406F1 rev 0x0B000036` / `0x306F0` / `0x306F1` 与 `MPDT`），但 `FIT[1..4]` 全部偏早 `-0x210` 字节；本固件已修复全部 4 个 `Type=0x01` 指针至真实微码地址并重算 `FIT` 校验和。
- **保留原厂原生 Resizable BAR (`PciBus`)**：反汇编确认原厂 `PciBus`（`69,216 B`）已原生支持 ReBAR（`Setup[0x1D]` Above 4G / `Setup[0x1E]` Re-Size BAR），保持零改动并在甜点版四重默认中同时启用，无需 `ReBarState.exe`。
- **`A134C001` v5.5 + `PpmInitialize` 三点防覆写 + `A134S3Pei`**：注入 `A134C001` v5.5（`IntelSetup = 0x17CA`，支持三路独立 `[-]` 负压），应用 `PpmInitialize` (`3FFCAE95`) 三点防覆写补丁并在 `FV[3]` 注入 `A134S3Pei`（原厂 `Setup` IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，保持 `0`）。
- **解锁隐藏菜单、`Form 0x0081` + `.rsrc` 扩容与 `$SPF` 同步**：解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`；扩容 `Platform` `.rsrc`（`+0x20` 并平移 `.reloc`）后在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID=0x2852`），同步平移 `$SPF` 2,111 处指针并补齐 `CONTROL_INFO` 与 `PageParentID`。
- **显示模式对齐 + 四重默认同步 + `_DEF` 伴随版 + 品牌双语汉化**：`GraphicsConsole` / `CsmVideo` Mode 0 对齐为 `800×600`；甜点版默认关闭 CSM、OpROM 统一 UEFI、开启 Above 4G/ReBAR/C0/C1 封装 C 状态、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`（符号默认 `[-]`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`）、反向 `Overclocking Lock = 1`（Disable）；`KL115ZH_DEF` 全量恢复原厂默认兼容无 GOP 老显卡。内置 `AMITSE` 顶底栏、`SnowModBrandDxe` (`5A90D301`)、`SnowModGopLogoDxe` (`5A90D302`) 与 `SimSun 16px` 双语汉化（890 字形，0 缺字）。

> [!CAUTION]
> **避免中文 BIOS 乱码**：使用 `_DEF` 版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。若已乱码，断电清 CMOS 即可恢复。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`KL115ZH.ROM`** | `16,777,216 B` | `0d572fcbb23891e672111f8aa5237677` | `e8c3cc9d524369ae72a473d0e25bb6335d4ed3a801be769ed4d3a01c2c4bc21f` |
| **`KL115ZH_8M.bin`** | `8,388,608 B` | `9572eb546157fafcbe3bff05ccf985f9` | `f09ce4c56412c9de8a86fccd2571f77a06b58d2c9c773c5d5f122596e28d445a` |
| **`KL115ZH_DEF.ROM`** | `16,777,216 B` | `15e28cd582bc42a47e7bd4decca80422` | `9ba95ef17f88191f44d584aa0b30ff1d167a3f61e317c404d11007f1f2c5c839` |
| **`KL115ZH_DEF_8M.bin`** | `8,388,608 B` | `8fb5ef4b2079f4c209e3b86ec12876e2` | `8f5e38bdbd4c07c02ffe29c1ca6930cadbea2617c870c7d5930cde8d2dfc59cd` |
| [`bak/YBIOS.rom`](bak/YBIOS.rom) | `16,777,216 B` | `2818862936a6b2146e517bb0e3387fcd` | `4415c9d866c51d49f17517bf50217358dc1512f74daec78ced698d47a0573867` |

## 4. 刷写说明

- **防混刷提示**：请确认主板 `$FID = KLX99115`（`12/03/2024`，8 系桥 `ME 9.1.37.1002`，`NCT5532D`），严禁与 `KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205` 等混刷！
- **Windows 刷写**：管理员运行 `FLASH_WINDOWS_KL115_BIOS_ONLY.bat`（推荐）或 `FLASH_WINDOWS_KL115_FULL.bat`。无 UEFI GOP 老显卡请选择 `_DEF` 版。
- **DOS 刷写**：使用 `X_KL115.bat` 或 `X_KL115_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `KL115ZH.ROM`（或 `KL115ZH_DEF.ROM`），刷后断电清 CMOS。
