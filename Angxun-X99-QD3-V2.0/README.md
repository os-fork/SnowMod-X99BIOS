# 昂迅 ANGXUN X99-QD3 V2.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `QD3V20ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `QD3V20ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `QD3V20ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `QD3V20ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `QD3V20ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `QD3V20ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 ANGXUN X99-QD3 V2.0（单路 LGA2011-3 DDR3，正统 C612 / Intel SPS `3.1.3.72`，16MB SPI Flash，`$FID = X9QD3003`，`V2.0 / 2026-10-13`，`NCT5532D`，原厂原生 ReBAR）｜**验证状态**：✅ 社区已实测（[官网 Waline #63](https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin)：E5-2678 v3 / 64GB DDR3 / Radeon R5 430，_DEF 兼容默认版正常点亮；具体镜像哈希、刷写方式、ReBAR 和其他功能未验证。刷前请务必先备份原机 BIOS）
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-QD3-V2.0/Angxun-X99-QD3-V2.0-flash-kit.zip) ｜ [English Version](README_EN.md)

> [!WARNING]
> **✅ 社区已实测（仅 _DEF 点亮）**：本固件已通过 `x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs` 与 `UEFIExtract` 0 告警等全部静态校验；[Waline #63](https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin) 报告 _DEF 正常启动，未确认具体镜像哈希及其他功能。刷前请务必先备份原机 BIOS。
>
> **严禁混刷**：仅适用于昂迅 X99-QD3 V2.0（DDR3，正统 C612 / SPS `3.1.3.72`，`$FID = X9QD3003`，`2026-10-13`，`NCT5532D`，16MB SPI）；**严禁刷入 DDR4 版 X99-QD4 或其他任何型号/版本！**

基于昂迅官方 `X99-QD3 V2.0_003_2026-10-13` 底包（由 B 站网友 **AngelDiDi777** 提交/上传，归档为 [`X9QD3003.bin`](原厂底包/X9QD3003.bin)，`$FID = X9QD3003`，`V2.0`，`2026-10-13`）深度定制，完整保留原厂前 8MB IFD/ME（Intel SPS `3.1.3.72`）、硬件驱动与板卡型号，并采用 `FV[1]` (`FV_MAIN`) 零挪动原地 `PAD (0xF0)` 封装。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并原生支持 Resizable BAR 与 S3 休眠唤醒全状态恢复。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注（完整补齐 NCT5532D 智能风扇、串口重定向、TPM、硬盘安全与 AMITSE 快捷键说明）；内置 `SimSun 16px` 点阵字库（`924` 字形），全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 休眠恢复 (`SnowMod v5.6`)**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（搭配 `PpmInitialize` 3 点防覆写补丁确保功耗墙与频段不被覆写锁定）以及 32 位 XIP `A134S3Pei` v5.6 S3 唤醒恢复驱动，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1/PL2 Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Pkg C0/C1`（`_DEF` 保持原厂保守默认）；插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎（已核验读取 `Setup[0x48]` `Above 4G Decoding` 与 `Setup[0x49]` `Re-Size BAR Support`），甜点预设版默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 开箱稳定性优化**：解除 `超频设置`（`OverClocking Feature`）、`页面策略`（`Page Policy`）、`内存训练`（`Memory Training`）、`XE 倍频限制`（`XE Ratio Limit`）的 `SUPPRESS_IF` 隐藏限制；默认调优 C-State（封装 `C0/C1` 限制、关闭 C3/C6 报告）、关闭 PCH DMI ASPM / PCIe L1 Substates 与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与测试状态（严禁跨刷）**：本固件**仅限昂迅 ANGXUN X99-QD3 V2.0（DDR3，正统 C612 / SPS `3.1.3.72`，`$FID = X9QD3003`，`2026-10-13` 官方底包，16MB SPI Flash，`NCT5532D`）**；**严禁刷入 DDR4 版 `X99-QD4` 或其它任何版本/型号（包括 `X99-DD31`/`X99-DD41`、`X99-DS3`/`X99-DS4`、`X99-2D3`/`X99-XD3`/`X99-XD4` 等同品牌或同芯片组主板）！** 本版本已完成静态校验，社区仅反馈 _DEF 点亮，具体镜像哈希尚未核实；首次刷写务必保留原厂备份，如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `QD3V20ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\QD3V20\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\QD3V20\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1/PL2 Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Pkg C0/C1`、`Above 4G` + `ReBAR` 启用、`CSM` 禁用**（`_DEF` 保持原厂保守默认）。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.6 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `Pkg C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已内置原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`QD3V20ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`QD3V20ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`QD3V20ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`QD3V20ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f X9QD3003.bin`（或编程器整片写入）。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅官方 `X99-QD3 V2.0_003_2026-10-13` 底包（由 B 站网友 AngelDiDi777 提交/上传，归档 `X9QD3003.bin`，`$FID = X9QD3003`，`V2.0`，`2026-10-13`，正统 C612 / Intel SPS `3.1.3.72`，`NCT5532D`，16MB SPI）深度定制（已完成全部 FV/FFS 校验和、LZMA 头与内部 4B 节对齐、`UEFIExtract` 0 告警、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs`、`FV_MAIN` 零挪动封装与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS / 零挪动封装）**
   * `QD3V20ZH.ROM` 与 `QD3V20ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel SPS `3.1.3.72`）与 [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin) 逐字节一致；
   * `FV[1]` (`FV_MAIN`) 采用**零挪动原地 `PAD (0xF0)` 封装**（全部未改动原厂 FFS 0 字节位移），完整保留所有外层 `0x13 DXE_DEPEX` 与显示模式配置；
   * `AMITSE.efi` 硬编码顶/底栏更新为 `SnowMod-X99BIOS`（`SnowMod-QD3V20-v5.6`，保留 `%04x` / `%x.%02x.%04x` 格式符、同步 `DataDirectory[2].Size` 并重算 PE CheckSum）；
   * `SnowModBrandDxe` (`5A90D301`, v5.6) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-QD3V20-v5.6` / `01/01/2027`）、Type 1（`X99-QD3 V2.0 (SnowMod-X99BIOS)` / `SnowMod-QD3V20-v5.6`）、Type 2 Version（`V2.0 / SnowMod-v5.5`）与首条 Type 11 OEM 串（`SnowMod-X99BIOS | Build: SnowMod-QD3V20-v5.6 | https://github.com/snow930/SnowMod-X99BIOS`），**完整保留 Type 2 原厂主板厂商与型号**；
   * `SnowModGopLogoDxe` (`5A90D302`) 自适应 GOP 开机 Logo：原厂 `7BB28B99` Legacy Logo 原位替换为等长 `FFS_PAD (0xF0)`，新驱动追加至 `FV[1]` 尾部空闲区，零修改 `AMITSE` 即按物理 GOP 最高可用模式渲染 8-bit BMP。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 构建 **924 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 S3 唤醒恢复 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17EC`** 字节：`OverClocking Feature = 0x163F`、`PL1 Val/En/Tau = 0x13D6/0x13D8/0x13D9`、`PL2 Val/En = 0x13DD/0x13DC`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset/Prefix = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset/Prefix = 0x16A0/0x16A2`、`Uncore (SA) Voltage Offset/Prefix = 0x16A5/0x16A7`、`CLR Min Ratio = 0x17C8`、`SVID Support/Voltage = 0x16AE/0x16AF`）注入 `A134C001` v5.6 驱动（诊断变量 `Qd32A134Dig`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 在 `FV[2]` 空闲 `PAD` 注入 32 位 XIP PEI 驱动 `A134S3Pei` v5.6，实现 S3 休眠唤醒后全状态无感恢复；
   * 对 `PpmInitialize (3FFCAE95)` 应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`（完整保留外层 `DXE_DEPEX`）。
4. **隐藏超频菜单解锁**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；原厂 `Memory Timings & Voltage Override (0x0081)` 保持开放。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，严格锁定末尾 `MPDT`）**
   * 从微码区 `17088572` 中仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，将 `MPDT` 严格固定在原厂末尾 `ffs_end - 0x10`，同步更新 `FIT`（`@0xD90000`，空槽填 `0xFF` 并保留全部 `Type 0x02/0x07/0x08/0x0A` 非微码条目）。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 经核验，本板 `Setup` VarStore 长度 `0x7E`，原厂 `PciBus (3C1DE39F)` 已原生内置 PCIe ExtCap `0x15` Resizable BAR 引擎，分别读取 `Setup[0x48]`（`Above 4G Decoding`）与 `Setup[0x49]`（`Re-Size BAR Support`）；
   * 四重默认存储已同步将 `Above 4G Decoding`、`Re-Size BAR Support` 设为 `Enabled` 并禁用 `CSM`（含显式 `EFI_IFR_DEFAULT 0x5B` 与 `Storage/Video/Other PCI OpROM = UEFI`），清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 `FV[0] StdDefaults`（含活跃 NVRAM 尾节点对齐）、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `ReBAR/CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`ACPI Sleep State = S3 (Suspend to RAM)` (`0x002A=2`)、`Above 4G Decoding = Enabled` (`0x0048=1`)、`Re-Size BAR Support = Enabled` (`0x0049=1`)、`CSM Support = Disabled` (`0x0075=0`)、`Boot Option Filter = UEFI only` (`0x0079=2`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`)、`OverClocking Feature = Enabled` (`0x163F=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13FD=1`）、`CPU C State = Enable` (`0x0069=1`)、`Package C State limit = C0/C1` (`0x006C=0`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe L1 Substates = Disabled` (`0x0281=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`IA/CLR/SA Offset Prefix = [-]` (`0x1667/0x16A2/0x16A7=1`)；
   * v5.5 甜点字段：`PL1 Ovrd = Enabled` (`0x13D8=1`)、`PL1 Val = Auto (0)` (`0x13D6=0`)、`PL1 Tau = 56s` (`0x13D9=0x38`)、`Core Voltage Offset = 30 mV` (`0x1665=30`)、`CLR Voltage Offset = 20 mV` (`0x16A0=20`)、`SA Voltage Offset = 0 mV` (`0x16A5=0`)；
   * **`QD3V20ZH_DEF_8M.bin` / `QD3V20ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置（含 `0 mV`、`1.0x/1.2x TDP`、`Tau=1s`、CSM 开启、Above 4G/ReBAR 关闭等）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-QD3-V2.0/
├─ QD3V20ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ QD3V20ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ QD3V20ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ QD3V20ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat          # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md              # 中英文说明文档
└─ 原厂底包/
   └─ X9QD3003.bin                       # 原厂 16MB 底包（$FID = X9QD3003，V2.0 / 2026-10-13 官方版）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD3V20ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `fce598d8a53c73ebd7eb1d443b2291c1` | `067d38e282e043dd7c7f1abf5339d86803258e970fe26193e43ef67ae78ce0aa` |
| **`QD3V20ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `8df4397b0a9d2c3dbe0bc13d00159d88` | `e157b7d72067f8aae5b1b82cfb5ba612019b39eacb2f01e91426d085d20cfa62` |
| **`QD3V20ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `f5944c9c135730324b2bfb9ae9be9f36` | `5f53b869c3a80889fce32e2612ad347649804c8b2952863dfaf6c5bd66314a2b` |
| **`QD3V20ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `c4c586de31f5a8f28a1afcc2605f8962` | `339eceb9c3e4a1423f44371d393b18fc0ed1ab49ab9b5b773c6a997b1bcdc2d1` |
| [`原厂底包/X9QD3003.bin`](原厂底包/X9QD3003.bin) | `16,777,216` | 原厂 16MB 底包（`X9QD3003`，V2.0 / 2026-10-13 官方版） | `f23f48dfafa09da20e373264b37079f9` | `286a7b580b64c60cb785d77a7f9c0f922cdb2a59d41d27c0fe3ad867fb7a28f5` |

</details>
