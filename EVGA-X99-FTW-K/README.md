# EVGA X99 FTW K（151-BE-E097，SnowMod-X99BIOS v5.6 定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `E097ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `E097ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `E097ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `E097ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `E097ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `E097ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：EVGA X99 FTW K（`151-BE-E097`，单路 LGA2011-3 **DDR4**，Intel ME `9.1.35.1006`，16MB SPI Flash，`$FID = 1ASUX208`，官方 BIOS `2.08` / `2019-06-28`）｜ **验证状态**：⚠️ **未实机测试（Untested on real hardware）** —— 首次刷写前请务必做好整片 16MB SPI 备份，优先使用编程器备份原机固件
> **快速入口**：[📦 下载一键刷写套件（EVGA-X99-FTW-K-flash-kit.zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/EVGA-X99-FTW-K/EVGA-X99-FTW-K-flash-kit.zip) ｜ [English Version](README_EN.md)

基于官方 EVGA `E097_flashtool_208.zip`（B 站网友 **不要踩井盖儿** 提交，内含原厂 `1E097208.bin`，BIOS `2.08`，`2019-06-28`）深度定制，完整保留原厂前 8MB IFD/ME（Intel ME `9.1.35.1006`）与硬件驱动，采用 **`SnowMod-X99BIOS v5.5`**（品牌标识 **`SnowMod-E097-v5.5`**，Release Tag **`EVGA-X99-FTW-K`**，刷写脚本前缀 **`E097`**）。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并启用原厂 `PciBus` 自带的原生 Resizable BAR 与 S3 休眠恢复。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块（含 `63` 条 AMITSE 字符串、`745` 条左栏标签与 `333` 条帮助说明），右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注（含 `Above 4G Decoding` 防乱码警示、CSM/OpROM 说明、`A134C001` 调压与功耗墙说明、`[-]` 偏移符号提醒）；内置 `SimSun 16px` 点阵字库（**`935` 字形，全固件 0 缺字**）。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 休眠恢复（`SnowMod v5.6`）**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（诊断变量 `E097A134Dig`，按本板 `IntelSetup = 0x17CB` 适配）与 **EVGA 专属 3 点 `PpmInitialize` 防覆写补丁（`0x20DC` / `0x337F` / `0x364E`）**，并注入 32 位 XIP `A134S3Pei` v5.6 S3 唤醒恢复驱动；甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`**、偏移符号 `[-]`、**`PL1 = Auto`（`1.2x / 1.4x` 出厂熔丝 TDP）**、**`PL1 Tau = 56s`**、封装 C 状态上限 **`C0/C1`**（`_DEF` 保持原厂 `0 mV`、`1.0x / 1.2x`、`Tau = 1s`）；插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具、无需移植 `PciBus`）**：原厂 `PciBus`（`70,560 B`）**逐字节原样保留**，其原生 ReBAR 引擎通过 `disp32 [rsi+0x1E0]` 直接读取本板 `Setup[0x1E0]`（`Above 4G Decoding`），与 EVGA 的 Setup 布局完全吻合，故不做跨板移植；甜点预设版默认启用 `Above 4G Decoding`、禁用 `Launch CSM` 并将 OpROM 全部设为 `UEFI`，清 CMOS 后即可生效，**不需要运行 `ReBarState.exe`**。
* **品牌印记 + 自适应高分开机 Logo**：注入 `SnowModBrandDxe` v5.6（`5A90D301`，品牌标签 `SnowMod-E097-v5.6`，日期 `01/01/2027`）与 `SnowModGopLogoDxe`（`5A90D302`，自适应高分辨率 GOP 开机 Logo）；`AMITSE` 顶/底栏横幅位于 `.rsrc` 资源段内，**保持原样未硬改**，避免破坏 PE 资源目录与显示布局。
* **开箱稳定性优化 + 精准微码清理**：甜点预设版默认关闭 `CPU C3/C6` 报告、`PCH DMI ASPM` 与 PCIe L1 Substates、关闭 `MemTest` 快速开机、解除 `Overclocking Lock`，并保留原厂 S3 睡眠默认值（`ACPI Sleep State = S3`）；从 `FV[2]` 微码区移除 `0x000306F2`（Haswell-EP，rev `0x43`），保留 E5 v4 `0x0406F1`（rev `0x0B000036`）、`0x0406F0`、`0x0306F1` 与末尾 `MPDT`，并同步更新 `FIT`。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本 `微码开关工具.bat`，完美适配 Win10/11。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号（严禁跨刷）+ 谨慎对待未实机测试版本**：本固件**仅限 EVGA X99 FTW K（`151-BE-E097`，`$FID = 1ASUX208`，DDR4，Intel ME `9.1.35.1006`，16MB SPI，官方 BIOS `2.08` / `2019-06-28`）**；**严禁刷入 EVGA X99 FTW（`151-HE-E997`）、EVGA X99 Classified、EVGA X99 Micro（含 Micro2）以及任何其他 EVGA 主板或其他品牌 X99 主板！** 本版 ⚠️ **尚未实机测试**：首次刷写前务必使用 SPI 编程器或先由 FPT 完整备份原机 16MB 固件（并确认备份可读），优先只刷 8MB BIOS 区；如刷后黑屏/卡码/不启动，请直接用编程器整片写回 `原厂底包/1E097208.bin` 或写回完整 16MB `.ROM`（**严禁把 `_8M.bin` 直接夹写进 16MB 芯片**）。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `E097ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\E097\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验；刷完请保留脚本自动备份的原 BIOS 文件。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G Decoding`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\E097\`，镜像文件名不要使用反斜杠路径）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 = Auto`（`1.2x / 1.4x` TDP）、`PL1 Tau = 56s`、封装 C 状态上限 `C0/C1`、`C3/C6` 禁用**（`_DEF` 保持原厂 `0 mV`、`Tau = 1s`、`C6` 启用）。**本版已解锁全部三层超频入口**：
   - **`Intel 平台设置` → `超频设置`（`Form 0x03F0`）**：**`A134C001` 引擎真正读取的倍频与电压偏移入口**（操作 `IntelSetup` 变量，推荐在此处修改核心/环形总线/SA 负压；功耗墙与 C 状态位于同级的 `高级电源管理配置` 下）。
   - **`高级` → `性能调校`（`Form 0x2855`）**：EVGA 原厂性能调校菜单（主要修改原厂 `OcSetupData`/`Setup` 字段；除其中 `CPU 输入电压 (VCCIN)` 与 `VccIO 电压控制` 外，其余核心/环形总线/SA 负压项不被 `A134C001` 消费，请勿误把此页当成 `A134C001` 调压入口）。

| 菜单位置（`Intel 平台设置` 下对应子菜单） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关（`OverClocking Feature`） |
| `超频设置 → 处理器核心 (Core) → Core Max OC Ratio`（核心最大超频倍频） | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `超频设置 → 处理器核心 (Core) → Core Voltage Offset / Offset Prefix` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `超频设置 → 环形总线 (CLR/Ring) → CLR Voltage Offset / Offset Prefix` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `超频设置 → 环形总线 (CLR/Ring) → CLR Max OC Ratio` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `超频设置 → 非核心/系统代理 (Uncore) → Uncore Voltage Offset / Offset Prefix`（SA） | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗时间窗口`（`Form 0x03C0`，PL1 Tau） | 甜点预设版默认 `56` 秒；供电弱建议 `1` 秒 | 长期功耗时间窗口；`PL1/PL2` 填 `0` 表示自动按熔丝 TDP 的 `1.2x/1.4x` 下发 |
| `高级电源管理配置 → CPU C 状态控制 → Package C State limit / CPU C3 report / CPU C6 report`（`Form 0x0390`） | `C0/C1 state` / `Disable` / `Disable`（甜点预设版已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`Offset Prefix`（偏移符号）必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.6 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1/PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`PL1 Tau = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、封装 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`、`C6` 启用）。**若主板供电散热较弱、无风道直吹或 MOS 管已老化，建议将 `PL1 Tau` 调回 `1s` / 关闭功耗墙覆写（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！** 本固件 ⚠️ 尚未实机验证，建议首次上机保守测试。

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版使用原厂原生 `PciBus` ReBAR 引擎，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`E097ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`E097ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`E097ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏、无显示或卡自检码怎么办？**  
A：本版尚未实机测试，且甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`E097ZH_DEF_8M.bin`）**；如仍无法启动，请断电清 CMOS，并用 SPI 编程器整片写回原机备份 `原厂底包/1E097208.bin` 或整片写入 `E097ZH_DEF.ROM` / `E097ZH.ROM`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `4G 以上地址解码 (Above 4G Decoding)` 是否启用、`Launch CSM` 是否禁用、`Video OpROM Policy` 是否为 `UEFI`（本板无独立 `Re-Size BAR` 开关，由原厂 `PciBus` 依据 `Setup[0x1E0]` 生效，无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f 1E097208.bin`（或用 SPI 编程器整片写入）。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于官方 EVGA `E097_flashtool_208.zip`（B 站网友 **不要踩井盖儿** 提交）内的 `1E097208.bin`（16MB，BIOS `2.08` / `2019-06-28`，`$FID = 1ASUX208`，Intel ME `9.1.35.1006`）深度定制：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / FV / 零挪动）**
   * `E097ZH.ROM` 与 `E097ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + GbE + Intel ME `9.1.35.1006`）与 [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin) 逐字节一致；`E097ZH_8M.bin` / `E097ZH_DEF_8M.bin` 即对应 16MB `.ROM` 的后 8MB BIOS 区镜像。
   * 顶层共 `3` 个 FV：`FV[0] @ 0x800000`（`0x40000`，NVRAM/StdDefaults）、`FV[1] @ 0x890000`（`0x500000`，`389` 个文件，主固件区）、`FV[2] @ 0xDA0000`（`0x260000`，`61` 个文件，含启动/PAD/PEI 区）。
   * `AMITSE.efi` 顶/底栏横幅位于 `.rsrc` 资源段内，本版**保持原厂横幅原样未硬改**（规避 `.rsrc` 资源目录与显示布局风险）；菜单 UI 字符串已完成中英对照汉化。
   * `SnowModBrandDxe`（`5A90D301`，`4,696 B` FFS）在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-E097-v5.6` / `01/01/2027`）、Type 1（`EVGA X99 FTW K 151-BE-E097 (SnowMod-X99BIOS)`）、Type 2 Version（`2.08 / SnowMod-v5.5`）与首条 Type 11 OEM 串（`SnowMod-X99BIOS | Build: SnowMod-E097-v5.6 | https://github.com/snow930/SnowMod-X99BIOS`），**完整保留原厂 Type 2 主板厂商与型号**。
2. **中英对照与批注菜单 + `SimSun 16px` 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 构建 **`935` 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字**。
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 + EVGA 专属 3 点 `PpmInitialize` 补丁**
   * 本板 `Setup` 变量长度 **`0x27A`** 字节、`IntelSetup` 总长 **`0x17CB`** 字节；针对 `IntelSetup`（`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`PL1/PL2 Enable = 0x13B7/0x13BB`、`PL1 Tau = 0x13B8`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Min Ratio = 0x17A7`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`Uncore (SA) Offset/Prefix = 0x1684/0x1686`、`SVID = 0x168D/0x168E`）注入 `A134C001` v5.6 驱动（诊断变量 `E097A134Dig`，`FV[1]` 内新增 FFS 位于约 `0xC31E60`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 在 `FV[2]` 空闲 `PAD` 注入 32 位 XIP PEI 驱动 `A134S3Pei` v5.6（`0xE90` B，约 `0xEA8700`），实现 S3 休眠唤醒后全状态无感恢复；
   * 对 `PpmInitialize (3FFCAE95)`（`16,032 B`）应用 **EVGA 专属 3 点防覆写补丁**：`0x20DC`（`72` → `EB`）、`0x337F`（`0F 83` → `90 E9`）、`0x364E`（`0F 83` → `90 E9`），并重算 PE OptionalHeader `CheckSum`。
4. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，严格锁定末尾 `MPDT`）**
   * 从 `FV[2]` 微码区 `17088572` 中仅移除 Haswell-EP `0x000306F2`（原 rev `0x43`，`0x8800 B`），紧凑前移保留 E5 v4 `0x0406F1`（rev `0x0B000036`）、`0x0406F0`（rev `0x14` / `0x10`）与 `0x0306F1`（rev `0x80000013`），将 `MPDT` 严格固定在原厂末尾 `ffs_end - 0x10`，同步更新 `FIT`（原微码槽位清零为 `0xFF`，保留非微码 `Type 0x02/0x07/0x08/0x0A` 条目）。
5. **原厂 `PciBus` 保持不动 + 原生 ReBAR 路径（安全因板适配）**
   * 经 `capstone` 反汇编核验，本板原厂 `PciBus (3C1DE39F, 70,560 B)` 已原生内置 PCIe ExtCap `0x15` ReBAR 引擎，并在 `0xE458` 处通过 **`disp32 [rsi+0x1E0]`（`8A 86 E0 01 00 00`）直接读取 `Setup[0x1E0]`（`Above 4G Decoding`）**——与 EVGA X99 FTW K 的 `Setup` 布局完全匹配；`PciBus` 在甜点预设版与 `_DEF` 版中均**逐字节未改动、未做跨板移植**，避免偏移错位风险；
   * 本板固件**无 `$SPF` 变量存储**（NO `$SPF`）；甜点预设版默认存储通过 `FV[0] StdDefaults`、`9221315B`、`Setup/Platform IFR` 与活动 NVRAM 尾节点同步：`Above 4G Decoding = Enabled`（`0x01E0=1`）、`Launch CSM = Disabled`（`0x020A=0`）、`Boot option filter = UEFI only`（`0x020E=2`）、`Storage/Video/Other PCI OpROM = UEFI`（`0x0210/0x0211/0x0212=1`）、`ACPI Sleep State = S3`（`0x000A=2`，原厂即启用）。
6. **多重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 `Setup` 与 `Platform/IntelSetup` 默认：`OverClocking Feature = Enabled`（`0x161E=1`）、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13DC=1`）、`Package C State limit = C0/C1`（`0x006C=0`）、`CPU C3/C6 report = Disable`（`0x006D/0x006E=0`）、`PCH DMI ASPM = Disabled`（`0x01B5=0`）、`PCIe L1 Substates = Disabled`（`0x0281=0`）、`MemTest = Disable`（`0x11EF=0`）、`Command Timing = Auto`（`0x1245=0`）；
   * v5.5 甜点默认：`Core Voltage Offset = 30`（`-30 mV`）、`CLR Voltage Offset = 20`（`-20 mV`）、`SA Voltage Offset = 0`（`0 mV`），`IA/CLR/SA Offset Prefix = [-]`（`0x1646/0x1681/0x1686=1`）、`PL1/PL2 = Auto`（`0x13B5=0` / `0x13BC=0`，引擎按 `1.2x / 1.4x` 熔丝 TDP 下发）、`PL1 Tau = 56s`（`0x13B8=56`）；
   * **`E097ZH_DEF_8M.bin` / `E097ZH_DEF.ROM`**：完整保留全部魔改功能（`A134C001` v5.6、`PpmInitialize` 3 点补丁、`A134S3Pei`、字库汉化、`SnowModBrandDxe`、`SnowModGopLogoDxe`），仅将上述默认存储全量恢复为原厂默认设置（`0 mV`、`Tau = 1s`、CSM 开启、`Above 4G` 关闭、`C6` 启用）。
7. **品牌与开机画面三层呈现**
   * 原厂 `AMITSE` `.rsrc` 横幅保持原样；`SnowModBrandDxe` v5.5 负责 SMBIOS 品牌印记；`SnowModGopLogoDxe (5A90D302)` 注入 `FV[1]`（约 `0xC53120`）替换原厂 `7BB28B99` 静态 Logo（原位 `PAD` 占位）并自适应高分显示。
8. **超频菜单三层解锁（2026-12-31 修复）**
   * `Platform (ABBCE13D)` `Form 0x0001` 下 `Ref(0x03F0)` 原先被 `SuppressIf UINT64(1)` 无条件隐藏，已原位改为 `UINT64(0)`；
   * `AMITSE (B1DA0ADF)` `gPagesToRemove`（`0x2150..0x216F`）原先移除了 `Platform Form 0x0001` 导致顶栏不显示 `Intel 平台设置`（`IntelRCSetup`），已将该 32B 条目清零；
   * `Setup (899407D7)` `Form 0x2712`（`高级`）下 `Ref(0x2855)`（`性能调校`）原先受 `Setup[0x1DF]==1` 隐藏，已仅将该条 `SuppressIf` 改为 `== 0x00FF`（未改动 `Setup[0x1DF]` 默认值，避免误放行其他 7 个共用 `QID=0x0010` 的隐藏菜单）；
   * 全部改动采用零挪动 FV 更新（原地等长 `PAD (0xF0)` + 末尾 `0xFF` 空闲区追加），完整保留外层 `0x13 DXE_DEPEX`、内层 `0x18` 节与 PE `CheckSum`。
9. **当前验证状态**
   * 已通过构建与回读校验（`935` 字形 0 缺字、v5.5 甜点默认存储回读 `0` 错误、前 8MB 原厂 IFD/ME 逐字节一致、`E097ZH_8M.bin` 与 `.ROM` 后 8MB 逐字节一致）；**⚠️ 尚未进行实机点亮、烤机与 S3 唤醒验证**，欢迎实机测试后反馈。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
EVGA-X99-FTW-K/
├─ E097ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ E097ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ E097ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ E097ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat        # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md            # 中英文说明文档
└─ 原厂底包/
   └─ 1E097208.bin                     # 原厂 16MB 底包（官方 E097_flashtool_208.zip，BIOS 2.08 2019-06-28）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`E097ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `2046f426ccfa8cf68c9dea5bc45c818c` | `ab3d62029d229d89c016e4daeae95b9a3e1690bbf7937640b1856aa43a13d684` |
| **`E097ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `ab02658eef15e59f24cf109880ed7c62` | `cbe4606b52ff3e93ac41bf01a76fdc319858b77fcc78d165ee23dc1256b99b7d` |
| **`E097ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `01becd5c6afd4140ef3601c8a0b32ae6` | `3c76970b70d27a5df1d1308042235352b7d93d7ca32d73fe06d42b7426847200` |
| **`E097ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `d0db2252d5a41f762ba133b7b4858dd3` | `f07ec5ef5fe6166fb64f7ca7a1d53f2fc87fee836bb0800a098180870b02e77c` |
| [`原厂底包/1E097208.bin`](原厂底包/1E097208.bin) | `16,777,216` | 原厂 16MB 底包（`1ASUX208`，BIOS 2.08，`2019-06-28`，官方 `E097_flashtool_208.zip`） | `b22f05a632c9f37ccfb908cd83f44269` | `2a30c17b73b6b28b453a70e44d20a80503ef2f6064822028dc69796fe03ef52f` |

</details>
