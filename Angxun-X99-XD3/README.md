# X99-XD3（`X9XD3003`）汉化全动态鸡血 + PowerCut 功耗墙欺骗 + IA/CLR 独立调压 + 原生 ReBAR 刷写套件

基于已汉化的 **X99-XD3** BIOS 底包 `X9XD3003_ZH_16M.bin`（`$FID = X9XD3003`，SMBIOS `INTEL / X99-XD3 / V2.11 / MB-202605072026`），按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留底包汉化界面、点阵字库、开机 LOGO、原厂 IFD/ME 及 SMBIOS/DMI 信息。

> **刷写有风险，请务必在刷写前备份原片并确认主板型号为 X99-XD3（16 MB SPI Flash）。推荐优先运行 `FLASH_WINDOWS_XD3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、核心架构与魔改特性

1. **原厂基底 + 完整保留汉化与 DMI/IFD/ME**：
   - `XD3ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与底包 `X9XD3003_ZH_16M.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留底包 `AMITSE`（内置 `103` 窄 + `814` 宽 16px 点阵字库）、`DAF4BF89` SMBIOS 静态数据（`INTEL / X99-XD3 / V2.11 / MB-202605072026`）、`Logo.bmp` 与全部原厂 UEFI 驱动；
   - 在 `Setup`（3 项）与 `Platform`（13 项）右栏帮助信息中补充 `[本固件]` 实际生效说明，经校验全部字符 100% 命中 `AMITSE` 内置字库（**全固件 0 缺字**）。
2. **`A134C001` 全动态菜单联动鸡血与 IA/CLR 独立负压引擎**：
   - 精准重定位适配 X99-XD3 专属 `IntelSetup` 结构体（`DataSize = 0x17EC`、`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`），注入至 `FV_MAIN`（GUID `A134C001-0001-4C34-9A00-000000000001`）；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x163F`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR 独立负压**：动态读取核心与环形总线偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2（仅处理负偏移 `20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **PowerCut 功耗墙欺骗（`MSR 0x150` 超频邮箱，`EDX = 0x80000013 / EAX = 0x8000073F`）**：在三重门控内（`IntelSetup[0x163F] OverClocking Feature == 1` 且 `CPUID(1).EAX == 0x000306F2` 且 `(MSR 0x8B >> 32) == 0`）先轮询 `MSR 0x150[63] RUN_BUSY` 归零，再写入 Haswell-EP PowerCut 解锁命令并回读校验 `DL == 0`；该写入严格位于 `MSR 0x194[20] OC_LOCK` 置位**之前**（`0x403180` 桩 → `0x403149` 锁定位），确保 18 核 FPU 满载不被机械功耗墙压制；`E5 v4` / 已加载微码 / 关闭超频总开关时整段自动跳过，绝不误伤；
   - **全核与 Ring 倍频联动 + 智能功耗墙放宽 (`MSR 0x610`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动；`MSR 0x610[63] Lock == 0` 时以 `Read-Modify-Write` 仅改写 `PL1[14:0]/EN1[15]` 与 `PL2[46:32]/EN2[47]`，未锁定时自动将默认 TDP 平滑放宽至 `PL1 = 220W / PL2 = 250W`（`1/8 W` 编码 `0x6E0 / 0x7D0`，`PL2 >= PL1`），保留更高的手动设置、`Tau/Clamp` 位与 `PROCHOT`，**绝不置位 `bit 63 Lock`**。
3. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码区（`17088572`）与 FIT 表（`0xFFD90000`）中**仅彻底移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）与 **`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）**。
4. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 经反汇编核验，底包 `PciBus`（`3C1DE39F`）原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0048] Above 4G Decoding` 与 `Setup[0x0049] Resizable BAR 支持`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
5. **四处开箱即用默认值全同步**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C0/C1 state`（`0x006C = 0`，已改回原厂默认，避免负压深度 C-State 掉压冻屏）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0048 = 1`）、`Re-Size BAR Support = Enabled`（`0x0049 = 1`）、`CSM Support = Disabled`（`0x0075 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）
6. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频功能总开关`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制（`OverclockingSupport == 0 → 0xFF`），确保至强处理器在 `Intel 平台设置` 下可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`，Form `0x007D`）** 与 **`XE 倍频限制`（`XE Ratio Limit`，Form `0x0381`）** 的隐藏限制。
7. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。
8. **本版二进制修订（Rev `2026-12-04`，仅改 5 个 FFS，其余 307 个 FFS 逐字节未变）**：
   - `A134C001` PE32 原位增量修补：`.text@0x403000` 尾空闲区（`0x403180`，`VirtualSize 0x177 → 0x1E0 ≤ SizeOfRawData 0x200`）新增 83 B `PowerCut` 门控桩，`0x403144` 处 5 B 改为 `jmp 0x403180`（原 `mov ecx, 0x194` 移入桩尾），并重算 PE CheckSum（`0x69A6 → 0xFA50`）；`MSR 0x610` 兜底阈值保持原版 `220W/250W`（`0x6E0/0x7D0`）未改；
   - `IntelSetup[0x006C] Package C State limit` 四重默认存储统一改回 `C0/C1 state (0)`：`FV_NVRAM StdDefaults` 尾节点（`0x800304`）、`9221315B` 模板、`FE612B72 ($SPF)` 默认记录（`+0x18/+0x19`）、`Platform (ABBCE13D)` IFR 的 `EFI_IFR_ONE_OF_OPTION`（`C0/C1` 选项 `flags 0x00 → 0x30`、`C2` 选项 `flags 0x30 → 0x00`，与原厂 `bak` 完全一致）；
   - 三个 LZMA 容器（`9221315B` / `$SPF` / `Platform IFR`）仅重压改动字节并保留原 13 B LZMA 头（`props`/`dict`/`usize` 全不变），FFS 尺寸与 `FV_MAIN` 布局零位移；`AMITSE`、点阵字库、全部汉化字符串与 `SMBIOS (DAF4BF89)` 逐字节未动（`missing_glyphs == 0`）。

---

## 二、目录结构与校验值

```text
Angxun-X99-XD3/
├─ XD3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ XD3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_XD3_BIOS_ONLY.bat   # Windows 首选：自动提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_XD3_FULL.bat        # Windows 备用：自动提权 + 备份 + 16MB 整片刷写
├─ X_XD3.bat / X_XD3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 本说明文档
└─ bak/
   └─ X9XD3003_ZH_16M.bin            # 原始已汉化底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD3ZH_8M.bin`** | 8,388,608 | `70c71c884c673d3c64477dd06b8270b4` | `28d191b52937a8503f62d94b8ac6018a5a1dd35b5726e193baa1413d5ea4a7a8` |
| **`XD3ZH.ROM`** | 16,777,216 | `2d7404f895af4d0bb535276cb225c48d` | `d63f331e71819dcd454ec3a8312a9a916e6a16369a987a02d81615858053e4d8` |
| `bak/X9XD3003_ZH_16M.bin` | 16,777,216 | `3eae0638019b24f40311fcc36a4629c3` | `db1ed70886abff3ef781e964ddb2d4af69406cedefc78393a744fccbfbf3a0d5` |

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Angxun-X99-XD3` 目录置于纯英文短路径下，右键 **`FLASH_WINDOWS_XD3_BIOS_ONLY.bat`** → **以管理员身份运行**（自动备份 `BACKUP_BIOS_PRE_XD3.BIN` 后刷入 `XD3ZH_8M.bin`，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需完整写入 16 MB 镜像，可运行 **`FLASH_WINDOWS_XD3_FULL.bat`** 刷入 `XD3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS U 盘根目录启动，运行 `X_XD3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压/倍频
1. 刷完关机拔电清 CMOS，或进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启；
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C0/C1 限制 / C3 关闭 / C6 关闭` 均已默认生效，默认负压 `0 mV` 零风险；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步做烤机稳定性测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0`=自动上限） | 大内存高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 配合大内存建议避免缓存降压过深报 WHEA |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 与原厂一致的低延迟封装 C-State；配合 C3/C6 关闭，防止大幅负压下轻重负载切换瞬间掉压冻屏 |

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows，双击运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，重启系统后即可在 HWiNFO / CPU-Z / GPU-Z 确认全核鸡血、IA/CLR 独立负压与 Resizable BAR 全部生效。

---

## 四、版本回退说明

如需回退至原汉化底包，将 `bak\X9XD3003_ZH_16M.bin` 复制至目录并执行 `fptw64.exe -f X9XD3003_ZH_16M.bin`（或使用刷写前自动生成的 `BACKUP_BIOS_PRE_XD3.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_XD3.BIN -bios`）；如需还原 Windows 原版 Intel 微码，运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可一键恢复。
