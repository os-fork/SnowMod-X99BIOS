# 华南金牌 HUANANZHI X99-AD3（10相供电版，V1/V2 通用 / `X9AD3008`）双语全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步、原生 `PciBus` 重定位及原厂 IFD/ME 逐字节一致性校验，尚待实机上电反馈）

> [!IMPORTANT]
> **必看：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `ReBAR / Re-Size BAR` 选项？**
> - **不是漏加了 ReBAR，而是与 `大于 4G 地址解码` 单开关绑定联动**：华南 X99-AD3 原厂底包（`AD3V44.bin`）的菜单与 `$SPF` 数据表中本身没有预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中，**`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`，这是正常现象**；
> - **开箱已自动开启，无需手动再找开关**：本固件已移植原生 ReBAR 版 `PciBus` 驱动，并将 `Re-Size BAR` 直接绑定到 **`大于 4G 地址解码`**（默认已设为 **`启用`**，同时 **`CSM 兼容支持`** 默认已设为 **`禁用`**，右侧帮助说明栏也有标注）；
> - **如何确认是否生效 / 如何关闭**：刷完清 CMOS 或按 `F3` 加载默认后直接进系统，用 **GPU-Z** 查看主界面 `Resizable BAR` 显示为 **`Enabled`**（或点击查看各项条件全为 `Yes`）即可，**无需运行 `ReBarState.exe`**；若个别老显卡/设备需要关闭 ReBAR，只需在 BIOS 中将 `大于 4G 地址解码` 改为 `禁用` 即可。

基于华南金牌官网 **X99-AD3 V4.4（2023-03-01）** 官方 BIOS 压缩包 [`X99-AD3V4.423-03-01.rar`](https://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99-AD3V4.423-03-01.rar) 内原厂镜像 **`AD3V44.bin`**（`$FID = X9AD3008`，SMBIOS `HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`，单路 LGA2011-3 DDR3，10 相供电版，V1/V2 通用）按本仓库魔改体系深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` 全动态鸡血与 IA/CLR 独立负压 + 隐藏超频/内存时序菜单全解锁 + 移植原生 `PciBus` Resizable BAR 开箱启用 + 四重默认配置同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板为华南金牌 X99-AD3（10 相供电版，V1/V2 通用，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_AD3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

> **`bak/` 文件夹说明**：本目录 `bak/` 内的 [`AD3V44.bin`](bak/AD3V44.bin) 即为对应 **华南金牌 X99-AD3（10相供电版 V1/V2 通用，V4.4 2023-03-01）** 用于本次魔改作为基底的官方原厂 16 MB 底包（同时用于前 8 MB 一致性对比与原厂回退）。

```text
Huananzhi-X99-AD3/
├─ AD3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ AD3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_AD3_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_AD3_FULL.bat        # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_AD3.bat / X_AD3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 本说明文档
└─ bak/
   └─ AD3V44.bin                     # 官方原厂 X99-AD3 V4.4 (2023-03-01, X9AD3008) 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `2f231bdd59ed4e3ddffc821b8e1ce07b` | `6844595e35a4d002ed8ee9f76b70c190dc62cf33ebd178c72912d0976cea22a8` |
| **`AD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `75afdbef67776d2cacb1fb1a44739559` | `ca5bb2982ea3acb6313afab3b36aefcb91a37394c30a7c179bf44b4a6a59023d` |
| `bak/AD3V44.bin` | `16,777,216` | 官方原厂 16MB 底包（`X9AD3008`，2023-03-01） | `be755fc9775ca79f8f4ce800417c08f2` | `7df684454181f8fa439e59be0a57c95dc10f0fa78922988997c772cbab395fe6` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `AD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `AD3V44.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`）、开机 Logo、`NCT5532D` SmartFan 智能温控、NVMe 协议栈、TPM 1.2/2.0、`RtkUndiDxe`（`32d4b2dd`）板载千兆网卡及原厂声卡/USB 驱动。
2. **中英双语界面 + 同源 SimSun 16px 点阵字库（0 缺字）**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，161 条）、`Setup`（`899407D7`，左栏 679 条 / 帮助 153 条）与 `Platform`（`ABBCE13D`，左栏 4,314 条 / 帮助 863 条）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G/ReBAR、CSM 与 ASPM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `814` 宽，共 `917` 字形），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` 全动态菜单联动鸡血与 IA / CLR 独立负压引擎**
   - 精准匹配本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`CLR Min Ratio = 0x17A7`），向 `FV[1]` 注入 `A134C001-0001-4C34-9A00-000000000001` 动态 DXE 驱动；
   - **总开关与独立调压**：`超频功能总开关`（`0x161E`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 独立下发 IA 核心与 CLR 环形总线负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + 功耗墙放宽**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），未锁定时自动放宽默认功耗墙至 `PL1 = 220 W / PL2 = 250 W` 并最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**（`OverclockingSupport == 0 → 0xFF`）、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，可直接调节命令率 (`1N/2N/3N`)、主时序 (`tCL/tRCD/tRP/tRAS`)、副时序与内存电压（进入该菜单后需先将 **`DIMM 配置文件`** 从 `禁用` 改为 `手动` 才会展开各项时序与电压选项），并同步将 `$SPF` (`fe612b72`) 内全部 `2,113` 处后移的 `Platform` IFR 偏移精确平移 `+15` 字节。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 从 `FV[2]` 微码区 `17088572`（`0xE91118`）中移除 Haswell-EP **`0x000306F2 rev 0x3D`**（`0x8400` B），将 `0x000406F0`（`0xE99930`）与 **`0x000406F1 rev 0x0B000038`（`0xEA1530`，Broadwell-EP E5 v4 正式版）** 前移对齐并同步更新 `FIT[1..3]`（`0xD90000`），**完整保留末尾 `MPDT` 结构（`0xEB1130`）** 与 `0x000306F1` 微码。
6. **移植原生 `PciBus` Resizable BAR 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarState.exe`）**
   - 移植同源原生 ReBAR `PciBus`（`3C1DE39F`）驱动并重定位至本板 `Setup` 结构体（`DataSize = 0x7D`、`Above 4G Decoding = Setup[0x48]`，`0x49..0x6A` 偏移逐项对齐）；
   - 由于原厂 `AD3V44.bin` 菜单结构中未预留独立 `Re-Size BAR Support` 选项位，本固件将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x48]`）**——**BIOS 菜单里“大于 4G 地址解码”下方不会出现单独的 ReBAR 选项（紧接着是 `SR-IOV 虚拟化支持`），请勿误以为未集成**；
   - 现已默认启用 `Above 4G Decoding` 并禁用 `CSM`，**清 CMOS 后开箱自动开启原生 Resizable BAR，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`，无需运行 `ReBarState.exe`**（若需关闭 ReBAR，将`大于 4G 地址解码`设为`禁用`即可）。
7. **四重默认存储全同步（`FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled`（`Setup[0x0048] = 1`，联动开启原生 ReBAR）、`CSM Support = Disabled`（`Setup[0x0074] = 0`）、`ACPI Sleep State = Suspend Disabled`（`Setup[0x002A] = 0`）
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Huananzhi-X99-AD3` 目录放到纯英文短路径下（如 `D:\X99AD3\`），右键 **`FLASH_WINDOWS_AD3_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_AD3.BIN`、写入 `AD3ZH_8M.bin` 并执行回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_AD3_FULL.bat`** 刷入 `AD3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_AD3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压 / 倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时鸡血总开关、原生 Resizable BAR（随 `Above 4G Decoding` 开启）、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，默认负压 `0 mV` 零风险；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（**`偏移符号` 必须选 `[-]`，填 `[+]` 无效**）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版已移植原生 `PciBus` Resizable BAR 并绑定至 **`大于 4G 地址解码`（默认启用）**：BIOS 菜单中“大于 4G 地址解码”下方没有单独的 ReBAR 选项属于正常设计，**无需运行 `ReBarState.exe`**，直接在 Windows 下打开 **GPU-Z** 检查 `Resizable BAR` 是否显示 `Enabled` 即可。

---

## 四、回退原厂说明
如需恢复华南金牌官方原版固件，可将 `bak\AD3V44.bin` 复制到目录并执行 `fptw64.exe -f AD3V44.bin`（或使用刷写前自动生成的 `BACKUP_BIOS_PRE_AD3.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_AD3.BIN -bios`）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。
