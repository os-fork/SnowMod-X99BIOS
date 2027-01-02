# 火神革命 HSGM X99-CF4 — SnowMod-X99BIOS v5.6

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `CF4ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `CF4ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `CF4ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `CF4ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `CF4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `CF4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> ⚠️ **未实机测试**｜基于玩家提供的 16 MB 完整备份 `火神革命CF4备份.rom`（`$FID = G3X99907`，`10/12/2020`）适配。**已彻底清洗玩家备份中残留的 273+195 条运行 NVRAM 变量**（含个人启动项与自定义 BIOS 设置），由原厂 `9221315B` 干净工厂模板重构 `FV[0]` 并清空 `FV[1]`。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 火神革命 (HSGM) X99-CF4（DDR4，单路） |
| `$FID` | `G3X99907`（独立 FID，SMBIOS `HSGM / X99`） |
| 原厂 BIOS 日期 | `10/12/2020`（8 系桥 ME `9.1.40.1000` / `PCHSTRP0 = 0x0020D483`） |
| 原厂镜像归档 | [`原厂底包/HSGM_CF4_stock.rom`](原厂底包/HSGM_CF4_stock.rom)（16 MB，`MD5=cb601aca69132866bf3b073594877a8b`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 魔改特性

- **彻底清洗玩家备份脏 NVRAM**：原机备份 `FV[0]` 含 273 条、`FV[1]` 含 195 条玩家运行变量（含个人 `BootOrder`/`Boot0000`/`Setup`/`IntelSetup`）。本固件已完全擦除玩家变量，基于原厂 `9221315B` 重建纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`。
- **移植同源原生 Resizable BAR (`PciBus`)**：`CF4` 原厂 `PciBus`（`68,800 B`）与 `HSGM-X99-PF4` 原厂仅相差 1 字节（`Setup` 长度 `@0xE3A7: 0x57 vs 0x53`）。本固件移植 `PF4` 原生 ReBAR `PciBus`（`69,440 B`），将 `GetVariable("Setup")` 缓冲精确修补为 `0x57`（`@0xE5D4`），反汇编确认 `Above 4G` 与 `ReBAR` 均绑定 `Setup[0x1E]`，甜点预设版默认开启，无需 `ReBarState.exe`。
- **微码清理、`A134C001` v5.6 与 `A134S3Pei`**：仅移除 `0x000306F2 rev 0x3D`（保留 `0x306F1`/`0x406F0`/`0x406F1 rev 0x0B00002E`、`MPDT` 与 `FIT`）；注入 `A134C001` v5.6（`IntelSetup = 0x17CB`）并应用 `PpmInitialize`（`sigA`）三点防覆写补丁；在 `FV[3]` 空闲槽位注入 32 位 XIP `A134S3Pei`。
- **解锁隐藏菜单与 `Form 0x0081` + `$SPF` 同步**：解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID=0x2852`），同步平移 `$SPF` 2,112 处偏移指针并补齐 `CONTROL_INFO` 与 `PageParentID`。
- **解除原厂 `UncoreInitPeim` 命令时序（Command Timing）`3N` 硬编码锁（2026-12-22 修复，方案 B）**：排查发现原厂 `UncoreInitPeim`（`0x8E261`）直接硬编码 `mov byte ptr [esi+0x3d5], 3`，无视 BIOS 菜单设置。本版通过 `.text` 尾部 `0x926C0` Trampoline 补丁动态读取 `IntelSetup+0x1245`：**选 `自动 (0)`（或非法值 `>3`）仍安全回退原厂 `3N` 保底兼容；手动选 `1N / 2N / 3N` 按玩家设定真实生效**。
- **四重默认同步 + `_DEF` 伴随版 + 品牌双语汉化**：甜点预设版默认关闭 CSM、OpROM 统一 UEFI、开启 Above 4G/ReBAR/S3/C0/C1 封装 C 状态、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`（符号默认 `[-]`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`）、禁用 C3/C6 与 `PCH DMI ASPM`；`CF4ZH_DEF` 全量恢复原厂默认以兼容无 GOP 老显卡。内置 `AMITSE` 顶底栏、`SnowModBrandDxe` (`5A90D301`)、`SnowModGopLogoDxe` (`5A90D302`) 与 `SimSun 16px` 双语汉化（901 字形，0 缺字）。

> [!CAUTION]
> **避免中文 BIOS 乱码**：使用 `_DEF` 版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。若已乱码，断电清 CMOS 即可恢复。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`CF4ZH.ROM`** | `16,777,216 B` | `e5e1e622ec7fdaa749dc9bf32ad53414` | `0c4bd6ce1432137862a92b19b4e7abe94ddf242db787d2551d7e38a3391f0f4b` |
| **`CF4ZH_8M.bin`** | `8,388,608 B` | `acd29a37ad3fe85d8708db897a8698c1` | `08248bd3079a3d15333d5dd99bf73aa80c48c3863cad3924981532c007b1603b` |
| **`CF4ZH_DEF.ROM`** | `16,777,216 B` | `87387458bf88a7b9151d0ef7a2743634` | `5150bf899ae16885dd7e454a9e6fa280388df818dc19da8175bc6eaa43abe451` |
| **`CF4ZH_DEF_8M.bin`** | `8,388,608 B` | `74316c518f93b2f0e6054aa93dd0f3d7` | `4e7b4207b19b4518f6d57b94b66bb40e8553f185f65720d9150923979b94cb02` |
| [`原厂底包/HSGM_CF4_stock.rom`](原厂底包/HSGM_CF4_stock.rom) | `16,777,216 B` | `cb601aca69132866bf3b073594877a8b` | `ee4ee05ec822b4029aafcfdfc660bba7e6f37f153bae81a10d30a3da641abe00` |

## 4. 刷写说明

- **防混刷提示**：请确认主板为 **火神革命 X99-CF4**（DDR4，`$FID=G3X99907`，`10/12/2020`），严禁与 `PF4/PF7/YF3 (G3X99911)` 或 `S680 (FLX99011)` 混刷！
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat` 或 `X_DOS_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `CF4ZH.ROM`（或 `CF4ZH_DEF.ROM`），刷后断电清 CMOS。
