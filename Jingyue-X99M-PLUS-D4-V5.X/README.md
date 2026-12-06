# 精粤 JGINYUE X99M-PLUS D4 V5.X（`X9MP2014`）双语全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 刷写套件

基于精粤官网 **2024-06-14 版 X99M PLUS D4 V5.X 主板 BIOS** 套件（来源：<https://jginyue.com.cn/index/Article/show/cat_id/48/id/76>，套件内原厂底包 `JGINYUE_X99M.bin`，`$FID = X9MP2014`，SMBIOS `JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`，并同步集成 `JX_BIOS.bin` 的 `0x306F2` 微码清理与 FIT 更新）按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI、开机 LOGO、SmartFan 温控、NVMe 协议栈、TPM 1.2/2.0 及原生 `PciBus` Resizable BAR。

> **刷写有风险，请务必在刷写前备份原片并确认主板型号为精粤 X99M-PLUS D4 V5.X（单路 LGA2011-3，16 MB SPI Flash）。推荐优先运行 `FLASH_WINDOWS_X99M_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**
>
> **状态说明**：本版本为基于精粤官网原厂镜像深度定制的初版魔改套件，**暂未实机测试**；已完整验证全部 FV/FFS 校验、HII/IFR 结构、0 缺字点阵字库及四路默认存储同步，请优先仅刷 8 MB BIOS 区并保留原片备份。

---

## 一、核心架构与魔改特性

1. **原厂基底 + 完整保留硬件配置与 DMI/IFD/ME**：
   - `X99MZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官网原版 `JGINYUE_X99M.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`）、`Logo.bmp`、NCT5532D SmartFan 温控、NVMe 配置栈、TPM 1.2/2.0 协议栈及全部原厂 UEFI 驱动，并随附精粤官网套件原版 `fparts.txt`（9,290 字节）。
2. **完整中英双语界面 + 同源 16px 点阵 0 缺字字库**：
   - 基于原厂英文 `AMITSE`（169 条，保留 `F3 / F4` 热键体系）、`Setup`（993 条）与 `Platform`（5,722 条）完整汉化，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，并在超频、调压、C-State、Above 4G、ReBAR、CSM 及 PCIe ASPM/L1 选项中补充 `[本固件]` 实际生效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入同源 `SimSun 16px` 1bpp 点阵字库（`103` 窄 + `811` 宽，共 `914` 字形），经校验覆盖全部 3 个模块全部 `908` 个去重字符，**全固件 0 缺字**。
3. **`A134C001` 全动态菜单联动鸡血与 IA/CLR 独立负压引擎（替换原厂固定 -30 mV 静态驱动）**：
   - 移除官方鸡血包中固定参数不可调的 `Ser8989_DXETurboHack`（`E7DF4CFA`），改用按 X99M-PLUS D4 `IntelSetup` 结构体（`DataSize = 0x17CB`、`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`）精准匹配的 `A134C001` 动态引擎（GUID `A134C001-0001-4C34-9A00-000000000001`）；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x161E`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR 独立负压**：动态读取核心与环形总线偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2（仅处理负偏移 `20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **全核与 Ring 倍频联动 + 智能功耗墙放宽 (`MSR 0x610`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动，未锁定时自动将默认 TDP 平滑放宽至 `PL1 = 220W / PL2 = 250W`（同时保留更高的手动设置或锁定限制）；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频设置`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制，确保至强处理器可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`）** 的隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 同步官方 `JX_BIOS.bin` 的微码与 FIT 表（`0xFFD90000`）清理方案：从 `FV_BB` 微码区（`17088572`）中**仅移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）与 **`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）**。
6. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 经反汇编核验，原厂 `PciBus`（`3C1DE39F`）原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0047] Above 4G Decoding` 与 `Setup[0x0048] Re-Size BAR Support`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
7. **四处开箱即用默认值全同步 + PCIe 稳定性优化**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0047 = 1`）、`Re-Size BAR Support = Enabled`（`0x0048 = 1`）、`CSM Support = Disabled`（`0x0074 = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）、`MemTest = Disabled`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）
8. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

---

## 二、目录结构与校验值

```text
Jingyue-X99M-PLUS-D4-V5.X/
├─ X99MZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99MZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_X99M_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_X99M_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99M.bat / X_X99M_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ JGINYUE_X99M.bin                 # 精粤官方原厂 X99M-PLUS D4 (2024-06-14 套件) 底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`X99MZH_8M.bin`** | 8,388,608 | `e6edeb06fb0d17ca5e49b33468c0e160` | `60f2d6caf9de2b5d9e960fb78d7ab373f94a4bd25477b7661683fffb6c5480c3` |
| **`X99MZH.ROM`** | 16,777,216 | `1febe0c2adab313cc671fde46a9d7c77` | `82bb30a5b674f599cf8f098e4d7fda586cae9231b8ca66f69592c6b60c2fddb2` |
| `bak/JGINYUE_X99M.bin` | 16,777,216 | `79916934981eef6597807529f1531c5b` | `300f320a0422da118a3a4b888b9a0166465c3feab700b9b8c16a02ad31ec3526` |

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Jingyue-X99M-PLUS-D4-V5.X` 目录置于纯英文短路径下（如 `C:\X99M\`），右键 **`FLASH_WINDOWS_X99M_BIOS_ONLY.bat`** → **以管理员身份运行**（自动备份 `BACKUP_BIOS_PRE_X99M.BIN`、刷入 `X99MZH_8M.bin` 并自动执行回读比对校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需完整写入 16 MB 镜像，可运行 **`FLASH_WINDOWS_X99M_FULL.bat`** 刷入 `X99MZH.ROM`。
- **DOS 方式**：复制到 FreeDOS U 盘根目录启动，运行 `X_X99M.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压/倍频
1. 刷完关机拔电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C2 限制 / C3 关闭 / C6 关闭`、`PCH DMI ASPM 关闭 / PCIe L1 关闭` 均已默认生效，默认负压 `0 mV` 零风险；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（**`偏移符号` 必须选 `[-]`，填 `[+]` 无效**）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步做烤机稳定性测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0`=自动上限） | 大内存高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 建议避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows，双击运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，重启系统后即可在 HWiNFO / CPU-Z / GPU-Z 确认全核鸡血、IA/CLR 独立负压与 Resizable BAR 全部生效。

---

## 四、版本回退说明

如需回退至官方原厂底包，将 `bak\JGINYUE_X99M.bin` 复制至目录并执行 `fptw64.exe -f JGINYUE_X99M.bin`（或使用刷写前自动生成的 `BACKUP_BIOS_PRE_X99M.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_X99M.BIN -bios`）；如需还原 Windows 原版 Intel 微码，运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可一键恢复。
