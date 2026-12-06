# 精粤 JGINYUE X99-TI D3 PLUS（`J99TI302`）双语全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步与原厂 IFD/ME 逐字节一致性校验，尚待实机上电反馈）

基于精粤官网 **2025-08-14 版 X99-TI D3 PLUS 原厂 BIOS 套件**（来源：<https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/184>，`增加安全启动功能（原BIOS版本）`，底包 `J99TI302.bin`，`$FID = J99TI302`，SMBIOS `JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`）按本仓库魔改体系深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` 全动态鸡血与 IA/CLR 独立负压 + 隐藏超频/内存时序菜单全解锁 + 原生 `PciBus` Resizable BAR 开箱启用 + 四重默认配置同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为精粤 X99-TI D3 PLUS（单路 LGA2011-3 DDR3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_TID3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

```text
Jingyue-X99-TI-D3-PLUS/
├─ TID3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ TID3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_TID3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_TID3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_TID3.bat / X_TID3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ J99TI302.bin                     # 精粤官方原厂 X99-TI D3 PLUS (2025-08-14 原BIOS版) 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TID3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `831f2a780cb99450dc546f1089b6405a` | `dcacd8aebb255107d601d72323c230f3169868cb42a2fe57dc6d9f8b3788c630` |
| **`TID3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `6e46d42649d6e13d85e4ada447333b56` | `b29946ce857e90baff47f6ee0b780343e8364e3bb7989f2c97483ad7446ac927` |
| `bak/J99TI302.bin` | `16,777,216` | 官方原厂 16MB 底包（`J99TI302`，2025-08-14） | `f6fe5d276a0d533bc4494b1c265683aa` | `ca3b97a78a903281a332311357864b1a2facd35bdb4649c156fcb9ea3e526a20` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `TID3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `J99TI302.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`）、开机 Logo、NCT5532D SmartFan 智能温控、NVMe 协议栈、Secure Boot 安全启动及原厂板载网卡 / Wi-Fi / 音频驱动，随附精粤官网套件原版 `fpt.exe` 与 `fparts.txt`。
2. **中英双语界面 + 同源 SimSun 16px 点阵字库（0 缺字）**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，160 条）、`Setup`（`899407D7`，761 条）与 `Platform`（`abbce13d`，5,714 条）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G、ReBAR 与 CSM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `807` 宽，共 `910` 字形，覆盖去重字符 `902` 个），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` 全动态菜单联动鸡血 + IA / CLR 独立负压引擎**
   - 针对本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CA`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`CLR Min Ratio = 0x17A6`）注入 `A134C001-0001-4C34-9A00-000000000001` 动态 DXE 驱动（替代官方套件中固定不可调的 `Ser8989_DXETurboHack`）；
   - **总开关与独立调压**：`超频功能总开关`（`0x161E`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 独立下发 IA 核心与 CLR 环形总线负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + 功耗墙放宽**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），未锁定时自动放宽默认功耗墙至 `PL1 = 220 W / PL2 = 250 W` 并最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，可直接调节命令率 (`1N/2N/3N`)、主时序 (`tCL/tRCD/tRP/tRAS`)、副时序与内存电压，并同步将 `$SPF` (`fe612b72`) 内全部 `2,111` 处后移的 `Platform` IFR 偏移精确平移 `+15` 字节。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**
   - 从 `FV[2]` 微码区 `17088572`（`0xEA1BA8`）与 `FIT[5]`（`0xD90050`）中仅移除 Haswell-EP **`0x000306F2 rev 0x43`** 微码，完整保留末尾 `MPDT` 结构、`0x000306F0`、`0x000306F1`、`0x000406F0` 与 **`0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4 正式版）**。
6. **官方原生 Resizable BAR 开箱即用（免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 经对比核验，本板原厂 `PciBus`（`3C1DE39F`）与原生 ReBAR 平台仅 `sizeof(Setup)` 一字节之差（`0x55` vs `0x56`），原生内置 PCIe Extended Cap `0x15` Resizable BAR 枚举，直接绑定 `Setup[0x001D]` (`Above 4G Decoding`) 与 `Setup[0x001E]` (`Re-Size BAR Support`)，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
7. **四重默认存储全同步（`FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled` (`0x001D = 1`)、`Re-Size BAR Support = Enabled` (`0x001E = 1`)、`CSM Support = Disabled` (`0x0048 = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`)、`Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`)、`Package C State limit = C2 state` (`0x006C = 1`)、`CPU C3 report = Disable` (`0x006D = 0`)、`CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`)、`PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`)、`ACPI Sleep State = Disabled` (`0x000A = 0`)、`MemTest = Disabled` (`0x11EF = 0`)、`Command Timing = Auto` (`0x1245 = 0`)

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Jingyue-X99-TI-D3-PLUS` 目录放到纯英文路径下（如 `D:\TID3\`），右键 **`FLASH_WINDOWS_TID3_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_TID3.BIN`、写入 `TID3ZH_8M.bin` 并执行回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_TID3_FULL.bat`** 刷入 `TID3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_TID3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压 / 倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时鸡血总开关、原生 Resizable BAR、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，默认负压 `0 mV` 零风险；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（**`偏移符号` 必须选 `[-]`，填 `[+]` 无效**）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**。

---

## 四、回退原厂说明
如需恢复精粤官方原版固件，可将 `bak\J99TI302.bin` 复制到目录并执行 `fptw64.exe -f J99TI302.bin`（或使用刷机时自动生成的 `BACKUP_BIOS_PRE_TID3.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_TID3.BIN -bios`）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。
