# TG-X99G581（SnowMod-X99BIOS v5.6 定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `G581ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `G581ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `G581ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `G581ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `G581ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `G581ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：TG-X99G581（单路 LGA2011-3，16MB SPI 芯片，Intel ME `9.1.30.1008`，`$FID = X99H8816`，`H6.1`，`2022-11-02`，Super-I/O `NCT5567D`）｜**验证状态**：⚠️ 未实机测试（已完成静态结构与校验检查，尚待实机反馈）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TG-X99G581/TG-X99G581-flash-kit.zip) ｜ [English Version](README_EN.md)
>
> **同源去重兼容（2026-12-30 核验）**：经逐字节比对，玩家提交的 **`X99H671 DDR3 h81芯片组双通道4插槽原bios.rom`**（`16,777,216 B`，`MD5=7dc8ae36b8d6f56185307cc2f7d01fcd`，`SHA-256=71fdda0887369c9010618e56cffb39397c03fec62d50539d7b57a1802dec65ff`，`$FID = X99H8816`，`11/02/2022`，`ME 9.1.30.1008`）与本板原厂底包在 `IFD+ME`、`FV_MAIN`、`FIT`、`FV_BB` 及 `StdDefaults`（`6,400 B`）**全部 0 字节差异**（仅运行态 NVRAM 不同），**X99H671 DDR3（H81 芯片组双通道 4 插槽）可直接使用本目录固件，无需重复建板**。

基于 GitHub Discussion #71（[@cqwoo](https://github.com/snow930/SnowMod-X99BIOS/discussions/71) 上传的实机备份包 `G581H6.1.zip`）内原厂底包 [`G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin)（`$FID = X99H8816`，版本 `H6.1`，`2022-11-02`，BIOS 版本串 `X99KR002`，Intel ME `9.1.30.1008`，16MB SPI）深度定制，完整保留原厂前 8MB IFD/ME（Intel ME `9.1.30.1008`）、原厂板卡型号与主要硬件驱动。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并通过从精粤 X99M-H D3 移植的原生 `PciBus` ReBAR 引擎复用 `大于 4G 地址解码` 开箱启用 Resizable BAR。

**版本标识**：`SnowMod-X99BIOS v5.6` / 品牌标记 `SnowMod-G581-v5.6` / Release Tag `TG-X99G581` / 刷写脚本前缀 `G581` / 诊断变量 `G581A134Dig` / `IntelSetup = 0x17A4` / `Setup = 0x6C`。

> [!CAUTION]
> **⚠️ 共享 `$FID = X99H8816`，严禁跨刷！** 本固件仅适用于 **TG-X99G581**（`H6.1` / `2022-11-02`，16MB SPI，ME `9.1.30.1008`）。`$FID = X99H8816` 同时被 **精粤 JGINYUE X99M-H D3**、**X99 TITANIUM D3 V1.21**、**X99 TITANIUM D4 V1.21** 使用，它们的主板布局、内存/供电与 BIOS 配置均不同；**严禁把本固件刷入上述精粤主板，也严禁把精粤同 FID 固件刷入 TG-X99G581！** 刷前请核对 PCB 丝印与 `G581H6.1_full.bin` 原厂备份，切勿仅凭 `$FID` 相同就跨刷。

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态结构与校验检查（全部 `FV/FFS` 校验和、`LZMA` 回环、`SimSun 16px` 点阵字库、v5.5 四重默认存储同步、原厂 IFD/ME 逐字节一致性与 `audit-ffs` DXE 审计），但**尚未在 TG-X99G581 实机上点亮验证**。首次刷写请务必保留原机完整备份，并建议备好 SPI 编程器；如刷后卡码/黑屏，请用编程器整片写回 16MB 完整 `.ROM` 或原机备份。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库（`905` 字形），全固件 `0` 缺字；默认开启 `静默启动 (Quiet Boot)`，开机直接显示 SnowMod 自适应 Logo。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 (`SnowMod v5.6`)**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（搭配 `PpmInitialize` 3 点防覆写补丁确保功耗墙与频段不被覆写锁定）以及 32 位 XIP `A134S3Pei` v5.6 驱动（S3 唤醒恢复；本板原厂 `ACPI Sleep State` 锁定为 `Suspend Disabled`，实际 S3 不可选，驱动作兼容保留）；甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`PL1/PL2 Auto = 1.2x/1.4x TDP`、`Package C State = C0/C1`；`_DEF` 保持原厂 `0 mV` / `[+]` / `Tau = 1s` 起步；插 E5 v4 也可直插使用。
* **原生 ReBAR 移植（复用 `大于 4G 地址解码`，免工具）**：从精粤 X99M-H D3 移植经 `capstone` 反汇编重定位的原生 ReBAR `PciBus`（`+0x16` 精确平移全部 33 处 `Setup[0x6C]` 策略读取，绑定 `Above 4G = Setup[0x34]`）；本板菜单没有独立 ReBAR 选项，甜点预设版默认开启 `大于 4G 地址解码` 并禁用 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **`SnowMod-X99BIOS` 品牌与自适应 Logo**：`SnowModBrandDxe` v5.5（`5A90D301`）在 `ReadyToBoot` 更新 SMBIOS Type 0/1/2 Version 与首条 Type 11 OEM 串（完整保留原厂 Type 2 主板厂商/型号）；`SnowModGopLogoDxe`（`5A90D302`）提供 4K/1080p 自适应 SnowMod 开机 Logo 并替换原厂 `7BB28B99` 静态 Logo；`AMITSE` 顶底栏同步更新为 `SnowMod-G581-v5.5`。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`，默认调优 C-State（封装 `C0/C1`、关闭 C3/C6 报告）、关闭 PCH DMI ASPM / PCIe L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险；本板原厂已开放 `内存时序与电压手动调节 (Form 0x0081)`。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示（严禁跨刷）**：本固件**仅限 TG-X99G581（`H6.1` / `2022-11-02`，16MB SPI，ME `9.1.30.1008`，`$FID = X99H8816`）**；**严禁刷入共享 `$FID = X99H8816` 的精粤 JGINYUE X99M-H D3、X99 TITANIUM D3 V1.21、X99 TITANIUM D4 V1.21，或任何其他 X99 型号！** 本固件**⚠️ 未实机测试**，首次刷写请务必保留原机完整备份，并建议备好 SPI 编程器；如刷后卡码/黑屏，请使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `G581ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\G581\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\G581\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
   * **注意**：甜点预设版的 `CSM 兼容支持 = 禁用` 已写入 NVRAM `FV[0] StdDefaults`（`Setup[0x5F]=0`）；`9221315B`/`$SPF` 的 `Setup` 基础默认值仍为原厂。若手动按 `F3` 加载优化默认值后进入 `CSM 兼容性配置`，请确认 `CSM 兼容支持 = 禁用`、`大于 4G 地址解码 = 启用` 且 `Video = UEFI`，再按 `F4` 保存；若不确定，直接断电清 CMOS 更稳妥。
2. 甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`PL1/PL2 Auto = 1.2x/1.4x TDP`、`C0/C1`**（`_DEF` 保持原厂 `0 mV` / `[+]` / `Tau = 1s` 起步）。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `30` / **`[-]`**（甜点默认）；可试 `50` ~ `65` / **`[-]`** | 甜点预设版默认核心 `-30 mV`；烤机可从 `-50 mV` 起步（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `20` / **`[-]`**（甜点默认）；可试 `35` ~ `45` / **`[-]`** | 甜点预设版默认缓存 `-20 mV`；大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `0`（自动）或 `28` / `29` | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` / **`[-]`**（甜点默认）；可试 `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |
| `CPU 封装 RAPL 配置 → 长期功耗限制手动指定 / 长期功耗限制 (PL1) / 长期功耗时间窗口 / 短期功耗限制 (PL2)` | `启用` / `0 (Auto)` / `56` / `0 (Auto)`（甜点默认） | `0 = Auto` 时由 `A134C001` 按 `1.2x / 1.4x` 出厂熔丝 TDP 写入 PL1/PL2；`Tau` 提升短时高负载持续能力 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号）！** 甜点预设版已预设 `[-]`；`_DEF` 兼容默认版保持原厂 `[+]`，如需负压请手动改为 `[-]`。切勿在需要负压时保留 `[+]`（引擎会安全跳过正压）；`A134C001` v5.5 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.5` **甜点预设版**默认已开启 `长期功耗限制手动指定 (PL1 Ovrd) = 启用`、`长期功耗限制 (PL1) / 短期功耗限制 (PL2) = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 不预设任何负压，保持原厂 `0 mV` / `[+]` / `Tau = 1s`**，但仍包含 v5.5 引擎，且本板原厂 NVRAM `StdDefaults` 中 `长期功耗限制手动指定` 即为 `启用`，PL1/PL2 仍会按当前 Auto 策略处理。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `长期功耗时间窗口 (PL1 Tau)` 调回 `1s` / 关闭 `长期功耗限制手动指定`，严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已移植原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`G581ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`G581ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`G581ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`G581ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？**  
A：这是**正常设计**，不是漏加！本板原厂菜单结构中没有预留独立的 ReBAR 控件。本固件已将从精粤 X99M-H D3 移植的原生 ReBAR `PciBus` 直接绑定到 **`大于 4G 地址解码`**（甜点预设版默认已启用，右侧帮助栏也有说明）：保持启用即自动开启 ReBAR；如需关闭 ReBAR，将 `大于 4G 地址解码` 设为 `禁用` 即可。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存（并确认 `CSM 兼容支持 = 禁用`）；
2. BIOS 中 `大于 4G 地址解码` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：BIOS 里为什么找不到 S3 休眠选项？**  
A：本板原厂 `ACPI Sleep State` 仅提供并锁定为 `Suspend Disabled`（`Setup[0x0A]` 被门控锁定，范围 `0–0`），因此本固件虽内置 `A134S3Pei` v5.5 唤醒恢复驱动，但实际无法选择 S3 休眠；这属原厂限制。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f G581H6.1_full.bin`（或编程器整片写入）。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于 GitHub Discussion #71（[@cqwoo](https://github.com/snow930/SnowMod-X99BIOS/discussions/71)）上传的 `G581H6.1.zip` 内原厂底包 [`G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin)（`$FID = X99H8816`，`H6.1`，`2022-11-02`，BIOS 版本串 `X99KR002`，Intel ME `9.1.30.1008`，16MB SPI，Super-I/O `NCT5567D`）深度定制（已完成全部 `FV/FFS` 校验和、`LZMA` 头与内部 4B 节对齐、`UEFIExtract` 0 告警、`SimSun 16px` 零缺字点阵、四重默认存储同步、`audit-ffs` 与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS / Logo）**
   * `G581ZH.ROM` 与 `G581ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME `9.1.30.1008`）与 [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) 逐字节一致；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS` / `SnowMod-G581-v5.6`（保留 `%04x` / `%x.%02x.%04x` 格式符、同步 `DataDirectory[2].Size` 并重算 PE CheckSum）；
   * `SnowModBrandDxe`（`5A90D301`，`4,184 B`）v5.5 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-G581-v5.6` / `01/01/2027`）、Type 1、Type 2 Version（`H6.1 / SnowMod-v5.5`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**；
   * `SnowModGopLogoDxe`（`5A90D302`）提供 4K/1080p 自适应 SnowMod 开机 Logo（`EFI_OEM_BADGING_PROTOCOL`，`Attribute = 8`，Windows BGRT 合规），并将原厂 `7BB28B99` 静态 `Logo.bmp` 原地替换为 `FFS_PAD`。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 构建 **905 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字**；
   * 默认开启 `静默启动 (Quiet Boot)`：Type-A 补丁将 `Setup` IFR 的 `Quiet Boot` 显式 `DefaultId 0/1` 设为 `1`，并同步 `FV[0]/FV[1]` 的 `AMITSESetup[0x50]=1`。
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17A4`** 字节：`OverClocking Feature = 0x15F8`、`Overclocking Lock = 0x13B6`、`PL1 Ovrd = 0x1391`、`PL1 = 0x138F`、`PL1 Tau = 0x1392`、`PL2 En/Val = 0x1395/0x1396`、`Core Max OC Ratio = 0x161A`、`Core Voltage Offset/Prefix = 0x161E/0x1620`、`CLR Max OC Ratio = 0x1655`、`CLR Min Ratio = 0x1780`、`CLR Voltage Offset/Prefix = 0x1659/0x165B`、`Uncore (SA) Voltage Offset/Prefix = 0x165E/0x1660`、`SVID Support/Voltage = 0x1667/0x1668`）注入 `A134C001` v5.6 驱动（诊断变量 `G581A134Dig`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 在 `FV[3]`（`FV_BOOT`）空闲 `PAD` 注入 32 位 XIP PEI 驱动 `A134S3Pei` v5.6（`0xE994F0`），用于 S3 唤醒后全状态恢复；本板原厂 `ACPI Sleep State` 锁定为 `Suspend Disabled`，实际 S3 不可选；
   * 对 `PpmInitialize (3FFCAE95)`（PE `15,008 B`）应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`（保留外层 DXE_DEPEX）。
4. **隐藏超频菜单解锁**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；本板原厂 `Memory Timings & Voltage Override (0x0081)` 已开放，无需额外插入 `EFI_IFR_REF`。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，严格锁定末尾 `MPDT`）**
   * 从微码区 `17088572` 中仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B00002E`**，将 `MPDT` 严格固定在原厂末尾 `ffs_end - 0x10`，同步更新 `FIT`（清零空槽并保留全部 `Type 0x02/0x07/0x08/0x0A` 非微码条目）。
6. **原生 `PciBus` Resizable BAR 移植（路径 B：复用 `大于 4G 地址解码`）**
   * 本板原厂 `PciBus (3C1DE39F, PE 68,704 B)` 不含原生 ReBAR 分支（与精粤 X99M-H D3 原厂 `PciBus` 逐字节一致）；
   * 移植精粤 X99M-H D3 经 `capstone` 反汇编重定位的原生 ReBAR `PciBus`（PE `69,440 B`，`+0x16` 精确平移全部 33 处 `Setup[0x6C]` 策略读取，绑定 `Above 4G = Setup[0x34]`），最终 `PciBus` PE 与精粤 X99M-H D3 魔改版逐字节一致，并经 `capstone` 反汇编验证策略读取偏移；
   * 本板菜单无独立 ReBAR 选项，保持 `大于 4G 地址解码` 启用即自动开启 ReBAR；清 CMOS 后甜点预设版默认开启 `Above 4G` 并禁用 `CSM`，无需运行 `ReBarState.exe`。
7. **默认存储同步（v5.5 四重）+ `_DEF` 原版默认伴随版**
   * **Setup 基础默认值**：`Above 4G Decoding = Enabled` (`Setup[0x34]=1`)、`CSM Support = Disabled` (`Setup[0x5F]=0`)、`Boot option filter = UEFI only` (`Setup[0x63]=2`)、`Storage/Video/Other PCI OpROM = UEFI` (`Setup[0x65/0x66/0x67]=1`) 已写入 `FV[0] StdDefaults` 与 `Setup IFR`（`CSM Support` 的 IFR 显式默认未改写，详见下方注意）；`9221315B` 与 `$SPF` 中的 `Setup` 基础默认值保持原厂未改写；
   * **`IntelSetup` v5.5 四重默认存储**（`FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 含 `ndef > 0` 尾部 `DefaultId=0/1`、`Platform IFR`）：`OverClocking Feature = Enabled` (`0x15F8=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13B6=1`）、`CPU C State = Enable` (`0x69=1`)、`Package C State limit = C0/C1` (`0x6C=0`)、`CPU C3/C6 = Disable` (`0x6D/0x6E=0`)、`PCH DMI ASPM = Disabled` (`0x1B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x281–0x288=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`PL1 Ovrd = Enabled` (`0x1391=1`)、`PL1/PL2 = Auto` (`0x138F/0x1396=0`)、`PL1 Tau = 56s` (`0x1392=56`)、`Core -30 mV` (`0x161E=30`, `0x1620=1`)、`CLR -20 mV` (`0x1659=20`, `0x165B=1`)、`SA 0 mV` (`0x165E=0`, `0x1660=1`)；
   * **`Quiet Boot = Enabled`**：已同步至 `Setup IFR`（`DefaultId 0/1 = 1`）与 `FV[0]/FV[1]` 的 `AMITSESetup[0x50]=1`；
   * **注意**：`CSM Support` 的 `Setup` IFR 问题带有 `QuestionFlags=0x14`，本次工具已改写 `FV[0] StdDefaults` 中的 `0x005F=0`，但未改写 IFR 显式 `DefaultId=0`（仍为原厂 `1`），且 `9221315B`/`$SPF` 的 `Setup` 基础默认值仍为原厂。因此**清 CMOS 后默认读取 `FV[0] StdDefaults`（`CSM=0`、`Above 4G=1`）**；若手动按 `F3` 加载优化默认值，请检查 `CSM 兼容支持`、`大于 4G 地址解码` 与 `Video` 设置，确认 `CSM=禁用`、`Above 4G=启用`、`Video=UEFI` 后再按 `F4` 保存；
   * **`G581ZH_DEF_8M.bin` / `G581ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述默认存储恢复为原厂默认设置（`Above 4G=0`、`CSM=1`、`Video=Legacy`、`0 mV`、偏移符号 `[+]`、原厂 `Tau=1s`、原厂 C 状态/超频开关/内存测试等；`Quiet Boot` 仍为启用）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
TG-X99G581/
├─ G581ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ G581ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ G581ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ G581ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat        # Windows 10/11 微软签名微码旁路脚本
├─ G581ZH.ROM.report.txt / G581ZH_DEF.ROM.report.txt  # UEFIExtract 结构报告（可选核对）
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.dll / pmxdll32e.dll
├─ README.md / README_EN.md            # 中英文说明文档
└─ 原厂底包/
   └─ G581H6.1_full.bin                # 原厂 16MB 底包（$FID = X99H8816，H6.1，2022-11-02，ME 9.1.30.1008）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`G581ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `baadb3c5e5e028fd1b3e5c2b843b2f56` | `94d7d9b52d736a1dc21fa786e029802f876e565bd74687314c0dcaafc63c4b56` |
| **`G581ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `c99a954d59816049cf9f58b8a5c4c724` | `5aece2ac69a778400d4a68a9e3e6a1c4da3dd8fbf27d4477d1d56f6e77b77f0b` |
| **`G581ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `6e6f1687a18f67c9b5210a6ce17f51de` | `5dae6fbf9fc1f0efd38e03b69226351b35faf72bbb42f6224b8878519a979a75` |
| **`G581ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `7eef09eae510835a26e8f48c2b846f4c` | `c93a1f86688d734e9b3a350de08892a31dc4107e4ce7a86366107917e0139909` |
| [`原厂底包/G581H6.1_full.bin`](原厂底包/G581H6.1_full.bin) | `16,777,216` | 原厂 16MB 底包（`X99H8816`，`H6.1`，`2022-11-02`，ME `9.1.30.1008`） | `6d66012702817ec7ed176996bc370beb` | `77d254337ca046dbc20513954d9cdc1944baa74c61b48188e09634704d655b8b` |

</details>
