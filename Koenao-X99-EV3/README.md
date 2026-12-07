# 科脑 / PlexHD X99-EV3 (`ZX-99EV3 V1.51` / `A9EV3403`) 中文汉化 + 动态鸡血 + 菜单解锁 + 原生 Resizable BAR 魔改 BIOS

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 默认值与指令级重定位静态校验，尚待实机上电反馈）

> [!IMPORTANT]
> **必看：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `ReBAR / Re-Size BAR` 选项？**
> - **不是漏加了 ReBAR，而是与 `大于 4G 地址解码` 单开关绑定联动**：`ZX-99EV3 V1.51` 原厂底包（`ZX-99EV3_V1.51.rom`）的菜单与 `$SPF` 数据表中本身没有预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中，**`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`，这是正常现象**；
> - **开箱已自动开启，无需手动再找开关**：本固件已移植原生 ReBAR 版 `PciBus` 驱动，并将 `Re-Size BAR` 直接绑定到 **`大于 4G 地址解码`**（默认已设为 **`启用`**，同时 **`CSM 兼容支持`** 默认已设为 **`禁用`**）；
> - **如何确认是否生效 / 如何关闭**：刷完清 CMOS 或按 `F3` 加载默认后直接进系统，用 **GPU-Z** 查看主界面 `Resizable BAR` 显示为 **`Enabled`**（或点击查看各项条件全为 `Yes`）即可，**无需运行 `ReBarState.exe`**；若个别老显卡/设备需要关闭 ReBAR，只需在 BIOS 中将 `大于 4G 地址解码` 改为 `禁用` 即可。

基于 e5450.com 收录的 **PlexHD / Atermiter / 科脑 `ZX-99EV3 V1.51`（`$FID: A9EV3403`, Build `03/31/2023`）** 原厂 `16MB` BIOS 底包（`bak/ZX-99EV3_V1.51.rom`）制作。经核对早期 `V1.31 (KLX99109)` 与最新 `V1.51 (A9EV3403)` 的 IFD 分区、Intel ME (`11.0.9.1`)、`NCT5532D` Super I/O、声卡 `Azalia` 与 `IntelSetup (0x17CA)` 硬件基座一致，且 `V1.51` 新增了 Realtek UEFI UNDI 驱动（`8D59EBC8`）并更新了固件结构，故统一基于最新 `V1.51` 原厂底包按本仓库规范深度定制。

---

## 1. 固件校验信息

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| `bak/ZX-99EV3_V1.51.rom` | `16,777,216` 字节 (`16MB`) | 原厂 `ZX-99EV3 V1.51` 16MB 底包备份（`A9EV3403`） | `a7030e1c38acf8245fcc83eb81bfcaa6` | `375734107e30855a40ab459a4d63aeda12cb10788d9ebc22f7767f0487a6d756` |
| `EV3ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `79eda2a50d07f756967950411689b132` | `2665f19ba418ec27f3488213cbc8a86e8fbc6dda89fc83f071b5935b7422dd80` |
| `EV3ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `8cff07a1ef765b2e20e9a05da1d358e1` | `cf2f4bb4f32381a1bf589bc142ecfcbe504b74420fec8c16a164a4ee3651079e` |

---

## 2. 核心魔改内容

1. **原厂硬件基座完整保留**
   - 完整保留原厂 `0x000000..0x7FFFFF`（IFD + Intel ME）、`FV_NVRAM` 边界结构、板载 SMBIOS/DMI (`DAF4BF89`)、开机 Logo (`Logo.bmp`)、`NCT5532D` SmartFan 温控、Realtek UEFI UNDI (`8D59EBC8`) 及原厂声卡/USB/NVMe 驱动；仅重打包 `FV_MAIN` (`0x890000..0xD90000`)、清理 `0x306F2` 微码 (`FV_BB` + `FIT`) 并同步更新默认存储。
2. **中英双语界面与 SimSun 16px 点阵字库（零缺字）**
   - 完整汉化 `AMITSE` (`B1DA0ADF`, 152 条)、`Setup` (`899407D7`, 左栏 471 条 / 帮助 111 条) 与 `Platform` (`ABBCE13D`, 左栏 4,080 条 / 帮助 862 条)，保留 `[Original English Name]` 英文原名对照与 `[本固件]` 实效说明。
   - 在 `AMITSE` 中从零构建嵌入 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=103`, `wide=796`，共 `899` 个字形），经独立校验覆盖全固件全部字符，**0 缺失字形**、**0 机翻黑名单词**。
3. **动态全核睿频解锁（`A134C001` E5 v3 鸡血 DXE 驱动）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CA`** 字节，对应 `OverClocking Feature @0x161E`、`Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`CLR Min Ratio @0x17A6`）注入精确匹配的 `A134C001-0001-4C34-9A00-000000000001` DXE 驱动。
   - 当识别到 `0x306F2`（Haswell-EP E5 v3）且 `MSR 0x8B == 0`、开启 `超频功能总开关` 时，自动解锁单核最高全核睿频，放宽默认功耗墙至 `PL1=220W / PL2=250W`，并动态下发核/环倍频与独立负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）。
   - **提示**：调整电压偏移时，下方 `偏移符号` 必须选 **`[-]`**（填 `[+]` 无效）。
4. **精准微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`0xEC0360..0xEC8B60`) 与 `FIT[5]` (`0xD90050`) 移除 Haswell-EP `0x000306F2 rev 0x43` 微码，**完整保留末尾 `MPDT` 结构** (`0xEC8B60`) 及 `0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4）、`0x000406F0`、`0x000306F0`、`0x000306F1` 微码。
   - Windows 11/10 用户如因系统自带 `mcupdate_GenuineIntel.dll` 自动加载 306F2 微码导致鸡血失效，可使用同目录 `WIN11_MCUPDATE_TOGGLE.bat` 一键安全旁路/还原。
5. **移植原生 Resizable BAR `PciBus` 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarState.exe`）**
   - 从本仓库实机验证的 [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 移植官方原生 ReBAR `PciBus` (`3C1DE39F`) 模块并完成针对本板 `Setup (0x4F)` / `IntelSetup (0x17CA)` 结构的二进制偏移重定位；
   - 由于原厂 `ZX-99EV3 V1.51` 菜单结构中未预留独立 `Re-Size BAR Support` 选项位，本固件将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x17]`）**——**BIOS 菜单里“大于 4G 地址解码”下方不会出现单独的 ReBAR 选项（紧接着是 `SR-IOV 虚拟化支持`），请勿误以为未集成**；
   - 默认启用 `Above 4G Decoding` 并默认禁用 `CSM Support`，**开机即自动激活原生 Resizable BAR，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`**，无需外挂 `ReBarDxe` 或运行 `ReBarState.exe`（若需关闭 ReBAR，将`大于 4G 地址解码`设为`禁用`即可）。
6. **隐藏超频与内存时序菜单全部解锁**
   - 解锁 `OverClocking Feature`（超频设置）、`Page Policy`（页面策略）、`Memory Training`（内存训练）与 `XE Ratio Limit`（XE 倍频限制）隐藏子菜单。
   - 在 `Memory Configuration` 内保留原版 `Memory Map` 的同时，新增直达 **`Memory Timings & Voltage Override` (`0x0081`)** 入口，可在 BIOS 中直接调节内存命令率 (1N/2N/3N)、主时序 (`tCL`/`tRCD`/`tRP`/`tRAS`)、副时序与内存电压；同步修正 `$SPF` (`FE612B72`) 内全部 `2,113` 处后移的 `Platform` 控件 IFR 偏移（`+15` 字节）。
7. **四重默认存储全同步（含原厂活跃链表尾节点 & 稳定性预设）**
   - 同步更新 `FV_NVRAM StdDefaults`（含活跃 NVRAM 链表尾节点 `Setup @0x80AB07` / `IntelSetup @0x810D74`）、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR 默认选项标志：
     - `Above 4G Decoding = Enabled`（联动开启原生 ReBAR）、`CSM Support = Disabled`、`Storage / Video / Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`
     - `OverClocking Feature = Enabled`、`Overclocking Lock = Disable`
     - `CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3 report = Disable`、`CPU C6 report = Disable`
     - `PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disable`、`Command Timing = Auto`

---

## 3. 刷写与使用步骤

> [!CAUTION]
> **刷写前务必保证供电稳定，勿在运行高负载程序时刷写；首次尝试建议优先使用 `FLASH_WINDOWS_EV3_BIOS_ONLY.bat`（仅刷 8MB BIOS 区）。**

### 方法 A：Windows 64 位下刷写（推荐）
1. 解压整个 `Koenao-X99-EV3` 文件夹到纯英文短路径（例如 `D:\Koenao-X99-EV3`）。
2. 右键以管理员身份运行（或双击自动提权）：
   - **推荐**：`FLASH_WINDOWS_EV3_BIOS_ONLY.bat` —— 自动备份当前 8MB BIOS 区为 `BACKUP_BIOS_PRE_EV3.BIN`，然后写入 `EV3ZH_8M.bin`（不动原厂 IFD/ME）。
   - **整片刷写**：`FLASH_WINDOWS_EV3_FULL.bat` —— 自动备份当前 16MB 完整镜像为 `BACKUP_PRE_EV3.BIN`，然后写入 `EV3ZH.ROM`。
3. 当 Intel FPT 提示确认时按 `Y` 继续。
4. 刷写完成后关机断电清 CMOS（或进 BIOS 按 `F3` 加载优化默认值 + `F4` 保存退出）。

### 方法 B：DOS 启动盘下刷写
1. 将本目录文件复制到 FAT32 DOS 启动 U 盘。
2. 开机从 DOS U 盘引导进入命令行后执行 `X_EV3.bat`（会先自动备份 `BACKUP.BIN`，再刷入 `EV3ZH.ROM`）；如已自行留存完整备份可使用 `X_EV3_NOBACKUP.bat`。
3. 同目录 `fparts.txt` 已补充常见 `W25Q128BV/FV/JVQ` 与 `XM25QH128D/A` 等 16MB SPI Flash 定义。

### 方法 C：编程器救砖 / 回退原厂
- 如需恢复出厂 BIOS，使用同目录 `bak/ZX-99EV3_V1.51.rom`（或刷机脚本生成的 `BACKUP_PRE_EV3.BIN`）配合 CH341A / XGecu 等编程器写入，或直接在 Windows 下用 FPT 刷回。

---

## 4. 致谢
- 感谢 [e5450.com](https://e5450.com/socket-2011-3/plexhd-x99/) 收录并提供 `ZX-99EV3` 全系列原厂固件与硬件资料。
- 延续本仓库 [SnowMod-X99BIOS](https://github.com/snow930/SnowMod-X99BIOS) 的双语汉化、字体嵌入、鸡血驱动与原生 ReBAR 移植标准构建规范。
