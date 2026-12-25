# 科脑 X99E3 V1.4（`X99P3003`）— SnowMod-X99BIOS v5.5

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `X99E3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `X99E3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> ⚠️ **未实机测试**｜基于 16 MB 编程器备份 `Koenao_X99E3_V1_4_MX25L12833F.BIN`（`$FID = X99P3003`，`02/22/2024`，SMBIOS `INTEL / X99E / V1.0`）适配。**已彻底清洗原备份中残留的 1,505 条运行期脏 NVRAM 变量**，由原厂 `9221315B` 干净工厂模板重建 `FV[0]`。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 科脑 X99E3 V1.4（`$FID = X99P3003`，单路，DDR3，`NCT5532D`） |
| `$FID` | `X99P3003`（独立 FID，SMBIOS `INTEL / X99E / V1.0`） |
| 原厂 BIOS 日期 | `02/22/2024`（8 系桥 `ME 6.0.30.1199` / `PCHSTRP0 = 0x0020D7A2`） |
| 原厂镜像归档 | [`bak/Koenao_X99E3_V1_4_MX25L12833F.BIN`](bak/Koenao_X99E3_V1_4_MX25L12833F.BIN)（16 MB，`MD5=9819999b95dea97babdd32b1b6e68a8f`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 魔改特性

- **彻底清洗运行期脏 NVRAM**：原备份 `FV[0]`（`0x800000..0x840000`）含 1,505 条运行期 NVAR（占用约 250 KB）。本固件已完全擦除并基于原厂 `9221315B` 重建纯净 `StdDefaults` 单记录激活卷，`0x840000..0x880000` 保持全 `0xFF`。
- **精准移除 `0x000306F2` 微码并同步 `FIT` / `MPDT`**：从 `FV[2]` 微码 FFS（`17088572`）仅移除 `0x000306F2 (rev 0x3D)`，保留 `0x000306F1 (0x80000013)`、`0x000406F0 (0x14)` 与 E5 v4 `0x000406F1 (0x0B000038)`，`MPDT` 尾标原位锁定，同步更新 `FIT` 指针（4→3 活跃槽位）与校验和。
- **保留原厂原生 Resizable BAR (`PciBus`)**：原厂 `PciBus`（`69,152 B`，与 `Soyo-X99E-D3` 逐字节一致）已原生支持 ReBAR（`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR），保持零改动并在甜点版四重默认中同时启用，无需 `ReBarState.exe`。
- **`A134C001` v5.5 + `PpmInitialize` 三点防覆写 + `A134S3Pei`**：注入 `A134C001` v5.5（`IntelSetup = 0x17CB`，支持三路独立 `[-]` 负压），应用 `PpmInitialize` (`3FFCAE95`) 三点防覆写补丁并在 `FV[2]` 注入 `A134S3Pei`（原厂 `Setup` IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，保持 `0`）。
- **插入 `Form 0x0081` 与 `$SPF` 偏移同步**：在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID=0x2852`），同步平移 `$SPF` 2,110 处指针并补齐 `CONTROL_INFO` 与 `PageParentID`（`0x25→0x92`）。
- **四重默认同步 + `_DEF` 伴随版 + 品牌双语汉化**：甜点版默认关闭 CSM、启动项过滤设为 `UEFI only`、Storage/Video/Other OpROM 设为 UEFI（原厂 Network OpROM 无 UEFI 项，保持 `0 = Do not launch`）、开启 Above 4G/ReBAR/C0/C1 封装 C 状态、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`（符号默认 `[-]`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`）、反向 `Overclocking Lock = 1`（Disable）；`X99E3ZH_DEF` 全量恢复原厂默认兼容无 GOP 老显卡。内置 `AMITSE` 顶底栏、`SnowModBrandDxe` (`5A90D301`)、`SnowModGopLogoDxe` (`5A90D302`) 与 `SimSun 16px` 双语汉化（899 字形，0 缺字）。

> [!CAUTION]
> **避免中文 BIOS 乱码**：使用 `_DEF` 版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。若已乱码，断电清 CMOS 即可恢复。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`X99E3ZH.ROM`** | `16,777,216 B` | `10117a24cf14416bba4b738b890af012` | `5ad8b216714deda8cfbbe89d1ad294b07b8f5dd722191b77585d91d5dfeb0638` |
| **`X99E3ZH_8M.bin`** | `8,388,608 B` | `20ad1e2dacaec2ff77cde23c66cc8eb1` | `180228ff23f9715c819393cbf61c9c8bdceb1097c1c6af182d316ac1e2399af1` |
| **`X99E3ZH_DEF.ROM`** | `16,777,216 B` | `158d0d2098f2408f5f2dda24f03ffba4` | `a6d3d19c6401c4e6483ce4528034e4f056384397baa45c0caad17ca7ca29df05` |
| **`X99E3ZH_DEF_8M.bin`** | `8,388,608 B` | `84803f0ad856cfd92bf4903b97a2f391` | `50d0c99b4bfd6ece63310985a6f53a5ed221e0014ca05a0aace24e9051d61b96` |
| [`bak/Koenao_X99E3_V1_4_MX25L12833F.BIN`](bak/Koenao_X99E3_V1_4_MX25L12833F.BIN) | `16,777,216 B` | `9819999b95dea97babdd32b1b6e68a8f` | `54bf9c50777f4f78644236cb0c834b67a5c750f6333a338df7445aa76ea54de8` |

## 4. 刷写说明

- **防混刷提示**：请确认主板为科脑 `X99E3 V1.4`（`$FID = X99P3003`，`02/22/2024`，8 系桥 `ME 6.0.30.1199`，`NCT5532D`，SPI `MX25L12833F`），严禁与 `Soyo X99E-D3 (X9P31003)`、`Angxun X99-P3 (X99P3005)`、`KLX99115` 等混刷！
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat` 或 `X_DOS_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `X99E3ZH.ROM`（或 `X99E3ZH_DEF.ROM`），刷后断电清 CMOS。
