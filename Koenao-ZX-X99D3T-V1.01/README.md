# Koenao 科脑 ZX-X99D3T V1.01（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `ZXD3T101ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `ZXD3T101ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `ZXD3T101ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `ZXD3T101ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `ZXD3T101ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `ZXD3T101ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：Koenao 科脑 ZX-X99D3T V1.01（单路 LGA2011-3 DDR3，非 C612 8 系桌面拆机桥 `ME 9.1.37.1002`，16MB SPI 芯片，`$FID = X993T001`，`2020-07-02`，`NCT5532D`）｜**验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3T101/Koenao-ZX-X99D3T-V1.01-flash-kit.zip) ｜ [English Version](README_EN.md)

基于 GitHub Discussion #27 上传包 `x99.zip` 内原厂底包 [`原厂底包/x99.rom`](原厂底包/x99.rom)（`$FID = X993T001`，`2020-07-02`，16MB）深度定制，完整保留原厂前 8MB IFD/ME（`ME 9.1.37.1002`）、原厂图形开机 Logo、硬件驱动与原厂板卡型号，并将原厂 `GraphicsConsole` 与 `CsmVideo` 的 Mode 0 显示模式从 `640×480` 修正为 `800×600`。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并通过移植自 `Huananzhi-X99-TF-V3.0` 的原生 `PciBus` ReBAR 引擎支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库（`898` 字形：`103` 窄字形 + `795` 宽字形），全固件 `missing_glyphs=0`、格式符 100% 保留、脏误译黑名单 0 命中。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 唤醒恢复驱动 (`SnowMod v5.6`)**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（诊断变量 `Sm17CAA134D`，针对本板 `IntelSetup` 总长 `0x17CA` 适配）以及 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 也可直插使用。本板原厂 `ACPI Sleep State` 仅提供 `Suspend Disabled` 一项，甜点预设版与 `_DEF` 均保持原厂档位（`A134S3Pei` 仍已注入）。
* **移植原生 ReBAR 开箱即用（免工具）**：移植 `Huananzhi-X99-TF-V3.0` 的原生 ReBAR `PciBus` 引擎（重定位 `Setup=0x4F`，绑定至 `Above 4G Decoding @ Setup[0x17]`），甜点预设版默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **隐藏菜单解锁 + 显示模式修正 + NVRAM 清理**：解锁隐藏超频/内存菜单，通过 15 字节 `EFI_IFR_REF` 插入并同步 `$SPF` 开放 `0x0081` 内存时序与电压手动调节，`Overclocking Lock` 采用反向逻辑（`RAW=1`）解除锁定；`GraphicsConsole` 与 `CsmVideo` 的 Mode 0 从 `640×480` 修正为 `800×600`；实机提取遗留的脏 NVRAM 已清理为单一有效 `StdDefaults`（`FV[0]` 重建，`FV[1]` 清空为 `0xFF`）。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本 `微码开关工具.bat`，完美适配 Win10/11。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板批次与芯片组（严禁跨刷）**：本固件**仅限 Koenao 科脑 ZX-X99D3T V1.01（DDR3，非 C612 8 系桌面拆机桥 `ME 9.1.37.1002`，`$FID = X993T001`，`2020-07-02`，16MB SPI Flash，`NCT5532D`）**；**严禁刷入其它品牌或其它型号（含 V1.2 等其它版本）的 X99 主板！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `ZXD3T101ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\ZXD3T101\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\ZXD3T101\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`**（`_DEF` 保持 `0 mV` 起步）。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用` | 鸡血与调压总开关（本板 `Overclocking Lock` 已按反向逻辑 `RAW=1` 解除锁定） |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用` | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.6 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已移植原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`ZXD3T101ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`ZXD3T101ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`ZXD3T101ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`ZXD3T101ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：本板怎么没有 S3 休眠选项？**  
A：本板原厂 `ACPI Sleep State` 仅提供 `Suspend Disabled` 一项，本次定制保持原厂档位不变，但 `A134S3Pei` 唤醒恢复驱动仍已注入；如需 S3 休眠请以原厂能力或后续固件更新为准。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于 GitHub Discussion #27 上传包 `x99.zip` 内原厂底包 `x99.rom`（`$FID = X993T001`，`2020-07-02`）深度定制（已完成全部 FV/FFS 校验和、LZMA 流与内部节对齐、SimSun 16px 零缺字点阵、脏 NVRAM 清理与原厂非目标区域逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记**
   * `ZXD3T101ZH.ROM` 与 `ZXD3T101ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + `ME 9.1.37.1002`）与 [`原厂底包/x99.rom`](原厂底包/x99.rom) 逐字节一致；
   * 完整保留原厂图形开机 Logo，并将 `GraphicsConsole` 与 `CsmVideo` 的 Mode 0 显示模式从 `640×480` 修正为 `800×600`；
   * 品牌信息更新为 `SnowMod-ZXD3T101-v5.5`，系统产品名 `ZX-X99D3T V1.01 (SnowMod-X99BIOS)`，主板版本 `V1.01 / SnowMod-v5.1`；
   * 实机提取遗留的脏 NVRAM 已清理为单一有效 `StdDefaults`（`FV[0]` 重建，`FV[1]` 清空为 `0xFF`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化菜单并保留 `x-UEFI-AMI` 语言包原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 从零构建 **898 字形**（`103` 窄字形 + `795` 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，验证 `missing_glyphs=0`、格式符 100% 保留、脏误译黑名单 0 命中。
3. **`A134C001` v5.6 + `A134S3Pei` S3 唤醒恢复**
   * 针对本板 `IntelSetup`（总长 **`0x17CA`** 字节）注入 `A134C001` v5.6 驱动（诊断变量 `Sm17CAA134D`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 注入 32 位 XIP PEI 驱动 `A134S3Pei`（本板原厂 `ACPI Sleep State` 仅提供 `Suspend Disabled`，选项保持原厂档位，唤醒恢复驱动仍已注入）。
4. **隐藏超频菜单解锁 + `0x0081` 插入 + `Overclocking Lock` 反向解锁**
   * 解锁隐藏超频/内存调节菜单；
   * 通过插入 15 字节 `EFI_IFR_REF` 并同步 `$SPF` 打开 `0x0081` 内存时序与电压手动调节（`need_form81=true`）；
   * `Overclocking Lock` 按反向逻辑处理为 `RAW=1`（即解除超频锁定）。
5. **微码组合（支持 E5 v3 鸡血与 E5 v4 直插）**
   * 固件内微码：`0x0406F0 (rev=0x14)`、`0x0406F1 (rev=0xB000036)`、`0x0306F0 (rev=0xFFFF0017)`、`0x0306F1 (rev=0x14)`。
6. **移植原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 移植 `Huananzhi-X99-TF-V3.0` 的原生 ReBAR `PciBus` 引擎，重定位 `Setup=0x4F`（`pcie_shift = -8`），绑定至 `Above 4G Decoding @ Setup[0x17]`，并同步策略表 `policy_map`（`14→14`、`49→41`、`64→56`、`30→23`、`32→23`、`31→24`）；
   * 默认存储同步将 `Above 4G Decoding`、`Resizable BAR 支持` 设为启用并关闭 `CSM`，清 CMOS 后无需 `ReBarState.exe`。
7. **默认存储同步 + `_DEF` 原版默认伴随版**
   * 甜点预设版默认：`Above 4G Decoding = Enabled`、`Resizable BAR 支持 = Enabled`、`CSM Support = Disabled`；`ACPI Sleep State` 保持原厂 `Suspend Disabled`（本板仅此一项可选）；
   * **`ZXD3T101ZH_DEF_8M.bin` / `ZXD3T101ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将默认存储恢复为原厂默认设置（保持原厂 CSM 开启与原厂睡眠默认设置）。

**本地化与完整性校验结果（`localize_verify`）**：

```text
[PASS] Modified FV[1] (0x890000..0xd90000): 209 FFS checksums & 196 LZMA streams OK
[PASS] All non-target regions (FD/ME/NVRAM/Microcode/Untouched FVs) are byte-identical to stock
[PASS] PE .text/.data/.reloc & x-UEFI-AMI integrity verified across all modified modules
[PASS] Format specifiers 100% preserved across all modules
[PASS] SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0
[PASS] Dirty mistranslation blacklist hits: 0
ALL VERIFICATION CHECKS PASSED!
```

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-ZX-X99D3T-V1.01/
├─ ZXD3T101ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ ZXD3T101ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ ZXD3T101ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ ZXD3T101ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat               # Windows 10/11 微软签名微码旁路脚本
├─ README.md / README_EN.md                # 中英文说明文档
└─ 原厂底包/
   └─ x99.rom                              # 原厂 16MB 底包（$FID = X993T001，2020-07-02）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3T101ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c34f18251a28fc8fcd821be31fd00b2c` | `180cb9a57e60a11eee115db99d1fb1522ce6052f3266f7ba703955a3530fc219` |
| **`ZXD3T101ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `513ad25e6284d918b4e6ff5456842342` | `7dc97b2bb46f4f39aace85906cd4e6a71ad46cd1d0bcdd78d78e18cc5e1fc91c` |
| **`ZXD3T101ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `86ee13e357166ba35ef24f28e3926b42` | `94e8abc8093f76d7ce78602108a4f203ce662ac892662eca56c381768c7e22fb` |
| **`ZXD3T101ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `60522649ded53c8afb3d6c0b383e8284` | `0f61ca1b0297d40129a870ae8ae2ced4bf55841bb5145180f3ab3bb5925ac5d6` |
| [`原厂底包/x99.rom`](原厂底包/x99.rom) | `16,777,216` | 原厂 16MB 底包（`$FID = X993T001`，2020-07-02） | `69FB86E236D5726A3105344E4C2AF881` | `AA68BB880E8D136A83956A6CD8FB9C33C5C87C83ECC39F0212B876470E6A0A5F` |

</details>
