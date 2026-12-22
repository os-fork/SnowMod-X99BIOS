# 火神革命 HSGM X99-CF4 — SnowMod-X99BIOS v5.4

> ⚠️ **未实机测试**｜基于玩家提供的 16 MB 完整备份 `火神革命CF4备份.rom`（`$FID = G3X99907`，`10/12/2020`）适配。**已彻底清洗玩家备份中残留的 273+195 条运行 NVRAM 变量**（含个人启动项与自定义 BIOS 设置），由原厂 `9221315B` 干净工厂模板重构 `FV[0]` 并清空 `FV[1]`。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 火神革命 (HSGM) X99-CF4（DDR4，单路） |
| `$FID` | `G3X99907`（独立 FID，SMBIOS `HSGM / X99`） |
| 原厂 BIOS 日期 | `10/12/2020`（8 系桥 ME `9.1.40.1000` / `PCHSTRP0 = 0x0020D483`） |
| 原厂镜像归档 | [`bak/HSGM_CF4_stock.rom`](bak/HSGM_CF4_stock.rom)（16 MB，`MD5=cb601aca69132866bf3b073594877a8b`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 魔改特性

- **彻底清洗玩家备份脏 NVRAM**：原机备份 `FV[0]` 含 273 条、`FV[1]` 含 195 条玩家运行变量（含个人 `BootOrder`/`Boot0000`/`Setup`/`IntelSetup`）。本固件已完全擦除玩家变量，基于原厂 `9221315B` 重建纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`。
- **移植同源原生 Resizable BAR (`PciBus`)**：`CF4` 原厂 `PciBus`（`68,800 B`）与 `HSGM-X99-PF4` 原厂仅相差 1 字节（`Setup` 长度 `@0xE3A7: 0x57 vs 0x53`）。本固件移植 `PF4` 原生 ReBAR `PciBus`（`69,440 B`），将 `GetVariable("Setup")` 缓冲精确修补为 `0x57`（`@0xE5D4`），反汇编确认 `Above 4G` 与 `ReBAR` 均绑定 `Setup[0x1E]`，甜点版默认开启，无需 `ReBarState.exe`。
- **微码清理、`A134C001` v5-C 与 `A134S3Pei`**：仅移除 `0x000306F2 rev 0x3D`（保留 `0x306F1`/`0x406F0`/`0x406F1 rev 0x0B00002E`、`MPDT` 与 `FIT`）；注入 `A134C001` v5-C（`IntelSetup = 0x17CB`）并应用 `PpmInitialize`（`sigA`）三点防覆写补丁；在 `FV[3]` 空闲槽位注入 32 位 XIP `A134S3Pei`。
- **解锁隐藏菜单与 `Form 0x0081` + `$SPF` 同步**：解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID=0x2852`），同步平移 `$SPF` 2,112 处偏移指针并补齐 `CONTROL_INFO` 与 `PageParentID`。
- **解除原厂 `UncoreInitPeim` 命令时序（Command Timing）`3N` 硬编码锁（2026-12-22 修复，方案 B）**：排查发现原厂 `UncoreInitPeim`（`0x8E261`）直接硬编码 `mov byte ptr [esi+0x3d5], 3`，无视 BIOS 菜单设置。本版通过 `.text` 尾部 `0x926C0` Trampoline 补丁动态读取 `IntelSetup+0x1245`：**选 `自动 (0)`（或非法值 `>3`）仍安全回退原厂 `3N` 保底兼容；手动选 `1N / 2N / 3N` 按玩家设定真实生效**。
- **四重默认同步 + `_DEF` 伴随版 + 品牌双语汉化**：甜点版默认关闭 CSM、OpROM 统一 UEFI、开启 Above 4G/ReBAR/S3/C2 封装 C 状态、`Core/CLR/SA` 偏移符号默认 `[-]` (`0 mV`)、禁用 C3/C6 与 `PCH DMI ASPM`；`CF4ZH_DEF` 全量恢复原厂默认以兼容无 GOP 老显卡。内置 `AMITSE` 顶底栏、`SnowModBrandDxe` (`5A90D301`)、`SnowModGopLogoDxe` (`5A90D302`) 与 `SimSun 16px` 双语汉化（901 字形，0 缺字）。

> [!CAUTION]
> **避免中文 BIOS 乱码**：使用 `_DEF` 版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。若已乱码，断电清 CMOS 即可恢复。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`CF4ZH.ROM`** | `16,777,216 B` | `6a77cd431117598153ebe4ee04d1b53a` | `0094458560ee61c203a3efb40cfcb9aadd165c43bab33a6bc6a54e06af6f60c2` |
| **`CF4ZH_8M.bin`** | `8,388,608 B` | `97c1e02d6971f99e98b4f9438520fbd4` | `b11b891b18087602e36eb69ca07dc0453c73339fd0a9d4b24b41df6d1b62ee42` |
| **`CF4ZH_DEF.ROM`** | `16,777,216 B` | `3808da3535a69574ba84ea517d7e4b8f` | `3bf8757d8bc2be9f6362e8dc9fb2d134a970eb9a821a1afa5455d8e754e9a267` |
| **`CF4ZH_DEF_8M.bin`** | `8,388,608 B` | `f5aa2d0532d6b3ec500f68af7b567e9f` | `d0747ee7b4435df92940753b83d40216c61eed295fb345cb8581f789a279209b` |
| [`bak/HSGM_CF4_stock.rom`](bak/HSGM_CF4_stock.rom) | `16,777,216 B` | `cb601aca69132866bf3b073594877a8b` | `ee4ee05ec822b4029aafcfdfc660bba7e6f37f153bae81a10d30a3da641abe00` |

## 4. 刷写说明

- **防混刷提示**：请确认主板为 **火神革命 X99-CF4**（DDR4，`$FID=G3X99907`，`10/12/2020`），严禁与 `PF4/PF7/YF3 (G3X99911)` 或 `S680 (FLX99011)` 混刷！
- **Windows 刷写**：管理员运行 `FLASH_WINDOWS_CF4_BIOS_ONLY.bat`（推荐）或 `FLASH_WINDOWS_CF4_FULL.bat`。无 UEFI GOP 老显卡请选择 `_DEF` 版。
- **DOS 刷写**：使用 `X_CF4.bat` 或 `X_CF4_NOBACKUP.bat`。
- **编程器**：整片写入 16 MB `CF4ZH.ROM`（或 `CF4ZH_DEF.ROM`），刷后断电清 CMOS。
