# 科脑 X99D4M4 (ZX-X99D4M4 / X99M4004) 中文汉化 + 动态鸡血 + 菜单解锁 + 原生 Resizable BAR 魔改 BIOS

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 默认值与指令级重定位静态校验，尚待实机上电反馈）

基于 e5450.com 收录的 **Envinda (科脑) X99D4M4 (`ZX-X99D4M4 V1.13`, `$FID: X99M4004`, Build 10/30/2023)** 原厂 `16MB` BIOS 底包（`bak/X99D4M4.ROM`）制作，按本仓库规范实现**中英双语界面 + SimSun 16px 点阵中文点阵字库 + 原生 Resizable BAR 开箱启用 + E5 v3 动态鸡血（核/环降压与全核睿频）+ 隐藏超频/内存时序菜单解锁 + 默认电源/性能参数调优**。

---

## 1. 固件校验信息

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| `bak/X99D4M4.ROM` | `16,777,216` 字节 (`16MB`) | 官方/原厂 16MB 完整底包备份（`X99M4004`） | `be54a67067be40407e3c471a7e393621` | `383d618828c9de9202b06f4d3247f1a583b6cc3a45ce16514092ddd2ba40d522` |
| `D4M4ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `61df8c51fea8caad05905c4bb443884e` | `6b5382744ea7b52522478cf2ab37f758a604074ded9ac41ee0c981af114a4f65` |
| `D4M4ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `265df04d16536715273dadabf40a4f85` | `6cc262fac4f517276f408fa8e66c6090604cf43751a508719128757b9b15fa65` |

---

## 2. 核心魔改内容

1. **原厂硬件基座完整保留**
   - 完整保留原厂 `0x000000..0x7FFFFF`（IFD + Intel ME）、板载 SMBIOS/DMI (`DAF4BF89`)、开机 Logo (`Logo.bmp`) 及原厂声卡/网卡/USB/芯片组驱动；仅重打包 `FV_MAIN` (`0x890000..0xD90000`) 与清理微码 (`FV_BB` + `FIT`)、更新默认配置 (`FV_NVRAM`)。
2. **中英双语界面与 SimSun 16px 点阵字库（零缺字）**
   - 完整汉化 `AMITSE` (`B1DA0ADF`)、`Setup` (`899407D7`)、`Platform` (`ABBCE13D`) 三大交互模块，保留 `[Original English Name]` 对照与 `[本固件]` 默认值说明。
   - 在 `AMITSE` 中嵌入从本仓库字体池提取的 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=95`, `wide=791`），覆盖全部 `886` 个独立显示字符，**0 缺失字形**。
3. **动态全核睿频解锁（E5 v3 鸡血 DXE 驱动）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CA`** 字节，对应 `Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`CLR Min Ratio @0x17A6`、`OverClocking Feature @0x161E`）重定位并注入 `A134C001-0001-4C34-9A00-000000000001` DXE 驱动。
   - 当识别到 `0x306F2`（Haswell-EP E5 v3）且开启 `OverClocking Feature` 时，自动应用 BIOS 中设定的核/环电压偏移与最高/最低倍频限制，支持单核最高睿频档位（如 `-20/-45/-70mV` 等微调），可在 BIOS 界面直接修改，无需重新刷写 BIOS。
4. **微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`17088572`, `0xEC0320..0xEC8B20`) 与 `FIT[5]` (`0xD90050`) 移除 Haswell-EP `0x000306F2 rev 0x00000043` 微码（完整保留末尾 `MPDT` 结构），使 E5 v3 动态鸡血可直接生效。
   - 保留 `0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4 正常支持）、`0x000406F0`、`0x000306F0`、`0x000306F1`。
   - Windows 11/10 用户如因系统自带 `mcupdate_GenuineIntel.dll` 自动重刷 306F2 微码导致鸡血失效，可使用同目录 `WIN11_MCUPDATE_TOGGLE.bat` 一键禁用/恢复。
5. **原生 Resizable BAR 开箱即用（无需 ReBarState）**
   - 本板原厂 `PciBus` (`3C1DE39F`) 已原生内置 PCIe Extended Cap `0x15` (Resizable BAR) 枚举逻辑，并直接绑定 `Setup[0x001D]` (`Above 4G Decoding`) 与 `Setup[0x001E]` (`Re-Size BAR Support`)。
   - 本固件保持原厂原生 `PciBus` 不做第三方替换，无需注入 `ReBarDxe`，也**无需运行 `ReBarState.exe`**，默认即启用 `Above 4G Decoding`、`Re-Size BAR Support` 并默认禁用 `CSM Support`（纯 UEFI 引导）。
6. **隐藏超频与内存时序菜单全部解锁**
   - 解锁 `OverClocking Feature`（超频总开关）、`Page Policy`、`Memory Training` 与 `XE Ratio Limit` 隐藏子菜单。
   - 在 `Memory Configuration` (`0x007A`) 内保留原版 `Memory Map` (`0x008A`) 的同时，新增直达 **`Memory Timings & Voltage Override` (`0x0081`)** 入口，可在 BIOS 中直接调节内存命令率 (1N/2N/3N)、主时序 (`tCL`/`tRCD`/`tRP`/`tRAS`)、副时序与内存电压；同步修正 `$SPF` (`FE612B72`) 内全部 `2,111` 处后移的 `Platform` 控件 IFR 偏移（`+15` 字节）。
7. **四重默认存储全同步（含电源管理稳定性预设）**
   - 同步更新 `FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR 默认选项标志：
     - `Above 4G Decoding = Enabled`、`Re-Size BAR Support = Enabled`、`CSM Support = Disabled`
     - `OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`
     - `Package C State limit = C2 state`、`CPU C3 report = Disabled`、`CPU C6 report = Disabled`
     - `PCH DMI ASPM = Disabled`、`PCIe ASPM / L1 Substates = Disabled`、`S3 Suspend = Disabled`（降低鸡血降压高负载或浅休眠掉驱动风险）

---

## 3. 刷写与使用步骤

> [!CAUTION]
> **刷写前务必保证供电稳定，勿在运行高负载程序时刷写；首次尝试建议优先使用 `FLASH_WINDOWS_D4M4_BIOS_ONLY.bat`（仅刷 8MB BIOS 区）。**

### 方法 A：Windows 64 位下刷写（推荐）
1. 解压整个 `Envinda-X99D4M4` 文件夹到纯英文路径（例如 `D:\Envinda-X99D4M4`）。
2. 右键以管理员身份运行（或直接双击自动提权）：
   - **推荐**：`FLASH_WINDOWS_D4M4_BIOS_ONLY.bat` —— 自动备份当前 8MB BIOS 区为 `BACKUP_BIOS_PRE_D4M4.BIN`，然后写入 `D4M4ZH_8M.bin`（不动原厂 IFD/ME）。
   - **整片刷写**：`FLASH_WINDOWS_D4M4_FULL.bat` —— 自动备份当前 16MB 完整镜像为 `BACKUP_PRE_D4M4.BIN`，然后写入 `D4M4ZH.ROM`。
3. 当 Intel FPT 提示确认时按 `Y` 继续。
4. 刷写完成后关机断电（或进 BIOS 按 `F3` 加载优化默认值 + `F4` 保存退出）。

### 方法 B：DOS 启动盘下刷写
1. 将本目录文件复制到 FAT32 DOS 启动 U 盘。
2. 开机从 DOS U 盘引导进入命令行后执行 `X_D4M4.bat`（会先自动备份 `BACKUP.BIN`，再刷入 `D4M4ZH.ROM`）；如已自行留存完整备份可使用 `X_D4M4_NOBACKUP.bat`。
3. 同目录 `fparts.txt` 已补充常见 `W25Q128BV/FV/JVQ` 与 `XM25QH128D/A` 等 16MB SPI Flash 定义。

### 方法 C：编程器救砖 / 回退原厂
- 如需恢复出厂 BIOS，使用同目录 `bak/X99D4M4.ROM`（或刷机脚本生成的 `BACKUP_PRE_D4M4.BIN`）配合 CH341A / XGecu 等编程器写入，或直接在 Windows 下用 FPT 刷回。

---

## 4. 致谢
- 感谢 [e5450.com](https://e5450.com/socket-2011-3/envinda-x99d4m4/) 收录并提供该主板原厂固件与芯片规格资料。
- 延续本仓库 [X99-Bilingual-Modded-BIOS](https://github.com/snow930/X99-Bilingual-Modded-BIOS) 的双语汉化、字体嵌入与鸡血/原生 ReBAR 标准构建规范。
