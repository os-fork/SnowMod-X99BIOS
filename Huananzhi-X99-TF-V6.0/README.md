# 华南金牌 X99-TF V6.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `TFZH_V60_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `TFZH_V60_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `TFZH_V60_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `TFZH_V60.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `TFZH_V60_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `TFZH_V60_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：HUANANZHI X99-TF V6.0（Intel C612，16 MB SPI Flash，`$FID = HN368001`）  
> **验证状态**：✅ 社区已实测（B 站玩家 [義束红杏涩过墙](https://www.bilibili.com/video/BV1hhyUzHERz#reply321733918721) 反馈 v6 板子刷后使用没毛病）  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-TF-V60-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip) ｜ [固件库主板页](https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/)

基于华南金牌 **X99-TF V6.0** 官方 BIOS `TFV60.bin`（2026-04-17，`$FID = HN368001`）深度定制。保留 V6.0 原厂全部硬件特性与原生 ReBAR，加入中英对照与批注菜单、动态 E5 v3 全核鸡血、IA/CLR/SA 三路负压（`A134C001` v5.5）以及隐藏超频与内存菜单解锁。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血 + E5 v4 直插兼容**：精准清理 `0x306F2` 微码并保留 `0x406F1`（rev `0x0B00002E`，Broadwell-EP E5 v4 正式版），开机自动解锁全核睿频（默认 `0` 自动满血，也可在菜单手动限频）并放宽功耗墙，插 E5 v4 自动跳过倍频解锁。
- **三路独立负压调节 + 隐藏菜单解锁**：内置 `A134C001` v5.6 引擎（配合 `PpmInitialize` 3 点补丁解除功耗墙锁定，与 `X99-T8 V6.0` 一致），支持核心（IA）、环形总线（CLR）与非核心/系统代理（SA）独立负压调节（`-5 ~ -110 mV`，`5 mV` 步进，默认 `0 mV` 起步），并解锁 Xeon E5 被隐藏的 `超频功能总开关`、`页面策略 / 内存训练` 与 `XE 倍频限制` 菜单。
- **V6.0 官方原生 Resizable BAR（免工具）**：启用 V6.0 `PciBus` 原生 ReBAR 引擎（`Setup[0x42] Above 4G` / `Setup[0x43] Re-Size BAR`），甜点预设版（`TFZH_V60`）默认开启 `Above 4G` 与 `Re-Size BAR 显存智取`、关闭 CSM，并把 **`Storage / Video / Other PCI OpROM` 全部设为 `UEFI`**，清 CMOS 后开箱生效，**无需运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置同源 `SimSun 16px` 点阵字库，全固件 **0 缺字**。
- **完整保留 V6.0 原厂特性 + Win10/11 旁路脚本**：原厂 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`）与主板 DMI 标识保持不变，TPM / SmartFan / RTC 定时开机 / NVMe 信息页等 V6.0 原厂功能模块全部保留，并附带微软签名级 Win10/11 微码安全旁路脚本 `微码开关工具.bat`。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **⚠️ 严禁与 X99-TF V1/V2/V3 互刷！** 本固件仅限 **HUANANZHI X99-TF V6.0**（`$FID = HN368001`，Intel C612，16 MB SPI Flash）使用。**X99-TF V6.0 与 X99-TF V1.0 / V2.0 / V3.0 硬件设计不同，严禁互刷**（V6.0 不可刷 V1/V2/V3 固件，V1/V2/V3 亦不可刷本 V6.0 固件，含本目录的 `_DEF` 版），刷错会导致无法点亮或部分设备失灵。
> 2. **核对主板型号与未实机提醒**：当前处于 **⚠️ 暂未实机测试** 状态，虽已通过全部底层校验（前 8MB 与原厂逐字节一致、FV/FFS 校验和全 `PASS`、`0x306F2` 已清除且 `FIT` / `MPDT` 完好），仍请务必确认主板丝印为 `X99-TF V6.0`、SPI Flash 为 16 MB，并做好备份后再动手。
> 3. **刷写时请在 `[1]` 甜点预设版 与 `[2]` 兼容默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点预设版**（`TFZH_V60_8M.bin` / `TFZH_V60.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C0/C1 封装限制（关 C3/C6）、纯 UEFI（关 CSM、`Storage / Video / Other PCI OpROM = UEFI`）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 兼容默认版**（`TFZH_V60_DEF_8M.bin` / `TFZH_V60_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、`Legacy` OpROM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
> 5. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐仅刷 8MB）**：将 `Huananzhi-X99-TF-V6.0` 放到**纯英文短路径**（例如 `D:\TF_V60\`），右键 [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点预设版）或 `[2]`（兼容默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 为 `本机本机备份/<run>-BIOS备份.bin` 后刷入 `TFZH_V60_8M.bin`（或 `_DEF_8M.bin`）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。

### 第二步：清 CMOS 并按需调节参数

1. 刷完关机拔电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频开关、`Above 4G`、`Re-Size BAR`、`CSM Off`、`OpROM = UEFI` 与 `C2` 封装限制均已默认生效（默认负压 `0 mV` 零风险）。如需进一步降压降温，请进入 **`Intel 平台设置 → 超频设置`** 参考下表调节（大容量 / 多通道内存尤其建议稳妥起步）：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；关闭即一键恢复原厂调度 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载若想降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试，逐步探底 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0`=30） | 大内存高负载下退 1~2 档可提升缓存与内存控制器稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 建议适度留余量，避免降压过深报 WHEA |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`-5 ~ -110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` | `C2 状态` / `禁用`（已默认） | 防止大幅负压下在轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必注意符号：`偏移符号` 必须选 `[-]`（负压降压）！**  
> 本版 `A134C001` v5.6 引擎支持 `-5 ~ -110 mV`（`5 mV` 步进），若 `偏移符号` 留在 `[+]`，对应的电压偏移将无效。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版采用 V6.0 原生 ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，用 HWiNFO / CPU-Z / GPU-Z 确认全核睿频、独立负压与 Resizable BAR 均已生效即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`TFZH_V60_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`TFZH_V60_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`TFZH_V60_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧亮机卡，请在刷写脚本中选择 `[2]` 兼容默认版（`TFZH_V60_DEF_8M.bin`），或更换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或进 BIOS 按 `F3` 加载优化默认并按 `F4` 保存；
2. BIOS 中 `Above 4G Decoding`（`大于 4G 地址解码`）和 `Re-Size BAR Support`（`Re-Size BAR 显存智取`）是否均处于启用状态，`CSM` 是否关闭，`Storage / Video / Other PCI OpROM` 是否为 `UEFI`；
3. 系统是否为 GPT 分区 + UEFI 模式启动，以及显卡硬件和驱动是否支持 ReBAR。本版无需运行 `ReBarState.exe`。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动生成的 8MB 备份：
  ```bat
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  ```
- **回退到官方原厂底包**：将本目录下的官方原厂 16MB 镜像 [`原厂底包/TFV60.bin`](原厂底包/TFV60.bin) 复制到当前目录并执行：
  ```bat
  fptw64.exe -f TFV60.bin
  ```
- **还原 Windows 原版微码**：运行 [`微码开关工具.bat`](微码开关工具.bat) 并按 `R` 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系，基于华南金牌 **X99-TF V6.0** 官方 BIOS `TFV60.bin`（2026-04-17，`$FID = HN368001`）深度定制：

1. **原厂基底 + 完整保留 `X99-TF V6.0` 硬件与 DMI 标识**：
   - `TFZH_V60.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与官网原版 `TFV60.bin` **逐字节一致**（已校验），`TFZH_V60_8M.bin` 严格等于 `TFZH_V60.ROM[0x800000:]`；
   - 后 8 MB BIOS 区完整保留官方 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`，实测模块内容与原厂逐字节一致），底层硬件描述严格以固件实测为准：**HUANANZHI / X99-TF / V6.0 / HN368001**，Intel **C612** 芯片组，**16 MB SPI Flash**；
   - 随附官网 X99-TF V6.0 版 `fparts.txt`（覆盖 `W25Q128`、`EN25QX128A`、`FM25W128`、`XM25QH128D`、`GD25Q128E` 等 16 MB SPI 芯片）。
2. **`A134C001` v5.6 全动态菜单联动鸡血与 IA/CLR/SA 三路独立负压引擎**：
   - 完整重定位适配 V6.0 `IntelSetup` 结构体（`DataSize = 0x17A4`、`OverClocking Feature = 0x15F8`、`Core Max OC Ratio = 0x161A`、`Core Voltage Offset = 0x161E/0x1620`、`CLR Max OC Ratio = 0x1655`、`CLR Voltage Offset = 0x1659/0x165B`、`CLR Min Ratio = 0x1780`、`Overclocking Lock = 0x13B6`）；
   - 已对 `PpmInitialize`（`sigB`）应用 3 点安全补丁并重算 PE `CheckSum`，解除 `ExitPmAuth` 功耗墙锁定与 CSR 覆写，使 `A134C001` v5.6 的 `MSR 0x610` RMW + PCU CSR `0x0A0040E8/EC` 设置稳定生效（⚠️ 暂未实机测试）；
   - **总闸门**：绑定 `超频功能总开关`（默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR / SA 三路独立负压**：动态读取核心/环形总线/SA 偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2 / Plane 3（Domain 3 先以 `0x80000310` 探测再写 `0x80000311`，支持 `-5 ~ -110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁；
   - **IFR PL1/PL2 功耗墙同步**：读取 IFR 中设定的 PL1/PL2（未启用回退 `205W / 230W`，上限钳位并保证 `PL2 >= PL1`）写入 `MSR 0x610` 与 PCU CSR。
3. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从微码 FFS 与 FIT 表中彻底移除 `0x306F2`（Haswell-EP 正式版微码），完整保留 `0x306F1`、`0x406F0` 与 **`0x406F1` rev `0x0B00002E`（Broadwell-EP E5 v4 正式版）**，剩余条目前移对齐并同步更新 `FIT` Type `0x01` 指针，**`MPDT` 结构完整保留**；
   - `x99_rom_inspect.py verify` 全项 `PASS`：前 8 MB 逐字节一致、8M 切片一致、3 个顶级 FV 与全部 FFS 校验和合法、`FIT` 指针有效且 `0x306F2` 已清除。
4. **官方原生 Resizable BAR（免 `ReBarState.exe`）**：
   - 启用 V6.0 `PciBus` 内置 PCIe Extended Capability `0x15` 原生 ReBAR 引擎，`Setup` 变量 `Above 4G Decoding = 0x42`、`Re-Size BAR Support = 0x43`（均无 `SUPPRESS_IF` 门控）；
   - **甜点预设版 `TFZH_V60`**：默认开启 `Above 4G` 与 `Re-Size BAR`、关闭 `CSM Support`，并将 **`Storage / Video / Other PCI OpROM` 全部设为 `UEFI`**（纯 UEFI 引导链，避免 Legacy OpROM 抢占 ReBAR 资源）；
   - **兼容默认版 `TFZH_V60_DEF`**：以上默认值全量回退为原厂设置（`CSM Enabled`、`Legacy OpROM`、`Above 4G / ReBAR Disabled`），便于无 GOP 老显卡点亮。
5. **`SnowMod-X99BIOS` 三层品牌印记（保留原厂 DMI 主体）**：
   - 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`，`ReadyToBoot` 期更新 Type 0 / 1 / 2 / 11）：实测固件字符串为 `SnowMod-X99BIOS (AMI)`、`SnowMod-TF-V60`、`X99-TF (SnowMod-X99BIOS)`、`V6.0 / SnowMod-TF` 与首条 OEM 串 `SnowMod-X99BIOS | Build: SnowMod-TF-V60 | https://github.com/snow930/SnowMod-X99BIOS`；
   - `AMITSE` 顶/底栏品牌串实测已替换为 `SnowMod-X99BIOS | Aptio V %x.%02x.%04x (C) %04x AMI` 与 `SnowMod-X99BIOS | Aptio Setup Utility (C) %04x AMI`（格式占位符完好）；
   - 原厂 `DAF4BF89` SMBIOS 静态数据模块（`size = 0x3F1`）**逐字节保留**，主板厂商 / 型号 DMI 主体不被覆盖。
6. **中英对照与批注菜单 + 同源 16px 点阵字库**：
   - 完整汉化 `Setup`、`PlatformSetup`（`IntelRCSetup`）与 `AMITSE`，右栏 Help 首行置顶 `[Original English Name]` 并附 `[本固件]` 生效说明；
   - 嵌入同源 `SimSun 16px` 1bpp 点阵字库，全固件 **0 缺字**（构建校验 `missing_glyphs == 0`）。
7. **四处开箱即用默认值全同步**（`FV_NVRAM`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`、`Overclocking Lock = Disable`
   - `CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3/C6 report = Disable`
   - `Above 4G Decoding = Enabled`、`Re-Size BAR Support = Enabled`、`CSM Support = Disabled`、`Storage / Video / Other PCI OpROM = UEFI`（仅甜点预设版）
   - `ACPI Sleep State (S3) = Disabled`
   - 保留并默认关闭 `PCH DMI ASPM` 与 `PCIe Root Port 1~8 L1 Substates`，`MemTest = Disabled`。
8. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频功能总开关`（`OverClocking Feature`）** 的 `SUPPRESS_IF` 隐藏限制（`OverclockingSupport == 0 → 0xFF`），确保至强处理器在 `Intel 平台设置` 下可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`，Form `0x0381`）** 的隐藏限制，并开放 `内存时序与电压手动调节`（Form `0x0081`）。
9. **Windows 10/11 微软签名级微码安全旁路 (`微码开关工具.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V6.0/
├─ TFZH_V60_8M.bin                    # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ TFZH_V60_DEF_8M.bin                # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ TFZH_V60.ROM                       # 16MB 完整镜像（官方 TFV60 IFD/ME + 魔改 BIOS 区）
├─ TFZH_V60_DEF.ROM                   # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS：16MB 整片刷写脚本（可选备份）
├─ 微码开关工具.bat          # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # 本说明文档
└─ 原厂底包/
   └─ TFV60.bin                       # 官方原厂 X99-TF V6.0 (2026-04-17) 默认 BIOS 备份
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TFZH_V60.ROM`** | 16,777,216 | `dc50fe7d4ef9d623542ac1ae41655894` | `3f621a7a118095b37f47e5d4584d34333d8195e82a0f5613716dd43e4fa4666b` |
| **`TFZH_V60_8M.bin`** | 8,388,608 | `1af2a05f01ed826cbab7c317c0605c76` | `1a0eca23872ea2c92371ea2def8b13f9aa1247f94ca1e57ad1ed42a229429378` |
| **`TFZH_V60_DEF.ROM`** | 16,777,216 | `894c7121edce0108e66f4975f3e526bf` | `0fda9648a1dbb14d2b38f9371d55fa25c050da0de0ede71c8fd69de887a9d429` |
| **`TFZH_V60_DEF_8M.bin`** | 8,388,608 | `eb0a7434b76bf57f86f576fc11d2a92e` | `c40b74f3c2462a33ac772461040365d49b0db0e27a0e6d8c71d42e660fd17f3e` |
| `原厂底包/TFV60.bin` | 16,777,216 | `e2548f8e26887df3bce619cd26a44cf2` | `ed70ab6b5318c7c030ef6600974a3f5768cff0d344ee4f3b102f14126d36a6c2` |

> 校验方式（Windows PowerShell）：`Get-FileHash .\TFZH_V60_8M.bin -Algorithm SHA256`。刷写前建议先核对 `*_8M.bin` 的 MD5 / SHA-256 是否与上表一致。

</details>
