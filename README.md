<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 定制 BIOS（SnowMod-X99BIOS）</h1>

  <p>🌐 <strong>中英对照与批注菜单</strong> · ⚡ <strong>全动态鸡血与 IA/CLR/SA 三路独立调压</strong> · 🔓 <strong>隐藏菜单解锁</strong> · 🚀 <strong>原生 ReBAR 开箱即用</strong> · 🛠️ <strong>一键刷写套件</strong></p>

  <p>
    <strong>系列简称</strong>：<strong>Snow X99</strong> ｜ <strong>GitHub 仓库</strong>：<a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>安全刷写工具</strong>：<a href="https://github.com/snow930/SnowMod-X99-Safe-Flasher">SnowMod 助手</a>（<a href="https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases">Beta 下载</a>） ｜ <strong>官网门户</strong>：<a href="https://snow930.github.io/">snow930.github.io</a>（<a href="https://snow930.github.io/boards/">固件库</a> · <a href="https://snow930.github.io/guides/">教程</a> · <a href="https://snow930.github.io/changelog/">更新公告</a>） ｜ <strong>QQ 交流群</strong>：<code>1137521727</code><br>
    更新记录：<a href="CHANGELOG.md">CHANGELOG.md</a> ｜ English version: <a href="README_EN.md">README_EN.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&amp;label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&amp;label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&amp;label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20玩家实测打卡-招募墙%20%2F%20反馈-2EA043?style=flat-square" alt="玩家实测打卡"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20支持项目-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

> **Windows 套件 v6.5**　[统一入口与离线验收](docs/flash-kit-v6.md)。仅从可信发布包运行，按文件名选择，备份失败自动停止。

欢迎按 PCB 版本[补充主板硬件规格](common/hardware/README.md)，附上手册、照片或实测链接。选板资料不参与刷写判断。

**Snow X99**（仓库名：`SnowMod-X99BIOS`）是专为 Intel LGA2011-3（X99）平台打造的深度定制开源 BIOS 系列。基于各品牌原厂 BIOS 进行重构与调优，**免去手动外挂 EFI 鸡血驱动的繁琐流程**，刷入后即可直接在 BIOS 菜单中调节核心/缓存负压与超频参数，提供开箱即用的中英对照与批注式定制固件与一键刷写套件。

> ⚠️ **免责声明**：刷写魔改 BIOS、降压、拉功耗墙及关闭 SVID 均存在变砖、硬件过热或损坏主板供电等风险，固件与参数仅供技术交流与个人学习参考。操作前请务必备份原机 BIOS，由此产生的一切硬件损坏或数据损失均由操作者自行承担。

---

### 🧭 快速导航（直达各板块）

| 板块 | 说明 | 板块 | 说明 |
| :--- | :--- | :--- | :--- |
| [✨ 核心特性](#key-features) | 相对原厂的 5 大改进 | [📋 支持主板一览](#supported-boards) | **117 款主板固件下载** |
| [🚀 新手刷写指南](#quick-start) | 刷前必看 + 抄作业 + 排错 | [🏷️ 文件命名与版本说明](#naming-conventions) | `.ROM` / `_8M` / 甜点 / `_DEF` |
| [📢 最近更新](#recent-updates) | 最新版本与社区实测 | [📖 详细刷写与调优](#step-1-flash) | 进阶参数与微码说明 |
| [🖥️ ReBAR 与老卡兼容](#rebar-compat) | 纯 UEFI 与无 GOP 说明 | [⚡ 功耗墙与鸡血原理](#power-limit-deep-dive) | 熔丝墙对比 · [⚠️ 风险提示](#warnings) |

---

<a id="key-features"></a>

### ✨ Snow X99 核心特性

| 改进方向 | 原厂 BIOS | Snow X99 定制版（全仓 117 款；116 款已统一升级至 v5.6） |
| :--- | :--- | :--- |
| 🌐 **中英对照菜单** | 纯英文菜单，新手难上手 | 规范中文菜单 + 右侧英文原名与实用批注，内置完整中文字库不缺字 |
| ⚡ **鸡血 / 降压 / 超倍频** | 锁多核睿频，需外挂 EFI；不支持直接调压或超倍频 | 刷入即解锁 E5 v3 全核睿频，BIOS 内直接降压降温（睡眠唤醒不失效）；支持不锁倍频 U 拉倍频与正负调压/定压；双路同步生效；提供**甜点预设版**与 **`_DEF` 兼容默认版**（[收敛基线](docs/CONVERGENCE_MATRIX.md) · [深度原理](#power-limit-deep-dive)） |
| 🔓 **隐藏菜单解锁** | 隐藏超频总开关与内存时序/电压项 | 放开超频总开关、内存频率/小参时序、内存电压、倍频限制、**PP0 电流墙 (`MSR 0x601`)** 等隐藏选项 |
| 🚀 **现代显卡 ReBAR** | 普遍不支持 Resizable BAR | 绝大多数型号原生集成，搭配现代显卡刷甜点预设版自动开启、清 CMOS 不失效（极少数早期老底板需附带小工具） |
| 🛠️ **微码与一键套件** | 残留微码阻碍鸡血，刷写门槛高 | 清理妨碍 E5 v3 鸡血的冗余微码（保留 E5 v4 支持）；附 Windows 优先只刷 BIOS 区一键脚本、微码开关与原厂参考底包 |

---

<a id="quick-start"></a>

### 🚀 新手无脑刷写与设置指南

#### 一、刷前必看（选对板、选对版本）

1. **严禁跨型号或跨批次盲刷。** 核对 PCB 丝印、版本和 SPI 容量。华南 TF V3.0 固件仅在 V3.0 / V1.1 实测，V1.0 / V2.0 须核对原厂 BIOS 批次与 `$FID`。**严禁刷入 TF V6.0 或 TF V7.0。**
2. **系统能正常启动且板型支持时，优先用套件内 Windows 一键脚本**（也可用图形化 **[SnowMod 助手（Beta）](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)** 自动体检）：
   - 右键 **【以管理员身份运行】** `一键刷写BIOS.bat`（自动备份原 BIOS，仅刷 8MB BIOS 区，不动原厂 ME / 网卡 MAC，最安全）。
   - ※ 如手动用 AMI AFU，必须用 Aptio 5 版（`AFUWIN v5.x`）刷 `*_8M.bin`，用 `v3.x` 会报 `Error 18`。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`（兼容读取旧版 `备份/`），写入后回读校验。

| 脚本选项 | 默认预设 | 适用人群 |
| :--- | :--- | :--- |
| **甜点预设版** | 鸡血开启、轻度降压（`-30/-20 mV`）、`56s` 功耗墙、关 CSM、原生 ReBAR、`C0/C1` | **仅限**：已确认系统盘为 **GPT 分区（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |
| **兼容默认版（`_DEF`）** | 保留全部魔改功能，默认关闭 `超频功能总开关`（114/116），保留原厂默认（开 CSM、关 4G/ReBAR、`0 mV`、`Tau = 1s`） | **MBR 系统盘（传统引导）必选！** 老显卡（如 R9 390 等不支持 ReBAR 的卡）/ 矿卡 / 无 GOP 亮机卡 / **不确定分区表或兼容性时必选** |

#### 二、刷完 BIOS 怎么设（懒人 1 步，进阶 3 步）

* **第 1 步（必做）：恢复默认** — 刷完断电清一次 CMOS，或进 BIOS 按 `F9` 加载优化默认 → `F10` 保存重启。
  > 💡 **懒人直用**：如果你刷的是 **甜点预设版**，做到这一步就已经自动开好鸡血、轻度降压和 ReBAR，不想折腾可直接跳到 **第 3 步**！
* **第 2 步（可选进阶）：基线差异 + 6 行调优分叉**（按完后按 `F10` 保存重启；降压填**正整数 mV**，符号选 `[-]`；菜单均在 `Intel 平台设置` 下）：

**① 固件开箱基线差异（先确认你刷的是哪一版；全仓实扫 116 对镜像）**

| 项目 | 甜点预设版（GPT + GOP 显卡） | 兼容默认版 `_DEF`（MBR / 老卡保底） |
| :--- | :--- | :--- |
| CSM / 大于 4G 地址解码 / ReBAR | 禁用 / 启用 / 启用 | 启用 / 禁用 / 禁用（**MBR / 无 GOP 老卡勿改**） |
| 超频功能总开关 | `启用`（116/116） | **`禁用`**（114/116，仅 `E097ZH` / `I9TGUIZH` 为 `启用`） |
| 长期功耗限制手动指定 / PL1·PL2 / 时间窗 | `启用` / `0`（**1.2× / 1.4× TDP**）/ `56 秒` | `启用`（116/116）/ `0`（116/116）/ `1 秒`（115/116）* |
| 核心 / 环形总线 / 非核心 (SA) 电压偏移 | `30` / `20` / `0`（`[-]`） | `0` / `0` / `0` |
| C 状态默认值 | `C0/C1 状态`、`CPU C3/C6 报告 = 禁用` | 沿用原厂（`0x17CB` 52 块样本：`C6 (状态保持)` 44 / `C0/C1` 7；`C3 = 禁用` 52/52；`C6 = 启用` 50/52） |

> `*` `_DEF` 在 `超频功能总开关 = 禁用` 时，驱动跳过 `ApplyPowerLimit`，保留原厂 BIOS 功耗墙；手动开启总开关后，若仍保持 `长期功耗限制手动指定 = 启用`，驱动按 **`1.2× / 1.4× TDP`** 写入；要严格跑 **`1.0× / 1.2× TDP`**，需把 `长期功耗限制手动指定` 改为 **`禁用`**（`I9TGUIZH_DEF_8M.bin` 默认时间窗为 `0`）。

**② E5 v3 调优分叉表（两版通用；`_DEF` 须先开 `超频功能总开关 = 启用`）**

| BIOS 选项 | 🏆 性能优先（开微码旁路） | 🛡️ 稳定优先（保留微软原版微码，如 `0x44`） |
| :--- | :--- | :--- |
| Windows 运行态微码 | `Rev 0`（`微码开关工具.bat` 旁路，跳过安全微码） | 原版（不动微软 `mcupdate_GenuineIntel.dll`） |
| **CPU C6 报告** | **禁用**（必关；开 C6 易全核锁 1.2 GHz / 冻屏） | **禁用**（无人值守首选；求低待机 / 单核可留 `启用`，存在轻载冻屏嫌疑） |
| 封装 C 状态限制 | `C0/C1 状态`（短轮可选 `C6 (状态保持)`） | `C0/C1 状态`（或保留原厂 `C6 (状态保持)`） |
| SVID 调压通信支持 | 启用（日用）；强散热 / 直吹供电可`禁用`（FPU 拉满，但功耗读数失真且温控兜底） | 启用（原版微码下禁用无提频收益） |
| 核心 / 环形总线电压偏移 | 稳后可试 `50～60` / `20`（`[-]`） | 甜点保留 `30` / `20`；排障先归 `0`，稳后可试 `50` / `20`（`[-]`） |
| 功耗墙（手动指定 / PL1·PL2 / 时间窗） | `启用` / `0`（**1.2× / 1.4× TDP**）/ `56 秒`† | 严格 **`1.0× / 1.2× TDP`** 选 `禁用`（不覆盖时间窗）；供电散热充足可留 `启用`（**1.2× / 1.4× TDP**）+ `1～56 秒` |

*保持默认不动：`CPU C 状态 = 启用`、`CPU C3 报告 = 禁用`、`增强停机状态 (C1E) = 保留默认`（`0x17CB` 样本 49/52 为`启用`）、`环形总线最小 / 最大倍频 = 12 / 0`、`非核心 (SA) 电压偏移 = 0`、`PP0_CURT_CFG_CTRL_MSR`（默认不改，详细参数见 [Step 2](#step-2-bios-tuning)）。**E5 v4 用户**跳过微码旁路，且建议将 `CPU C6 报告` 改为 **`启用`**。若仅因调参导致不开机，断电清除 CMOS 即可恢复。*

*`†` 单机实测参考（非通用默认）：`华南 X99-TF V3.0 + E5-2696 v3` 硬件时间窗上限为 `40 秒`、历史对照 `230 / 250 W`；`Rev 0` 禁用 `SVID` 实测 FPU `3.39 GHz / 83°C`（`107/129` 温控）/ 墙端插座 `505 W`；`−70 / −80 mV` 曾在 `APIC ID 20` 报 `WHEA 19`；`0x44 + C6 关` 尚缺同条件 7-Zip 基准。*

**🔓 不锁倍频 CPU（`E5-1650/1660/1680 v3`、`i7-5xxx/6xxx`）超倍频要点**（`E5-1620/1630 v3`、`E5-1600 v4`、`E5-2600 v3/v4` 锁倍频只需看上表降压；详情见 [完整不锁倍频指南](#step-2-unlocked-oc)）：

| 调节项 | 建议设置 | 说明 |
| :--- | :--- | :--- |
| **起步倍频** | 先比默认睿频高 `1~2` 档（如 `38~40`） | `Core / CLR` 偏移先保持 `0`（别套大负压）；稳了逐档 `+1`，进系统频率被卡则同步放开 `XE 倍频限制` |
| **调压方式（v5.6）** | 降温选 `[-]`（`-15~-30 mV`） / 冲高选 `[+]`（`+20~+50 mV`）或定压 `Override` | v5.6 已支持正负偏移与固定电压，加压冲频时注意紧盯温度 |
| **功耗墙与核验** | 放宽 `PL1/PL2` 与 `Tau = 56s`（日常保持 `SVID = 启用`） | 进系统可运行套件内 [`鸡血超频检测.bat`](tools/鸡血超频检测.bat) 或 [`运行态诊断.bat`](tools/运行态诊断.bat) 核验；仅调参后无法启动时，先断电清 CMOS |

* **第 3 步（仅 E5 v3 需要，v4 跳过）：进系统确认鸡血** — 运行套件内 `运行态诊断.bat` 或用 CPU-Z / HWiNFO 跑满载看全核频率：
  - **频率已拉满**：直接正常用，什么都不用再动！（无需运行微码开关，QQ 群多位玩家实测开启后可能导致内存延迟升高、读写速度下降）
  - **频率没上去**：右键 **【以管理员身份运行】** `微码开关工具.bat` → 按 `Y` → 重启。（**严禁**手动删 `System32\mcupdate_GenuineIntel.dll`，会导致蓝屏开机修复循环！）

#### 三、常见问题快速自救

| 故障现象 | 常见原因 | 解决办法 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关了 CSM），但原系统盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ `F10` 保存。仍无法启动时见下方编程器恢复步骤 |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**，并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` 排除灰度滤镜 |
| 刷完黑屏但机器通电 | 老显卡 / 矿卡不支持纯 UEFI | 用 SPI 编程器写入对应板型的完整 `*_DEF.ROM`，按下方步骤校验并断电清 CMOS |
| 进 BIOS 乱码满屏 | CSM 视频=传统 (Legacy) 下开了 Above 4G | 断电清 CMOS 即可恢复，切勿两者同开 |
| E5 v4 单核/双核睿频上不去（卡全核频率） | 甜点预设版默认关闭了 CPU C6 报告 | 进 BIOS **高级电源管理 → CPU C 状态控制**，将 **`CPU C6 报告`** 改为 **`启用`** 即可（封装 C 状态保持 `C0/C1`） |
| 刷完卡 POST 代码 / 无法点亮 | 开机自检未通过 | 用 SPI 编程器写入匹配的整片镜像或原机整片备份，步骤见下方 |

<a id="spi-recovery"></a>

**黑屏、无法启动或需要回退时，如何用 SPI 编程器恢复？**

1. 核对 PCB 版本和芯片容量。16 MB 主板用对应板型的完整 `.ROM` 或本机原始整片备份。仅以 [华南 TF V3.0](Huananzhi-X99-TF-V3.0/README.md) 为例，现代 GOP 显卡配 GPT 系统盘用 `TFZH_V30.ROM`，无 GOP 老卡或 MBR 系统盘用 `TFZH_V30_DEF.ROM`。切勿把 8 MB BIOS 区文件写满 16 MB 芯片。
2. 对照对应版本的主板说明核对文件 **MD5**。原机备份按备份时记录的校验值核对。不一致就停止。
3. 断开主板电源，用 **SPI 编程器** 整片写入并回读比对。确认一致后移除编程器，保持断电，**清 CMOS** 后再通电。没有设备或不熟悉操作，请交给维修人员。

> 💬 **发群求助请附**：主板型号 + 版本号、CPU、显卡、刷的文件名、故障现象 / 卡的代码（进阶原理与详细图文见文末 [详细刷写与调优说明](#step-1-flash)）。

> ✅ **玩家实测打卡与反馈入口**：刷入成功或遇到任何问题？欢迎反馈你的实机配置与点亮结果，帮助将 `⚠️ 未实机测试` 升级为 `✅ 社区已实测`！
> - **免登录图文打卡（推荐，无需 GitHub 账号）**：进入 Windows 后可运行套件内的 [`运行态诊断.bat`](tools/运行态诊断.bat)（只读生成脱敏硬件/微码/ReBAR/`*Dig` 体检摘要并自动复制剪贴板），再点击下表对应主板的 **「打卡反馈」** 直达官网主板页底部免登录打卡区粘贴提交，或浏览 [待实测主板招募墙](https://snow930.github.io/community/#untested-boards-title)
> - **GitHub Discussions（上传 `.zip` 备份/日志）**：[提交实测打卡贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1-board-check-in&title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%0A-+FID%EF%BC%9A%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0)（支持直接拖拽截图与备份压缩包）
> - **提交原厂 BIOS 求适配**：[发起求适配贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82-board-requests&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%BF%A1%E6%81%AF%0A-+%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7%EF%BC%9A%0A-+FID%EF%BC%88%E5%A6%82%E5%B7%B2%E6%9C%89%EF%BC%89%EF%BC%9A%0A-+PCB+%E5%9E%8B%E5%8F%B7%E4%B8%8E%E7%89%88%E6%9C%AC%EF%BC%9A%E8%AF%B7%E6%8F%90%E4%BE%9B+PCB+%E4%B8%9D%E5%8D%B0%E5%8F%8A%E6%B8%85%E6%99%B0%E7%85%A7%E7%89%87%0A-+CPU+%2F+%E5%86%85%E5%AD%98+%2F+%E6%98%BE%E5%8D%A1%E9%85%8D%E7%BD%AE%EF%BC%9A%0A%0A%23%23+%E5%8E%9F%E5%8E%82+BIOS%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%B8%8B%E8%BD%BD%E5%9C%B0%E5%9D%80%EF%BC%9A%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%0A-+%E5%BD%93%E5%89%8D+BIOS+%E5%AD%98%E5%9C%A8%E7%9A%84%E9%97%AE%E9%A2%98%EF%BC%9A%0A%0A%23%23+%E5%A4%87%E4%BB%BD%E4%B8%8E%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82%0A-+%E6%98%AF%E5%90%A6%E5%B7%B2%E4%BD%BF%E7%94%A8%E7%BC%96%E7%A8%8B%E5%99%A8%E5%AE%8C%E6%95%B4%E5%A4%87%E4%BB%BD%EF%BC%9A%0A-+%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%EF%BC%8C%E5%88%B7%E5%86%99%E5%89%8D%E5%8A%A1%E5%BF%85%E4%BF%9D%E7%95%99%E5%8E%9F%E5%8E%82%E5%A4%87%E4%BB%BD%0A-+%E5%B8%8C%E6%9C%9B%E9%80%82%E9%85%8D%E7%9A%84%E5%8A%9F%E8%83%BD%EF%BC%9A%0A-+%E5%85%B6%E4%BB%96%E8%AF%B4%E6%98%8E%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A) ｜ **Bug / 异常反馈**：[提交 GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **图形化固件检索 & 教程站**：[固件库](https://snow930.github.io/boards/) · [防变砖图文教程](https://snow930.github.io/guides/) · [更新公告](https://snow930.github.io/changelog/)
> - **QQ 交流群**：<code>1137521727</code>（Snow X99 玩家交流 · 刷机互助 · 问题反馈）

---

<a id="recent-updates"></a>

### 📢 最近更新

> 以下仅保留最近更新（2026-12-21 ~ 2027-01-02），完整历史见 [CHANGELOG.md](CHANGELOG.md)。

* **2027-01-02（新增 3 款主板并替换为定制静态 `brand_logo.bmp` + 精粤 `D3/D4 V4.1` 去重兼容补注，全仓扩至 117 款）**：新增 [爱国者 `aigo X99M D3`](Aigo-X99M-D3/README.md)（`$FID = A99M4301`，DDR3，`ME 9.1.37.1002`，原厂原生 ReBAR，`Form 0x0081` + `$SPF` 同步，`907` 字形）、[华南金牌 `X99-AD4 V2.0 / V2.2`](Huananzhi-X99-AD4-V2.0/README.md)（`$FID = X9AD4008`，DDR4，C612 `SPS 3.1.3.72`，同源移植 `AD4 V2.3` 原生 ReBAR 并反汇编重定位 `Setup 0x7E→0x7D` / `IntelSetup 0x17EC→0x17CB` / 33 处偏移，`Form 0x0081` + `$SPF` 同步，`922` 字形）、[科脑 / 巨械师 `X99Z V102 (C612RD25)`](Koenao-X99Z-V102-C612RD25/README.md)（`$FID = C612RD25`，实测为非 C612 `ME 9.1.37.1002`，与旧版 `C612RD24R` 前 8MB 差异 `45,440 B` 禁混刷，已移除 `ReBarDxe` `A8EE1777` 并同源移植原生 ReBAR，`904` 字形）；3 款新板均嵌入定制静态 `brand_logo.bmp`（`1200×900` 8bpp，MD5 `59507b568517b6e677728fc02dfcd5db`）并标记 `⚠️ 未实机测试`。同时核验夸克备份 `X99M PLUS D3(V4.1)主板BIOS文件(1).rar`（`2022-06-15` / MD5 `1F7E630B4FFB5C9D8C18561857261495`）与 [精粤 `X99M-PLUS D4 V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README.md) **100% 逐字节相同**，不重复建板并将 `expectedMemory` 放宽为 `ANY`。（`Supermicro X10DAi` 官方下载需登录账号，待提供原厂底包后补齐。）

* **2027-01-02（全仓推广 SnowMod `v5.6` RC9 + 统一新版极简 `SnowMod` 开机 Logo，覆盖 113 款主板；全仓 114 款）**：全仓 **111 款标准主板**（226 份 `*_8M.bin`、214 份配对 16 MB `*.ROM`、12 款双路 `*MpAll` 及 5 个 `src/*.efi` 目录，含新增 `Jingsha-X99SE-D3`）以及 2 款仅编程器板（[超微 `X10DRi`](Supermicro-X10DRi/README.md)、[华擎 `X99 Extreme3`](ASRock-X99-Extreme3/README.md)）统一升级至 **`v5.6` RC9**：针对 Haswell-EP（`0x306F2`）断电冷启禁用 SVID 返回 `CC=0x07`（`OC_MB_REBOOT_REQUIRED`）的问题，新增带 `SmSvidRst` 1 字节 NV 写后回读校验防死循环保护的单次自动 Warm Reset（第 2 启立即清零并置位 `DIAG_SVID_RST = 0x00040000`，延迟复位分支亦跳过 boot 1 `OC_LOCK` 并独立注册 `EndOfDxe`，`A134S3Pei.c` 保持零复位），全仓同步更新 `[SVID Support]` / `[SVID Control Enable]` BIOS 右上角帮助文本；110 款标准板（77 款 `SnowModGopLogoDxe` + 33 款静态 `492×400` BMP）同步统一为新版极简 `SnowMod` 开机 Logo（`brand_logo.bmp` 无损居中裁切，保留 `PASN-X99-I9T-V1.3-GUI`、超微、华擎、技嘉 4 款原厂 Logo）；`Huananzhi-X99-TF-V7.0` 定点回收 `[208]`/`[211]` 内部空闲 PAD（零原厂模块搬移），`ASRock-X99-Extreme3` 保持裸 `_FIT_` 表逐字节不变，[技嘉 `GA-X99-UD4 (rev. 1.0)`](Gigabyte-GA-X99-UD4-V1.0/README.md) 保持专用 M.I.T. `v5.5` 不动。已在华南 `X99-TF V3.0 + E5-2696 v3` 实机冷启验证通过（`TFV30A134Dg = 0x00041BAE`，详情见 [docs/v5.6.md](docs/v5.6.md) 与 [收敛矩阵](docs/CONVERGENCE_MATRIX.md)）。日常不禁用 SVID 的玩家**无需急于重刷**；需要使用 SVID PowerCut 或新版开机 Logo 的用户可按需更新。

* **2027-01-01（全仓统一升级至 SnowMod `v5.6` RC7：110 款标准板 + 2 款仅编程器板）**：全仓 **110 款标准主板**（224 份 `*_8M.bin` 与配套 16 MB `*.ROM`、12 款双路 `*MpAll` 及 5 个 `src/*.efi` 目录）以及 2 款仅编程器板（[超微 `X10DRi`](Supermicro-X10DRi/README.md)、[华擎 `X99 Extreme3`](ASRock-X99-Extreme3/README.md)）统一重编译升级至 **`v5.6`（RC7）**，新增 `SmPwrSnap v2`（168B）与 `EndOfDxe` 无条件只读采样、16-bit `PL1 Tau` 读宽/越界修复、`OC_LOCK` 安全退出与 `SmPerfMode` 性能模式支持（详情见 [docs/v5.6.md](docs/v5.6.md) 与 [收敛矩阵](docs/CONVERGENCE_MATRIX.md)）；[技嘉 `GA-X99-UD4 (rev. 1.0)`](Gigabyte-GA-X99-UD4-V1.0/README.md) 因采用无标准 Intel OC 偏移的 M.I.T. 专用构建，保留现有 `v5.5` 镜像不动。刷写套件同步纳入 `性能模式切换.bat` 与 `分线程测试.bat`。当前已在 `v5.5` 稳定运行的玩家**无需急于重刷**；需要 `SmPwrSnap v2` / `SmPerfMode` 遥测调优或不锁倍频 `OC_LOCK` 修复的用户可按需更新。

* **2026-12-31（社区实测同步：劲鲨 `X99-D8I` 实测 `v5.5` 8MB 完美使用）**：QQ 群友 **2698v3-劲鲨d8i** 实机反馈，[劲鲨 X99-D8I+ / X99-D8I](Jingsha-X99-D8I-PLUS/README.md)（`$FID = X99-D007`）在 **X99-D8I** 主板搭配 `E5-2698 v3` 上先用编程器写回原版 BIOS、再刷入网站最新 `v5.5` 8 MB 定制镜像后完美使用；同步清除文档残留的“v5.4 待实机反馈”标注及子 README 历史笔误。本次仅更新文档与验证记录，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。
* **2026-12-30（社区实测同步：科脑 `ZX-D3M V1.2` 与 `ZX-X99D3M V1.21` 8M 通刷及黑金刚 `X99Ultra-D3` 跨刷修复）**：[科脑 ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README.md)（`$FID = 99D3M005`）晋级 `✅ 社区已实测`——B 站用户 **风挽寄遥舟** 实机测试反馈：**科脑 `ZX-D3M V1.2`（`99D3M005`）与 [科脑 ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README.md)（`99D3M006`）的 8 MB BIOS 区可通刷且功能均正常**（`V1.21` 底包版本较新）；同时针对该主板存在的 **`SYSFAN` 无法调速**与 **`EFI Shell` 缺失**问题，实测可通过跨刷 [黑金刚 KINGBOX X99Ultra-D3](Kingbox-X99-Ultra-D3/README.md)（`$FID = X9UD3001`，仅刷 8 MB BIOS 区）解决。跨版/跨牌刷写前请务必先备份原机 BIOS、仅刷写 8 MB `-bios` 区并备好编程器（不同生产批次可能存在差异）。本次仅更新文档与验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。
* **2026-12-30（新增科脑 `ZX99_V1.31`（`KLX99114`，8MB 纯 BIOS）与精粤 `X99M GAMING D3 V1.0` `X9MPS004`，全仓扩至 113 款 / 17 品牌，基于 `v5.6` 驱动栈；另完成 2 份底包同源去重）**：新增 [科脑 ZX99 V1.31 (`ZX99_V1.31` / `KLX99114`)](Koenao-X99-KLX99114/README.md)（8MB 纯 BIOS `-bios` 专用、清除旧 `Ser8989_DXETurboHack`、原生 ReBAR、`Form 0x0081` + `$SPF` 同步）与 [精粤 X99M GAMING D3 V1.0](Jingyue-X99M-GAMING-D3/README.md)（`$FID = X9MPS004`、`2024-10-09`、正统 C612 `SPS 3.1.3.72`、3 顶级 FV、原生 ReBAR）；核验 **`科脑 X99E V1.3 DDR3`** 与 [Koenao-X99E3-V1.4](Koenao-X99E3-V1.4/README.md) 除运行态 NVRAM 外全片 0 字节差异，**`X99H671 DDR3`** 与 [TG-X99G581](TG-X99G581/README.md) 除运行态 NVRAM 外全片 0 字节差异，均已补注兼容无需重复建板。
* **2026-12-29（新增 `PASN X99-I9T V1.3` GUI 图形化界面版 `X99104`，全仓扩至 111 款 / 17 品牌，基于 `v5.6` 驱动栈）**：基于 MSI Click BIOS II GUI 底包新增 [**PASN X99-I9T V1.3（GUI 图形界面）**](PASN-X99-I9T-V1.3-GUI/README.md)（`$FID = X99104`，`2018-10-11`，DDR4，8 系桥 `ME 9.1.40.1000`，`NCT6792D`，`ReBarDxe + ReBarState.exe`，纯净 `FV[0]` + `Form 0x0081`/`0x03A3` 解锁、`966` 字形、保留原厂 `OemLogo`/`MyOemLogo1`/JPEG `Logo.bmp`、`v5.6`，`⚠️ 未实机测试`；与普通传统界面版 `X9I9T006` 为**同一主板的两种界面固件**，切换后请断电清 CMOS）。
* **2026-12-29（新增 `PASN I9T V1.3` + 华南 `X99-T8 V7.0` 升级官方干净底包，全仓扩至 110 款 / 17 品牌，基于 `v5.6` 驱动栈）**：[**PASN I9T V1.3**](PASN-X99-I9T-V1.3/README.md)（`$FID = X9I9T006`，`2018-01-26`，8 系桥 `ME 9.1.40.1000`，`NCT6792D`，`ReBarDxe + ReBarState.exe`，`.rsrc+0x20` 解锁 `Form 0x0081` 与 `0x03A3`、`917` 字形、双语 `v5.6`）；[**华南 X99-T8 V7.0**](Huananzhi-X99-T8-V7.0/README.md) 替换为官方默认干净底包 `99t8v70.bin`（`2026-09-14` 包，移除 `0x306F2:0x3D`）并重建全部 8 个双语/纯英文 `v5.6` 变体（`918` 字形 + `SnowModGopLogoDxe`）。均标记 `⚠️ 未实机测试`。
* **2026-12-29（新增科脑 `ZX-X99D4M4 V1.11`，全仓扩至 109 款 / 16 品牌，基于 `v5.6` 驱动栈）**：基于实机编程器备份（`$FID = X99M4003`，`2023-09-05`，DDR4，桌面 8 系南桥 / `ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`）新增 [科脑 ZX-X99D4M4 V1.11](Koenao-ZX-X99D4M4-V1.11/README.md)（`⚠️ 未实机测试`）：移除 `0x306F2:0x43` 保留 E5 v4 `0x406F1:0xB000036`、`MPDT` 与 `FIT @ 0xFFD90000`，注入 committed `HEAD` `A134C001 v5.6`（`D4m411A134D`）与 `A134S3Pei v5.6`，**逐字节保留原厂 `PpmInitialize` 防重启循环**与原厂原生 ReBAR `PciBus`，解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` 与 `Form 0x0081`（`$SPF` 平移 `2,111` 处指针），四重默认同步（含活跃 `FV[1]` `attr=0x88` 尾节点对齐），`SimSun 16px` `896` 字形 `0` 缺字；产出 `D4M411ZH` 与 `D4M411ZH_DEF`（**严禁与 `V1.13 / X99M4004` 互刷**）。
* **2026-12-28（新增华南 `X99-QD3`、超微 `X10DRi`、巨械师 `X99-V9S MV872000`，全仓扩至 108 款 / 16 品牌，新板基于 `v5.6` 驱动栈）**：三款新板直接基于当前 `HEAD` 的 `v5.6`（RC3）源码编译并如实标记 `-v5.6`（默认甜点参数仍与 `v5.5` 基线一致，均标记 `⚠️ 未实机测试`）。新增 [华南金牌 X99-QD3 V1.0](Huananzhi-X99-QD3/README.md)（`$FID = H81X9903`，DDR3，保留原厂 `PpmInitialize` 防 `12x` 锁频 + 移植 `QD4-V1.0` 原生 ReBAR，`908` 字形；**严禁与 DDR4 `X99-QD4` 互刷**）、[超微 Supermicro X10DRi](Supermicro-X10DRi/README.md)（[Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80)，`$FID = 00728007`，双路 DDR4 / C612 / 官方 `3.4a`，**编程器整片 16MB 专用**，`SmX10MpAll v5.6` + `ReBarDxe` + `ReBarState.exe`，清零 `AMITSE` `gPagesToRemove` 开放顶栏 `IntelRCSetup` 与隐藏菜单，保留原厂 `7BB28B99` Logo 保障 BMC/iKVM，`934` 字形）及 [巨械师 X99-V9S（`MV872000`）](Juxieshi-X99-V9S-MV872000/README.md)（`2026-07-08`，DDR4，`NCT6796D`，原厂原生 ReBAR 双开关，`910` 字形；**严禁与旧版 `G796K010` 互刷**）。
* **2026-12-28（社区实测同步：华南 `X99-F8 V5.0` & 全仓 `X_DOS.bat` 防呆修复）**：[华南金牌 X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)（`$FID = G3X99916`）晋级 `✅ 社区已实测`（[Issue #78](https://github.com/snow930/SnowMod-X99BIOS/issues/78)：`@kimouser64` 使用编程器烧录 16M 镜像正常开机进系统）；同步排查并清理全仓 95 份 `X_DOS.bat` 在 16M 读取失败回退分支中残留的旧版 `*_BIOS_ONLY.bat` 提示，补上 DOS 手动刷 8M 必须加 `-bios`（`fpt -f <8M_FILE>.bin -bios`）的明确防砖警告。本次仅更新验证状态与 DOS 脚本提示，不涉及 BIOS 镜像改动。
* **2026-12-28（社区实测同步：科脑 `ZX-X99D3M V1.21`）**：[科脑 ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README.md)（`$FID = 99D3M006`）晋级 `✅ 社区已实测`（[Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79)：`@TigerShota` 使用 `E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G` 实测 `_DEF` 版 `D3M121ZH_DEF_8M.bin` 正常点亮，中文 BIOS 菜单、`SmOcSnap` 诊断及 10 核满载全核鸡血 `3.39–3.40 GHz` 均正常）。本次仅更新验证状态，不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-28（新增科脑 `ZX-X99D3M V1.21` 8MB 纯 BIOS 定制版，全仓扩至 105 款 / 15 品牌）**：基于 `@TigerShota` 在 [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) 提供的 8 MB 纯 BIOS Region 底包（`$FID = 99D3M006`，`2024-03-05`，DDR3，`NCT5532D`，`ALC892`）新增 [科脑 ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README.md)（严格仅提供 `D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin` 与 `-bios` 脚本，严禁与 `99D3M005` / `9D3MR202` 混刷）；完整集成 **SnowMod v5.5**（移除 `0x306F2`、保留 E5 v4 `0x406F1`、`A134C001`/`A134S3Pei` v5.5、`PpmInitialize` 三点防覆写、原厂原生 ReBAR、`0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` 解锁、`Form 0x0081` 入口及 `$SPF` 同步、`800×600` 对齐、四重默认同步、`894` 字形 `SimSun 16px` / `0` 缺字、`SnowModBrandDxe` 与 `SnowModGopLogoDxe`）。

* **2026-12-28（全仓 104 块主板统一解锁 BIOS 电流墙菜单 `Form 0x03A3`）**：原地解除 `Platform (ABBCE13D)` 中 `Form 0x03A0` → `Form 0x03A3`（`配置 PP0_CURT_CFG_CTRL_MSR` / `MSR 0x601`）的 `SuppressIf TRUE (0x46 02 → 0x47 02)` 隐藏门控（零偏移，`$SPF` 零改动；3 块原已解锁 + 101 块本次新解锁，覆盖全部 212 个变体 / 412 个镜像文件）；针对 `ASRock-X99-Extreme3` `FV @ 0x290000` 尾部裸 `_FIT_` 表新增原地空闲区替换 / 等长 `PAD (0xF0)` + 末尾追加及 `assert_fit_intact()` 强校验。菜单路径：`Intel 平台设置 → 高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR`（驱动侧钳位 `<= 2040` / `255 A` 防 POST `92`，拉高时请紧盯 VRM 供电散热且勿关 `FIVR 故障保护`）。已在 BIOS 内需要直调电流墙的玩家可按需重刷，其余稳定用户无需重刷。

* **2026-12-27（新增技嘉 `GA-X99-UD4 (rev. 1.0)` 编程器专用定制版，全仓扩至 104 款 / 15 品牌）**：新增 [技嘉 GA-X99-UD4 (rev. 1.0)](Gigabyte-GA-X99-UD4-V1.0/README.md)（`$FID = 8A07AG07`，BIOS `F22`，14 MB 非标准 BIOS 布局 + DualBIOS，仅限 SPI 编程器整片 16 MB 刷写；保留原厂 UI/Logo、M.I.T. 超频菜单与干净 `PpmInitialize`，移除 `0x306F2` + `A134C001 v5.5` + `ReBarDxe` + `ReBarState.exe` + `SnowModBrandDxe v5.5`，解锁 `Page Policy`/`Memory Training`，甜点预设版三处默认同步）。
* **2026-12-27（新增科脑 `X99-Turbo V1.31`，全仓扩至 103 款 / 14 品牌）**：新增 [科脑 X99-Turbo V1.31](Koenao-X99-Turbo-V1.31/README.md)（Discussion #74，`$FID = X99H8816`，`2023-02-24`，8 系拆机桥 `ME 9.1.30.1008`，`IT8772E`，移除旧版 `Ser8989_DXETurboHack`，重建纯净 `FV[0]`，`A134C001 v5.5` + `A134S3Pei v5.5` + `PpmInitialize` 3 点补丁 + 同源移植原生 `PciBus` ReBAR 联动 `Above 4G` + `640×480 → 800×600` + `895` 字形 `SimSun 16px` / `0` 缺字；产出 `TB131ZH` 与 `TB131ZH_DEF`）。
* **2026-12-26（新增华南金牌 `X99-4MF V1.0`，全仓扩至 102 款 / 14 品牌）**：新增 [华南金牌 X99-4MF V1.0](Huananzhi-X99-4MF/README.md)（`$FID=X94MF005`，DDR4，桌面 8 系南桥 / ME `9.1.30.1008`，`NCT5532D`，原生 ReBAR，`SnowMod-X99BIOS v5.5` + 四重默认同步（含 LZMA `9221315B` 与 `CSM/ReBAR` 显式 `0x5B`）+ 双语 `SimSun 16px` 925 字形 0 缺字，产出 `X94MFZH` 与 `X94MFZH_DEF`）；同步复核 `X9AD3010.bin` 与已有 [Huananzhi-X99-AD3-V3.0](Huananzhi-X99-AD3-V3.0/README.md) 原厂备份逐字节一致。
* **2026-12-24（社区实测）**：QQ 群友反馈 [昂迅 X99-P8D3](Angxun-X99-P8D3/README.md) 刷后正常点亮，未注明 PCB 版本和所刷镜像。[劲鲨 X99 V1.0](Jingsha-X99-V1.0/README.md)（`KLX99018`）甜点预设版已点亮，全核 3.3 GHz，GPU-Z 显示 ReBAR 已启用，详见 [Discussion #70](https://github.com/snow930/SnowMod-X99BIOS/discussions/70)。
* **2026-12-24（社区实测同步：精粤 `X99 TITANIUM D4 大板 V1.21 / V1.01`）**：[精粤 X99 TITANIUM D4 大板 V1.21 / V1.01](Jingyue-X99-TITANIUM-D4-V1.21/README.md) 新增 QQ 群友 **亚** 实机打卡（`E5-2696 v4` + 32 GB DDR4 4×8 GB 2400 MHz + `AMD Radeon RX 580 2048SP`，GPT，`SnowMod-TID4-v5.1` 更新成功并正常进系统）。本次仅更新验证记录，不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-24（新增精粤 `X99M-G D3/ARGB V2.2`，全仓扩至 101 款 / 14 品牌）**：新增 [精粤 X99M-G D3/ARGB V2.2](Jingyue-X99M-G-D3-ARGB-V2.2/README.md)（`$FID=X9MG3006`，DDR3，`NCT5532D`，原生 ReBAR，采用官方包内“原版BIOS”制作，`SnowMod-X99BIOS v5.5` + 四重默认同步 + 双语 `SimSun 16px` 0 缺字，产出 `MG3V2ZH` 与 `MG3V2ZH_DEF`）。
* **2026-12-24（新增精粤 `X99 GAMING8 D3`，全仓扩至 99 款 / 14 品牌）**：新增 [精粤 X99 GAMING8 D3](Jingyue-X99-GAMING8-D3/README.md)（`$FID = KLX99107`，`2019-08-28`，DDR3，桌面 8 系南桥 / ME `9.1.37.1002`，`NCT5532D`；移除 `0x306F2` + `A134C001 v5.5` + `PpmInitialize` `sigB` 3 点补丁 + 同源移植 `KLX99109` 原生 ReBAR `PciBus` + 扩容 `.rsrc` 插入 `Form 0x0081` 同步 `$SPF` + `SimSun 16px` `903` 字形 / `0` 缺字）。
* **2026-12-24（新增华擎 `X99 Extreme3` 编程器专用定制版，全仓扩至 98 款 / 14 品牌）**：按 Discussion #72 诉求新增 [华擎 X99 Extreme3](ASRock-X99-Extreme3/README.md)（`$FID = A1219`，BIOS `3.70`，14 MB 非标准 BIOS 布局，仅限编程器整片 16 MB 刷写；保留原厂 UI 与 Logo，移除 `0x306F2` + `A134C001 v5.5` + 华擎专属 `PpmInitialize` 3 点补丁 + `ReBarDxe` + `ReBarState.exe`）。
* **2026-12-23（新增科脑 `ZX-DU99D4 V1.41` 双路大板，全仓扩至 97 款）**：新增 [科脑 ZX-DU99D4 V1.41](Koenao-ZX-DU99D4-V1.41/README.md)（`$FID = DU994400`，双路 DDR4，C612 / `SPS 3.1.3.38`，原厂原生 ReBAR，`Du99MpAll v5`，`900` 字形 / `0` 缺字）。
* **2026-12-23（修复 `X99-P3` DDR3 防呆 + 新增 `X99-P3 V1.6` & `V9.01`，全仓扩至 96 款）**：修正 [昂迅 X99-P3 V5.23](Angxun-X99-P3-V5.23/README.md) 刷写脚本中误标 `DDR4` 的防呆字段并补充跨南桥混刷拦截；新增 [昂迅 X99-P3 V1.6](Angxun-X99-P3-V1.6/README.md)（`$FID = X99P3010`，桌面 8 系南桥 / ME 9.1，`2026-03-11`，`899` 字形）与 [昂迅 X99-P3 V9.01](Angxun-X99-P3-V9.01/README.md)（`$FID = X99P3002`，桌面 8 系南桥 / ME 9.1，`2025-11-19`，`896` 字形），均基于 `v5.5` 全套改造并通过 `x99_rom_inspect` / `x99_bios_localize` / `audit-ffs` 全项校验，三版严格互链防混刷。
* **2026-12-23（新增 `TG-X99G581`、`Angxun-X99-QD3-V2.0`、`EVGA-X99-FTW-K`，全仓扩至 94 款）**：新增 [TG-X99G581](TG-X99G581/README.md)（Discussion #71，`@cqwoo`，`$FID = X99H8816`，移植精粤 X99M-H D3 原生 ReBAR，`v5.5`）、[昂迅 X99-QD3 V2.0](Angxun-X99-QD3-V2.0/README.md)（官方 `2026-10-13`，`$FID = X9QD3003`，C612 / SPS `3.1.3.72`，原厂原生 ReBAR，`v5.5`）与 [EVGA X99 FTW K (`151-BE-E097`)](EVGA-X99-FTW-K/README.md)（官方 BIOS `2.08`，`$FID = 1ASUX208`，EVGA 定制 3 点 `PpmInitialize` 补丁，保留原厂 `PciBus`，无 `$SPF`，`v5.5`）。三款均完成 `dsh` 并行精译与只读终审，全仓主板达 94 款 / 13 品牌。
* **2026-12-23（社区实测同步：B 站评论区新增 5 条实机打卡，4 款主板）**：[精粤 X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README.md) 新增 2 条成功反馈（[你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952) 12-22 07:39「昨天刷了成功点亮」，此前反馈没找到超频总开关；[三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185) 12-23 16:44「可以，现在一切正常，功耗正常显示」）；[昂迅 X99-XD3](Angxun-X99-XD3/README.md)（[诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016) 12-22 21:35「昂讯xd3已成功」，23:59 后续追问电压偏高与 AVX2 掉频问题）；[华南金牌 X99-TF V3.0](Huananzhi-X99-TF-V3.0/README.md)（[脑容量](https://www.bilibili.com/video/BV1bi1RzKEr2#reply327849167456) 12-23 09:06「2696v4 调整后 可以了，睿频正常了」）；[科脑 / 巨械师 X99Z V102](Koenao-X99Z-V102/README.md)（[黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001) 12-23 19:02「已刷上可用」）。本次仅更新验证状态，不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-23（全仓 91 块主板统一升级 `SnowMod-X99BIOS v5.5` & 社区实测同步）**：全仓 **91 块主板**（共 **186 份 `_8M.bin`，其中 178 份配对 16 MB `.ROM`**，4 块纯 8MB BIOS 区域板除外，含甜点预设版与 `_DEF` 伴随版）已全部统一升级至 **`SnowMod-X99BIOS v5.5`**（`A134C001 v5.5` + `A134S3Pei v5.5` + 双路 `X99MpAll v5.5` + `SnowModBrandDxe v5.5`，`12/23/2026`）：修复国产非 CRB X99 主板跳过原厂 `OcInit` 的缺陷（`ocBins == 7` 直接接管 `MSR 0x150` 超倍频/固定电压/`[+]`/`[-]` 偏移，统一 `0x50`/80x 边界，`Core Max OC Ratio = 0` 时保留出厂/分核 `XE 倍频限制`），增加 `MSR 0x601 <= 2040`（255 A）电流上限钳位并在双路 `X99MpAll` 同步镜像至 Socket 1，新增 `SmOcSnap` 56 B 运行态快照（配套 `tools/鸡血超频检测.bat`），并将全部甜点预设版同步至 v5.5 默认值（`C0/C1`、`1.2x/1.4x TDP + 56s Tau`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`；`_DEF` 保持原厂默认）。[华南金牌 X99-AD4 V2.3](Huananzhi-X99-AD4-V2.3/README.md) 晋级 `✅ 社区已实测`（感谢 QQ 群友 **陈 2698bv3-昂讯xd4** 实机测试并协助定位 `E5-1650 v3` 问题），同时感谢 QQ 群友 **精粤X99 GAMING D4/ARGB E5 1650V3** 在 [精粤 X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README.md) 上协助完成 **`E5-1650 v3` 不锁倍频超倍频**测试！

* **2026-12-22（社区实测同步：华南金牌 X99-TF V7.0 & 开机 Logo 修复）**：[华南金牌 X99-TF V7.0](Huananzhi-X99-TF-V7.0/README.md) 晋级 `✅ 社区已实测`（感谢抡锤者论坛网友 [Pitt](https://lcz.me/topic/3799/16) 上机实测并协助排查验证开机 Logo 问题）。配合提交 `3a126c6` 移除 `TF-V7.0` 嵌套 `05CA020B` 原厂 Logo，并同步替换全仓 21 块主板的原厂静态 Logo；仅希望同步更新开机 Logo 显示的玩家可按需重刷。
* **2026-12-22（社区实测同步：火神革命 X99-YF3 & 全仓微码旁路建议调整）**：[火神革命 X99-YF3](HSGM-X99-YF3/README.md) 晋级 `✅ 社区已实测`（感谢 QQ 群友 **小手不要抖** 实机验证：`E5-2696 v3` 12 核 24 线程全核 `3.7 GHz` 稳定鸡血、`1N` 命令时序生效，并对比新旧 BIOS 实测发现开启 `微码开关工具.bat` 微码旁路会使内存延迟由约 `71–71.9 ns` 升至 `83 ns`）。据此同步将全仓文档、脚本与诊断工具建议统一调整为：**刷入后先观察鸡血是否已生效，已生效则无需运行微码开关；仅未生效时再运行旁路**。本次不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-22（全仓隐藏菜单彻底清零 + 7 块主板升级 `v5.4`）**：全仓复扫 91 块主板，定位并修复 20 块主板的遗留锁定菜单（`0x03F0` / `0x007D` / `0x007E` / `0x0381`）或缺失的 `Form 0x0081` 内存时序电压入口；同步将其中 7 块未升级主板升级至 `SnowMod-X99BIOS v5.4`（`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`），全仓复扫 0 锁定、0 缺失。
* **2026-12-22（华南金牌 `X99-TF V3.0` 升级 `v5.4` 并统一命名）**：将本机基线主板由 `V3R`（`Huananzhi-X99-TF-V3.0-ReBAR-Native`）统一命名为 [`Huananzhi-X99-TF-V3.0`](Huananzhi-X99-TF-V3.0/README.md)（`TFZH_V30.ROM` / `TFZH_V30_8M.bin`），并升级至 `SnowMod-X99BIOS v5.4`（支持 XE OC 放行、`MSR 0x601` 电流直控、解除 `-110 mV` 人为负压上限，完整保留原生 ReBAR）。
* **2026-12-22（7 块 `FormId: 0x3F0` 已解锁主板升级 `v5.4`）**：将 `Angxun-X99-2D3-V1.0`、`Huananzhi-X99-CH8-V3.0`、`Huananzhi-X99-TF-V7.0`、`Jingyue-X99-9D3`、`Jingyue-X99-GAMING9`、`Jingyue-X99-TITANIUM-D3-V1.21`、`Koenao-X99Z-V102` 统一升级至 `SnowMod-X99BIOS v5.4`。
* **2026-12-22（修复 11 块主板隐藏「超频功能总开关」`FormId: 0x3F0` + `MGD4A` 升级 `v5.4`）**：解除 11 块主板 `Platform Setup` 中 `OverClocking Feature`（`FormId: 0x3F0`）的原厂隐藏条件，并同步将 [`Jingyue-X99M-GAMING-D4-ARGB`](Jingyue-X99M-GAMING-D4-ARGB/README.md) 升级至 `v5.4`。
* **2026-12-22（新增 `Koenao-X99E3-V1.4` 与 `Koenao-X99-KLX99115`，全仓扩至 91 款）**：新增 [科脑 X99E3 V1.4](Koenao-X99E3-V1.4/README.md)（`$FID = X99P3003`，`v5.4`）与 [科脑 X99-KLX99115](Koenao-X99-KLX99115/README.md)（`$FID = KLX99115`，FIT 修复），全仓主板达 91 款。
* **2026-12-22（火神革命 `CF4 / PF4 / PF7 / YF3` 统一升级 `v5.4` 并修复原厂 `3N` 命令时序硬编码）**：通过 `UncoreInitPeim` 方案 B 补丁解除 4 块主板原厂硬编码 `3N` 命令时序（`Auto` 回退 `3N`，手动 `1N / 2N / 3N` 真正生效），并统一升级至 `SnowMod-X99BIOS v5.4`。
* **2026-12-21（社区实测同步：科脑/巨械师 X99Z V102、昂迅 X99-DS3 V4.0、精粤 X99M-G D4/ARGB V2.3）**：[科脑 / 巨械师 X99Z V102](Koenao-X99Z-V102/README.md)、[昂迅 X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README.md)、[精粤 X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README.md) 晋级 `✅ 社区已实测`（B 站视频 [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) 评论区：[EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) 已经刷上了，目前没问题（前一天曾反馈 `_DEF` 缺 ReBAR 选项，更新后已通过）；[DPP8425](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323820049297) 成功了，负压 100 稳稳的；[三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) 成功吃上（仅功耗读数偏低），22:38 更正实际主板为精粤 X99M-G D4/ARGB（官网 id/302））；本次仅更新验证状态，不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-21（社区实测同步：精粤 X99M GAMING D4/ARGB V3.1）**：[精粤 X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README.md) 晋级 `✅ 社区已实测`（GitHub 玩家 [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) 实测打卡：`E5-2690 v3` + 2×8GB DDR4-2400（DIMM_B1 / D1）+ Intel Arc A770，Windows 11 26200 UEFI，甜点预设版点亮，满载全核 3.5GHz（% Processor Performance 134.6%），GPU-Z Resizable BAR 已启用；另反馈刷后 RAPL 功耗读数异常、PawnIO 读 MSR 报 `0xC0000096`）；本次仅更新验证状态，不涉及 BIOS 镜像改动，已刷机用户无需重刷。
* **2026-12-21（新增 `HSGM-X99-CF4`、`Jingyue-X99M-G-D4-ARGB-V2.3`、`HSGM-X99-PF4`、`Jingyue-X99-GAMING9`，同步升级 `Yingjie-ZX-X99D3M-V2.1`）**：新增 [火神革命 X99-CF4](HSGM-X99-CF4/README.md)、[精粤 X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README.md)、[火神革命 X99-PF4](HSGM-X99-PF4/README.md) 与 [精粤 X99 GAMING9 大板 V2.0](Jingyue-X99-GAMING9/README.md)，并同步将 [英杰 ZX-X99D3M V2.1](Yingjie-ZX-X99D3M-V2.1/README.md) 升级至干净原厂 `9D3MR202` ME 底包。

> 👉 [查看完整更新记录（CHANGELOG.md）](CHANGELOG.md) ｜ [官网更新公告 ↗](https://snow930.github.io/changelog/) ｜ [全仓收敛审计基线](docs/CONVERGENCE_MATRIX.md)

---

<a id="naming-conventions"></a>

### 🏷️ 文件命名与版本说明

全仓共 117 款主板（其中 116 款采用 **SnowMod v5.6** 核心，1 款技嘉 M.I.T. 专板保持 `v5.5`），文件名中的数字仅用于区分固件批次或主板硬件版本，**并非主板厂商原厂版本号**：

| 类别 | 说明 |
| :--- | :--- |
| **双固件文件** | `*.ROM`（16MB 完整镜像，适合编程器整片写入）与 `*_8M.bin`（8MB 纯 BIOS 区，**日常 Windows 刷写首选**，不动原厂 ME/MAC；6 款纯 8MB 板仅提供 8MB 镜像） |
| **甜点预设版** | 常规文件名（如 `TFZH_V30_8M.bin`），开箱默认开启鸡血、轻度降压（`-30/-20 mV`）、`56s` 功耗墙、关 CSM、原生 ReBAR 与 `C0/C1`，**仅限已确认 GPT 系统盘 + 支持 UEFI/GOP 且兼容 Above 4G/ReBAR 的显卡** |
| **兼容默认版（`_DEF`）** | 带 `_DEF` 后缀（如 `TFZH_V30_DEF_8M.bin`），**保留全部魔改功能**，仅恢复原厂默认设置（开 CSM、关 4G/ReBAR、`0 mV`）；**MBR 系统盘必选！** 老显卡（如 R9 390 等）/ 矿卡 / 无 GOP 亮机卡 / 不确定分区表或兼容性时必选 |
| **刷写工具与套件** | 每款对应 `*-flash-kit.zip`，优先用内附 `一键刷写BIOS.bat` 或图形化 **[SnowMod 助手（Beta）](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)**；另附 `兼容性体检.bat`、`运行态诊断.bat`、`鸡血超频检测.bat`、`微码开关工具.bat`、`性能模式切换.bat` 与 `分线程测试.bat` |
| **ReBAR 方案** | **原生（免工具）** 开箱自动生效且清 CMOS 不失效；极少数早期老底板为 **ReBarDxe + 工具**，清 CMOS 后需重跑 `ReBarState.exe` |
| **原厂参考底包（`原厂底包/`）** | 各主板目录内 `原厂底包/` 保存了魔改所基于的原厂/参考底包，仅供校验比对或编程器参考，**不等于本机备份**（刷写脚本生成在本机的备份位于 `本机备份/`） |

---

<a id="supported-boards"></a>

> **版本命名说明：** ⚡ **甜点预设版**（文件名不带 `_DEF`，采用预先配置的参数）；🛡️ **兼容默认版（DEF）**（带 `_DEF`，恢复兼容性默认设置，仍是 SnowMod 魔改 BIOS，而非原厂未修改 BIOS）。不确定 GOP、引导方式或供电散热时优先选兼容默认版。原固件文件名、下载地址及 SHA-256 不变；按各板固件容量与刷写说明操作。

### 📋 支持主板一览（共 17 品牌 / 117 款主板）

#### 华南金牌 (Huananzhi)（27）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Huananzhi-X99-TF-V3.0/README.md"><strong>X99-TF V3.0</strong>（⭐ 实测 V3.0 / V1.1 · V1.0 / V2.0 核对原厂 <code>$FID</code> · 禁刷 V6.0 / V7.0）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 已实机验证</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/X99-TF-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v3-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-8M-T-V1.3/README.md"><strong>X99-8M-T V1.3</strong>（<code>X98MT005</code> · 2022-12-01 DDR3 · 同源移植 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8M-T-V1.3/Huananzhi-X99-8M-T-V1.3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-8m-t-v1-3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V6.0/README.md"><strong>X99-TF V6.0</strong>（<code>HN368001</code> · 2026-04-17 · 原生 ReBAR · 华南 X99-TF V1/V2/V3 与 V6.0 硬件设计不同，严禁互刷）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v6-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README.md"><strong>X99-T8 GAMING V2.0</strong>（老款初版 · <code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README.md"><strong>X99-AD3</strong>（10相供电 V1/V2 通用 / V4.4 · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README.md"><strong>X99-AD3 V3.0</strong>（6相供电 · <code>X9AD3010</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3-v3-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD4-V2.0/README.md"><strong>X99-AD4 V2.0 / V2.2</strong>（DDR4 · C612 <code>SPS 3.1.3.72</code> · <code>X9AD4008</code> · 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-AD4-V2.0/Huananzhi-X99-AD4-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad4-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD4-V2.3/README.md"><strong>X99-AD4 V2.3</strong>（DDR4 · C612 <code>SPS 3.1.3.72</code> · <code>X9AD4010</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad4-v2-3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README.md"><strong>X99-BD3</strong>（<code>V1.35</code> / <code>X9BD3011</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-bd3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD4-V1.35/README.md"><strong>X99-BD4 V1.35</strong>（<code>X9BD4006</code> · DDR4）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD4-V1.35/Huananzhi-X99-BD4-V1.35-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CH8-V3.0/README.md"><strong>X99-CH8 V3.0</strong>（<code>G3X99018</code> · DDR4 · AST2300/2400）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CH8-V3.0/Huananzhi-X99-CH8-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD3/README.md"><strong>X99-QD3 V1.0</strong>（<code>H81X9903</code> · DDR3 · 移植 ReBAR · v5.6）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD3/X99-QD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4-V1.0/README.md"><strong>X99-QD4 V1.0</strong>（<code>H81X9903</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-qd4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4-V3.0/README.md"><strong>X99-QD4 V3.0</strong>（<code>H81X9903</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V3.0/X99-QD4-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README.md"><strong>X99-F8 V5.0</strong>（<code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8-v5-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-V2.0/README.md"><strong>X99-F8D V2.0 双路</strong>（<code>F8DV27 / X9F8D006</code> · 双路同步 + 移植 <code>F8DV311</code> 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.3/README.md"><strong>X99-F8D PLUS V1.3 双路</strong>（<code>X9F8P009</code> · 2023-12-12 · 双路同步 + 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README.md"><strong>X99-CD4 GAMING V1.0</strong>（<code>X9CD4002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd4-gaming/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD3-GAMING/README.md"><strong>X99-CD3 GAMING V1.0</strong>（<code>X9CDG002</code> · DDR3 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-CD3-GAMING/Huananzhi-X99-CD3-GAMING-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd3-gaming/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-4MT-PLUS-V1.0/README.md"><strong>X99-4MT PLUS V1.0</strong>（<code>X94TP001</code> · C612 服务器南桥）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94TP/Huananzhi-X99-4MT-PLUS-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-4mt-plus-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-4MF/README.md"><strong>X99-4MF V1.0</strong>（<code>X94MF005</code> · DDR4 · 桌面 8 系南桥）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94MF/Huananzhi-X99-4MF-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-4mf/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V1.0/README.md"><strong>X99-TF V1.0</strong>（<code>G3X99016</code> · 2021-10-01 · 移植原生 ReBAR + 修复 <code>FIT</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.2/README.md"><strong>X99-F8D PLUS V1.2 双路</strong>（<code>X9F8P003</code> · DDR4 · <code>F8dp12MpAll</code> + 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/F8DPV12/Huananzhi-X99-F8D-PLUS-V1.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8D-V2.4/README.md"><strong>X99-T8D V2.4 双路</strong>（<code>X9T8D003</code> · DDR3 · <code>T8d24MpAll</code> + 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8DV24/Huananzhi-X99-T8D-V2.4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8d-v2-4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V7.0/README.md"><strong>X99-T8 V7.0</strong>（<code>HN368206</code> · DDR3 · 官方底包 · 含纯英文版 <code>T8V70EN</code> · v5.6）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v7-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V7.0/README.md"><strong>X99-TF V7.0</strong>（<code>HN368206</code> · 2026-09-11）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 精粤 (Jingyue)（24）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README.md"><strong>X99M-PLUS D4 V4.1</strong>（<code>X9MP2009</code> · 同源移植 ReBAR · 兼容 <code>X99M PRO D3</code> / <code>2022-06-15</code> 批次 D3 V4.1/V4.2）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v4-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v5-x/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong>（<code>X9MP2004</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong>（<code>X9MP2009</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README.md"><strong>X99-8D3 / 2.5G</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d3-2-5g/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong>（D4 兼容）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-ti-d3-plus-ti-d4-plus/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TITANIUM-D4-V1.21/README.md"><strong>X99 TITANIUM D4 大板 V1.21 / V1.01</strong>（<code>X99H8816</code> · 2023-12-06 原生 ReBAR 底包）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-titanium-d4-v1-21/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-9D3/README.md"><strong>X99-9D3 V1.0</strong>（<code>X99D3003</code> · DDR3 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-9D3/Jingyue-X99-9D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TITANIUM-D3-V1.21/README.md"><strong>X99 TITANIUM D3 大板 V1.21</strong>（<code>X99H8816</code> · DDR3）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3/README.md"><strong>X99M GAMING D3 V1.0</strong>（<code>X9MPS004</code> · DDR3 · C612 SPS · <code>v5.6</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-GAMING-D3/Jingyue-X99M-GAMING-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d3-argb/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4-ARGB/README.md"><strong>X99M GAMING D4/ARGB V3.1</strong>（<code>X9MPA005</code> · DDR4 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README.md"><strong>X99M GAMING D4</strong>（<code>X9MPA002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README.md"><strong>X99M-H D3</strong>（<code>X99H8816</code> · 重定位原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-h-d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V5.1/README.md"><strong>X99M-PLUS D3 V5.1</strong>（<code>X9MP2014</code> · DDR3 独立包 · 无 S3）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3V5/Jingyue-X99M-PLUS-D3-V5.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v5-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-ARGB/README.md"><strong>X99M-PLUS D3 ARGB</strong>（<code>X9MP2016</code> · DDR3 · <code>V5.31</code> · 无 S3）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3A/Jingyue-X99M-PLUS-D3-ARGB-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-argb/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-V1.0/README.md"><strong>X99M-PLUS V1.0</strong>（<code>X9MPS002</code> · C612 服务器南桥）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPV10/Jingyue-X99M-PLUS-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99I-SERVER/README.md"><strong>X99I-SERVER</strong>（<code>X990A006</code> · 8系桥 · 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99I-SERVER/Jingyue-X99I-SERVER-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99i-server/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-D-D3/README.md"><strong>X99M-D D3 V1.0</strong>（<code>X99VG002</code> · DDR3 · 8系桥）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingyue-X99M-D-D3/Jingyue-X99M-D-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-d-d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-GAMING9/README.md"><strong>X99 GAMING9 大板 V2.0</strong>（<code>X9GM9001</code> · DDR3/DDR4 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-GAMING9/Jingyue-X99-GAMING9-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-GAMING8-D3/README.md"><strong>X99 GAMING8 D3</strong>（<code>KLX99107</code> · DDR3 · 8系桥 ME 9.1）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-GAMING8-D3/Jingyue-X99-GAMING8-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-G-D3-ARGB-V2.2/README.md"><strong>X99M-G D3/ARGB V2.2</strong>（<code>X9MG3006</code> · DDR3 · <code>NCT5532D</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-G-D3-ARGB-V2.2/Jingyue-X99M-G-D3-ARGB-V2.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-G-D4-ARGB-V2.3/README.md"><strong>X99M-G D4/ARGB V2.3</strong>（<code>X99MG007</code> · DDR4 · <code>NCT5532D</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-G-D4-ARGB-V2.3/Jingyue-X99M-G-D4-ARGB-V2.3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D4-2.5G-V1.41/README.md"><strong>X99-8D4/2.5G 双路大板 V1.41</strong>（<code>J9984402</code> · 双路 DDR4 · <code>Jy8d4MpAll</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JY8D4/Jingyue-X99-8D4-2.5G-V1.41-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d4-2-5g-v1-41/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 昂迅 (Angxun)（16）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Angxun-X99-XD3/README.md"><strong>X99-XD3 V2.11 / V2.2</strong>（<code>X9XD3003</code> / <code>X9XD3004</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-XD4/README.md"><strong>X99-XD4 V2.0</strong>（<code>X9XD4001</code> · 2025-01-04 · 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-XD4-V2.12/README.md"><strong>X99-XD4 V2.12</strong>（<code>X9XD4006</code> · 2026-06-05 · DDR4 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-XD4-V2.12/Angxun-X99-XD4-V2.12-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd4-v2-12/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3/README.md"><strong>X99-2D3</strong>（V1.02 · <code>X92D3006</code> · DDR3 · 双路 C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-2d3-v1-02/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.0/README.md"><strong>X99-2D3 V1.0</strong>（早期 · <code>X92D3002</code> · DDR3 · 双路 C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README.md"><strong>X99-DD31 V1.1</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd31-v1-1/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README.md"><strong>X99-DD41 V1.0</strong>（双路主板 / <code>X9D41005</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd41-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README.md"><strong>X99-P8D3</strong>（<code>V2.2</code> / <code>XP8D3005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测（仅确认点亮）</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p8d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V5.23/README.md"><strong>X99-P3 V5.23</strong>（<code>X99P3005</code>，DDR3 / 仅 C612/SPS，禁 V1.x/V9.x 桌面桥）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V1.6/README.md"><strong>X99-P3 V1.6</strong>（<code>X99P3010</code>，DDR3 / 桌面 8 系桥 ME 9.1，禁 V5.23/V9.x）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3-V9.01/README.md"><strong>X99-P3 V9.01</strong>（<code>X99P3002</code>，DDR3 / 桌面 8 系桥 ME 9.1，禁 V5.23/V1.x）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/X99-P3-V9.01-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README.md"><strong>X99M-DM3 V3.2</strong>（<code>X9DM3008</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99m-dm3-v3-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-A3-V1.2/README.md"><strong>X99-A3 V1.2</strong>（<code>X99A3004</code> · 2024-03-14 · 原厂原生 ReBAR + <code>0x03F0</code> 双门防灰显）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-a3-v1-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS4-V1.6/README.md"><strong>X99-DS4 V1.6</strong>（<code>X9DS4006</code> · DDR4）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS4/Angxun-X99-DS4-V1.6-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds4-v1-6/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS3-V4.0/README.md"><strong>X99-DS3 V4.0</strong>（<code>X9DS3009</code> · 2026-06-30 · DDR3）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS3/Angxun-X99-DS3-V4.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds3-v4-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-QD3-V2.0/README.md"><strong>X99-QD3 V2.0</strong>（<code>X9QD3003</code> · 2026-10-13 · DDR3 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-QD3-V2.0/Angxun-X99-QD3-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-qd3-v2-0/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 科脑 (KOENAO)（20）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Koenao-X99-Turbo-V1.31/README.md"><strong>X99-Turbo V1.31</strong>（<code>X99H8816</code> · <code>ME 9.1.30</code> · <code>IT8772E</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TB131/Koenao-X99-Turbo-V1.31-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-turbo-v1-31/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D4M4-V1.11/README.md"><strong>ZX-X99D4M4 V1.11</strong>（<code>X99M4003</code> · <code>ME 9.1.37</code> · <code>NCT5532D</code> · <code>v5.6</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99D4M4/README.md"><strong>X99D4M4</strong>（<code>ZX-X99D4M4 V1.13</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99d4m4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V1.23/README.md"><strong>X99-EV3 V1.23</strong>（<code>ZX-99EV3 V1.23</code> · 实机 <code>X99-TF / GHX99014</code> 通刷底包 · ReBarDxe）</a></td>
      <td>ReBarDxe + 工具</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v1-23/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README.md"><strong>X99-EV3</strong>（<code>ZX-99EV3 V1.51</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V2.0/README.md"><strong>X99-EV3 V2.0</strong>（<code>ZX-99EV3 V2.0 / 99EV3408</code> · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README.md"><strong>X99-D3M4</strong>（<code>X99M4005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-d3m4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0/README.md"><strong>ZX-X99D3 V2.0</strong>（<code>JX9D3205</code> · 2026-09-17 公包 · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0-X99D3201/README.md"><strong>ZX-X99D3 V2.0 (X99D3201)</strong>（2025-10-13 原厂版 · 原厂原生 ReBAR + <code>0x0081</code> 时序菜单）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0-x99d3201/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.5/README.md"><strong>ZX-X99D3 V1.5</strong>（<code>KLX99117</code> · 仅 8MB BIOS 区 · 原厂原生 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V1.5/Koenao-ZX-X99D3-V1.5-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-5/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-KLX99114/README.md"><strong>ZX99 V1.31 (ZX99_V1.31)</strong>（<code>KLX99114</code> · DDR3 · C610/X99 · 8MB 纯 BIOS · 原生 ReBAR + <code>0x0081</code> · <code>v5.6</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99114/Koenao-X99-KLX99114-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-KLX99115/README.md"><strong>X99 (KLX99115)</strong>（<code>KLX99115</code> · 16MB · 科脑系未知丝印 · 原生 ReBAR + <code>0x0081</code> + FIT 修复）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99115/Koenao-X99-KLX99115-flash-kit.zip">刷写套件</a></td>
      <td>—</td>
    </tr>
    <tr>
      <td><a href="Koenao-X99E3-V1.4/README.md"><strong>X99E3 V1.4 / X99E V1.3</strong>（<code>X99P3003</code> · DDR3 · 16MB · 同底包通用 · 原生 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99E3-V1.4/Koenao-X99E3-V1.4-flash-kit.zip">刷写套件</a></td>
      <td>—</td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-DU99D4-V1.41/README.md"><strong>ZX-DU99D4 V1.41</strong>（<code>DU994400</code> · 双路 DDR4 · C612 SPS · 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-DU99D4-V1.41/Koenao-ZX-DU99D4-V1.41-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3T-V1.01/README.md"><strong>ZX-X99D3T V1.01</strong>（<code>X993T001</code> · DDR3 · 移植原生 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3T101/Koenao-ZX-X99D3T-V1.01-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3t-v1-01/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.2/README.md"><strong>ZX-X99D3 V1.2</strong>（<code>KLX99109</code> · 仅 8MB BIOS 区 · 移植原生 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3V12/Koenao-ZX-X99D3-V1.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99Z-V102/README.md"><strong>X99Z V102</strong>（<code>C612RD23</code> · 科脑/巨械师 <code>MACHINIST</code> · <code>ME 9.1.37</code> · 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99Z-V102/Koenao-X99Z-V102-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/58">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99Z-V102-C612RD25/README.md"><strong>X99Z V102 (C612RD25)</strong>（<code>2023-07-14</code> · <code>ME 9.1.37</code> · 移植原生 ReBAR · 禁混刷 <code>RD24R</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99Z-V102-C612RD25/Koenao-X99Z-V102-C612RD25-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99z-v102-c612rd25/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-D3M-V1.2/README.md"><strong>ZX-D3M V1.2</strong>（<code>99D3M005</code> · DDR3 · 8系桥 · 实测与 <code>V1.21</code> 8M 通刷）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-D3M-V1.2/Koenao-ZX-D3M-V1.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-d3m-v1-2/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3M-V1.21/README.md"><strong>ZX-X99D3M V1.21</strong>（<code>99D3M006</code> · DDR3 · 仅8M · 实测与 <code>V1.2</code> 通刷）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3M-V1.21/Koenao-ZX-X99D3M-V1.21-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3m-v1-21/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 劲鲨 (JINGSHA)（4）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingsha-X99-8D3/README.md"><strong>X99-8D3</strong>（单路 8 槽 DDR3 / 烈焰战神 <code>X99 V1.0Y</code> / <code>KLX99017</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-8d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README.md"><strong>X99-D8I+ / X99-D8I</strong>（<code>X99-D007</code> · 同底包通用 · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-d8i-plus/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README.md"><strong>X99 V1.0</strong>（<code>KLX99018</code> · 同源移植 ReBAR + <code>Js8d3MpAll</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99SE-D3/README.md"><strong>X99SE_D3 V1.0</strong>（DDR3 / <code>ME 9.1.40</code> / <code>X94TP001</code> · 禁跨刷 4MT PLUS）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99se-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 火神革命 (HSGM)（5）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="HSGM-X99-PF7/README.md"><strong>X99-PF7</strong>（NATIVE 版同源移植 ReBAR）</a></td>
      <td>原生（免工具）/ ReBarDxe 双版</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-pf7/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-YF3/README.md"><strong>X99-YF3</strong>（<code>G3X99911</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-yf3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-PF4/README.md"><strong>X99-PF4</strong>（<code>G3X99911</code> · 解锁 CR 3T + 同源 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-PF4/HSGM-X99-PF4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/68">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-S680/README.md"><strong>X99-S680</strong>（<code>FLX99011</code> · DDR3 · 同源移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSS680/HSGM-X99-S680-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-s680/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-CF4/README.md"><strong>X99-CF4</strong>（<code>G3X99907</code> · DDR4 · 同源移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-CF4/HSGM-X99-CF4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 黑金刚 (KINGBOX)（2）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D4/README.md"><strong>X99 Ultra D4</strong>（<code>X9UD4001</code> · 仅 8MB BIOS 区）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-ultra-d4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D3/README.md"><strong>X99Ultra-D3</strong>（<code>X9UD3001</code> · 仅 8MB BIOS 区，兼容 <code>X99Ultra-V2.0-D3</code>；社区实测可跨刷科脑 <code>ZX-D3M V1.2/V1.21</code> 修复 SYSFAN 调速与 EFI Shell）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 梅捷 (SOYO)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Soyo-X99E-D3/README.md"><strong>SY-X99E-D3</strong>（<code>X9P31003</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/soyo-x99e-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 巨械师 (MACHINIST)（6）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Juxieshi-X99-K9/README.md"><strong>X99-K9 D4</strong>（<code>X9XK9008</code> / <code>V5.2</code> · 修复 FIT 偏移）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 已进 BIOS，功能待测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README.md"><strong>F-X9D-D4</strong>（<code>FX9D1001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-f-x9d-d4/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-K9-D3/README.md"><strong>X99-K9-D3 V1.0</strong>（<code>X9XK9007</code> · C612 · 同源兼容 K9 D4 V5.1）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXK9D3/Juxieshi-X99-K9-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9-d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-V9S/README.md"><strong>X99-V9S</strong>（<code>G796K010</code> · DDR4 · <code>2025-09-05</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXV9S/Juxieshi-X99-V9S-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-v9s/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-V9S-MV872000/README.md"><strong>X99-V9S</strong>（<code>MV872000</code> · DDR4 · <code>2026-07-08</code> · v5.6）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-V9S-MV872000/Juxieshi-X99-V9S-MV872000-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-MR9D-PLUS-V2.1/README.md"><strong>X99-MR9D PLUS V2.1</strong>（<code>X9D48002</code> · ALC897 · 移植原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-MR9D-PLUS-V2.1/Juxieshi-X99-MR9D-PLUS-V2.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-mr9d-plus-v2-1/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 爱国者 (aigo)（4）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Aigo-X99-D3MAX/README.md"><strong>X99-D3MAX</strong>（<code>X9MD3001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99-d3max/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99L-D3/README.md"><strong>X99L D3 V1.0</strong>（<code>AGX99111</code> · DDR3 · 同源移植 ReBAR + <code>0x0081</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99L-D3/Aigo-X99L-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99l-d3/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99M-D4-MAX-V1.0/README.md"><strong>X99M D4 MAX V1.0</strong>（<code>X9MDM001</code> · DDR4 · C612）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99M-D4-MAX-V1.0/Aigo-X99M-D4-MAX-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99m-d4-max-v1-0/#checkin">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99M-D3/README.md"><strong>X99M D3</strong>（<code>A99M4301</code> · DDR3 · <code>ME 9.1.37</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99M-D3/Aigo-X99M-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99m-d3/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 鹰捷 (Yingjie)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Yingjie-ZX-X99D3M-V2.1/README.md"><strong>ZX-X99D3M V2.1</strong>（<code>9D3MR202</code> · 2026-01-29 原生 ReBAR · 严禁与科脑 <code>X99D3201</code> 混刷）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/yingjie-zx-x99d3m-v2-1/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### TG（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="TG-X99G581/README.md"><strong>TG-X99G581 / X99H671 DDR3</strong>（<code>X99H8816</code> · H6.1/H81 · 同底包通用 · 严禁与精粤同 FID 混刷）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TG-X99G581/TG-X99G581-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/tg-x99g581/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### EVGA（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="EVGA-X99-FTW-K/README.md"><strong>X99 FTW K</strong>（<code>151-BE-E097</code> · BIOS 2.08 · 保留原厂 PciBus · 无 <code>$SPF</code>）</a></td>
      <td>原厂保留</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/EVGA-X99-FTW-K/EVGA-X99-FTW-K-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://snow930.github.io/boards/evga-x99-ftw-k/#checkin">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 华擎 / ASRock（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="ASRock-X99-Extreme3/README.md"><strong>X99 Extreme3</strong>（<code>A1219</code> · BIOS 3.70 · 14MB 布局 · 编程器专用 · 保留原厂 UI）</a></td>
      <td>ReBarDxe（工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="ASRock-X99-Extreme3/README.md">说明与下载</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/72">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 技嘉 Gigabyte（1 款）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Gigabyte-GA-X99-UD4-V1.0/README.md"><strong>GA-X99-UD4 (rev. 1.0)</strong>（<code>8A07AG07</code> · BIOS F22 · 14MB 布局 · 编程器专用 · 保留原厂 UI）</a></td>
      <td>ReBarDxe（工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="Gigabyte-GA-X99-UD4-V1.0/README.md">说明与下载</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 超微 Supermicro（1 款）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Supermicro-X10DRi/README.md"><strong>X10DRi</strong>（<code>00728007</code> · 双路 · BIOS 3.4a · 编程器专用 · v5.6）</a></td>
      <td>ReBarDxe（工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="Supermicro-X10DRi/README.md">说明与下载</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### PASN（2 款）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="PASN-X99-I9T-V1.3/README.md"><strong>X99-I9T V1.3</strong>（普通界面 · <code>X9I9T006</code> · 单路 · <code>NCT6792D</code> · v5.6）</a></td>
      <td>ReBarDxe（工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3/PASN-X99-I9T-V1.3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="PASN-X99-I9T-V1.3-GUI/README.md"><strong>X99-I9T V1.3</strong>（GUI 图形界面 · <code>X99104</code> · DDR4 · <code>NCT6792D</code> · v5.6）</a></td>
      <td>ReBarDxe（工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3-GUI/PASN-X99-I9T-V1.3-GUI-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions">打卡反馈</a></td>
    </tr>
  </tbody>
</table>


> **验证状态说明**：`已实机验证` = 作者本人实机刷写验证；`社区已实测` = B站网友 / 群友实机反馈通过；`未实机测试` = 暂无实机反馈。  
> 📢 **诚邀实机打卡**：如果你成功刷入并点亮了列表中标记 `⚠️ 未实机测试`（或任意型号）的固件，欢迎前往 **[待实测主板招募墙](https://snow930.github.io/community/#untested-boards-title)** 或 **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** 提交 CPU / 内存 / 显卡配置与截图（如支持 ReBAR、全核睿频、负压参数等），确认后将点亮标记为 `✅ 社区已实测`！

<details>
<summary>🔍 点击展开：各主板详细基底、微码、镜像直链与调优清单</summary>

**⭐ Huananzhi-X99-TF-V3.0**（`V3.0`）— [`Huananzhi-X99-TF-V3.0/`](Huananzhi-X99-TF-V3.0/README.md)，镜像 `TFZH_V30.ROM` / `TFZH_V30_8M.bin`
- 华南金牌 X99-TF V3.0（`$FID=G3X99916`）仅在 TF V3.0 / V1.1 实测。V1.0 / V2.0 须核对原厂 BIOS 批次与 `$FID`。`G3X99016` 对应[独立 V1.0 版本](Huananzhi-X99-TF-V1.0/README.md)。**严禁刷入 TF V6.0（`HN368001`）和 TF V7.0（`HN368206`）。**
- 下载：[8MB 镜像][V30-8M] · [16MB 镜像][V30-16M] · [完整刷写套件（一键刷写）][V30-KIT]
- 基底：`TFV30JX.bin` + 移植官方 `TFV60` 的 `PciBus`；E5 v4 微码保留 `0x0B000038`
- ReBAR：原生引擎，开机自动生效；`高级 → PCI 子系统设置` 内有独立开关，免 `ReBarState.exe`
- 亮点：完整保留 V3.0 网卡 / NVMe / NCT5532D 风扇温度监控，已升级 **SnowMod v5.5**（`A134C001` v5.5 + `A134S3Pei` v5.5，`ocBins == 7` `MSR 0x150` 接管、`MSR 0x601 <= 2040` 钳位、`SmOcSnap` 56 B 运行态快照、甜点默认 `C0/C1` / `1.2x/1.4x` TDP + `56s Tau` / `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、默认 `[-]` 符号、`PpmInitialize` 3 点防锁、解锁 `Form 0x3C0`/`CPU C State`）并同步 V6.0 PCIe L1/ASPM 与内存稳定性默认项

**Huananzhi-X99-TF-V6.0** — [`Huananzhi-X99-TF-V6.0/`](Huananzhi-X99-TF-V6.0/README.md)，镜像 `TFZH_V60.ROM` / `TFZH_V60_8M.bin`
- 主板：华南金牌 X99-TF V6.0（`$FID = HN368001`，2026-04-17，Intel C612，16 MB SPI Flash；**与 X99-TF V1/V2/V3 硬件设计不同，严禁互刷**）
- 下载：[8MB 镜像][TF60-8M] · [16MB 镜像][TF60-16M] · [完整刷写套件（一键刷写）][TF60-KIT]（✅ 社区已实测）
- 基底：官方 `TFV60.bin`（2026-04-17）；清理 `0x306F2` 并同步 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（`Setup[0x42]` / `Setup[0x43]`，免工具）；甜点预设版另将 `Storage / Video / Other PCI OpROM` 设为 `UEFI`，`_DEF` 版回退 `CSM Enabled` / `Legacy OpROM` / `Above 4G+ReBAR Disabled`
- 亮点：`A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + `MSR 0x610`/PCU CSR `0x0A0040E8/EC` 同步，`PpmInitialize` 保持原厂同 `T8-V6.0`，⚠️ RAPL 覆盖保护待实机验证）+ 隐藏超频/降压与内存菜单解锁 + `SnowMod-X99BIOS` 品牌印记（`SnowModBrandDxe` `SnowMod-TF-V60` + `AMITSE` 顶底栏，原厂 `DAF4BF89` 逐字节保留）+ SimSun 16px 双语菜单（0 缺字）

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md)，镜像 `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V6.0 主板
- 下载：[8MB 镜像][T8-8M] · [16MB 镜像][T8-16M] · [完整刷写套件（一键刷写）][T8-KIT]（✅ 社区已实测）
- 基底：官方 `T8V60.bin`（2026-04-17）；E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：X99-T8 V6.0 专属魔改套件，随附新版 `fparts.txt`；原厂 `X99-T8` DMI 保留；`A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/降压与内存菜单

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md)，镜像 `AD3ZH.ROM` / `AD3ZH_8M.bin`
- 主板：华南金牌 X99-AD3（10相供电版，V1/V2 通用 / V4.4）主板
- 下载：[8MB 镜像][AD3-8M] · [16MB 镜像][AD3-16M] · [完整刷写套件（一键刷写）][AD3-KIT]（✅ 社区已实测：超频/鸡血、原生 ReBAR 及内存时序手动调节均已实测通过）
- 基底：官网 `AD3V44.bin`（2023-03-01，`$FID = X9AD3008`）；清理 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 双路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md)，镜像 `XD3ZH.ROM` / `XD3ZH_8M.bin`（另附 `_DEF` 原厂保守默认伴随版 `XD3ZH_DEF.ROM` / `XD3ZH_DEF_8M.bin`）
- 主板：昂迅 X99-XD3 V2.11 / V2.2 主板（单路 DDR3，C612 SPS，兼容 `$FID = X9XD3003 / X9XD3004`）
- 下载：[8MB 镜像][XD3-8M] · [16MB 镜像][XD3-16M] · [完整刷写套件（一键刷写）][XD3-KIT]
- 基底：汉化底包 `X9XD3003_ZH_16M.bin`（V2.11，`2026-05-07`）；精准移除 `0x306F2 rev 0x3D` 微码并保留 `FIT`/`MPDT` 与 E5 v4 微码 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：`FV_MAIN` 零挪动原地 `PAD (0xF0)` 重建（`moved_unchanged = 0`）+ `SnowMod v5.6 RC9`（`A134C001 v5.6 RC9` + `A134S3Pei v5.6`，`IntelSetup=0x17EC`，IA/CLR/SA 三路独立 `[-]` 负压，含 `OC_LOCK` 安全保护与 SVID `CC=0x07` 单次自动热复位守卫）+ `PpmInitialize` 3 点防覆写补丁 + `SnowModGopLogoDxe` v2 自适应极简 Logo + 原生 ReBAR + 解锁隐藏超频/内存/PP0 电流墙菜单

**Angxun-X99-2D3** — [`Angxun-X99-2D3/`](Angxun-X99-2D3/README.md)，镜像 `2D3ZH.ROM` / `2D3ZH_8M.bin`
- 主板：昂迅 X99-2D3 V1.02 双路主板（新版干净官网底包）
- 下载：[8MB 镜像][2D3-8M] · [16MB 镜像][2D3-16M] · [完整刷写套件（一键刷写）][2D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X92D3006.bin`（V1.02 TPM，2026-07-08，C612 / `SPS 3.1.3.72`）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + `A134C001` v5.1（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，`PpmInitialize` 3 点补丁）+ `2D3MpAll` 双路同步 + 解锁隐藏超频/内存菜单

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md)，镜像 `DD31ZH.ROM` / `DD31ZH_8M.bin`
- 主板：昂迅 X99-DD31 V1.1 双路主板
- 下载：[8MB 镜像][DD31-8M] · [16MB 镜像][DD31-16M] · [完整刷写套件（一键刷写）][DD31-KIT]
- 基底：官方 `X9D31005.bin`（V1.1 高跑分互刷，2026-01-23）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + 主镜像保留已实测经典 `A134C001` & `Dd31MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，社区双路 E5-2696 v3 关三核/-70 mV 实测 PVE 双路全核 3.6 GHz 正常）+ 解锁隐藏超频/内存菜单；另附可选 `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin`（`A134C001` v5 + `Dd31MpAll_v5` 三路 IA/CLR/SA 负压与双路 PCU CSR，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README.md)，镜像 `DD41ZH.ROM` / `DD41ZH_8M.bin`
- 主板：昂迅 X99-DD41 V1.0 双路主板（`$FID = X9D41005`）
- 下载：[8MB 镜像][DD41-8M] · [16MB 镜像][DD41-16M] · [完整刷写套件（一键刷写）][DD41-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X9D41005.bin`（V1.0，2024-06-02）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：同源移植 `Angxun-X99-DD31` 原生 `PciBus`（`GetPolicy` 按 `Setup` 长度 `0x7E→0x7D` 与 33 处字段偏移整体 `-1` 重定位，ReBAR 绑定至 `大于 4G 地址解码`；菜单无独立 ReBAR 选项属正常设计，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5 & `Dd41MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 5–110 mV + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` + 四重默认值同步调优

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md)，镜像 `PF7ZH.ROM` / `PF7ZH_8M.bin`（`ReBarDxe` 版）及 `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin`（原生 `PciBus` 版）
- 主板：火神革命 X99-PF7 主板
- 下载：[8MB 镜像][PF7-8M] · [16MB 镜像][PF7-16M] · [完整刷写套件（一键刷写）][PF7-KIT]
- 基底：汉化底包 `火神革命X99_PF7_ZH_16M.rom`（2021-06-28）；E5 v4 微码保留 `0x0B000038`
- ReBAR：`PF7ZH_NATIVE` 版已移植同源原生 `PciBus` 并绑定 `Above 4G`（免 `ReBarState.exe`，⚠️ 暂未实机测试）；原 `PF7ZH` 版保留 `ReBarDxe` + `ReBarState.exe`（清 CMOS 后需重新运行工具）
- 亮点：按 TF V3.0 体系集成经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 独立调压）+ 双方案 ReBAR（主镜像保留已实测设置）；另附可选 `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**HSGM-X99-YF3** — [`HSGM-X99-YF3/`](HSGM-X99-YF3/README.md)，镜像 `YF3ZH.ROM` / `YF3ZH_8M.bin`
- 主板：火神革命 X99-YF3 主板（`$FID = G3X99911`）
- 下载：[8MB 镜像][YF3-8M] · [16MB 镜像][YF3-16M] · [完整刷写套件（一键刷写）][YF3-KIT]（✅ 社区已实测：感谢 QQ 群友 **小手不要抖** 实测 `E5-2696 v3` 鸡血与 `1N` 时序通过）
- 基底：原厂英文 16MB 底包 `X99YF3.bin`（2021-06-28，SMBIOS `HSGM / X99`）；清理脏 NVRAM 链表、移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：同源移植 `G3X99911`（`HSGM-X99-PF7 NATIVE`）原生 `PciBus` 并绑定 `Above 4G Decoding`（`Setup+0x1E`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（900 字形）+ `A134C001` v5.1（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁 + `A134S3Pei` S3 恢复）+ 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,112 处偏移）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 顶底栏与 SMBIOS 印记

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md)，镜像 `X99MZH.ROM` / `X99MZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V5.X 主板
- 下载：[8MB 镜像][X99M-8M] · [16MB 镜像][X99M-16M] · [完整刷写套件（一键刷写）][X99M-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2024-06-14 版套件原厂 `JGINYUE_X99M.bin`（`$FID = X9MP2014`，同步 `JX_BIOS.bin` 微码清理）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）替换原固定 -30 mV 驱动 + 解锁隐藏超频/内存菜单 + 默认关闭 ASPM / L1

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README.md)，镜像 `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- 主板：精粤 X99M-PLUS D3 V3.1 / V4.0 主板（`$FID = X9MP2004`）
- 下载：[8MB 镜像][X99MD3-V40-8M] · [16MB 镜像][X99MD3-V40-16M] · [完整刷写套件（一键刷写）][X99MD3-V40-KIT]（✅ 社区已实测）
- 基底：原厂 `X9D33104.bin`（2022-02-23，`$FID = X9MP2004`，SMBIOS `V3.1`）；修复错位 `FIT[3..4]` 指针并保留 `MPDT` 与 E5 v4 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：默认启用且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（918 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，取代原包 `XFModE5-30Dxe`，支持 IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存时序菜单（`$SPF` `+15` 平移）+ 四重默认值同步调优

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md)，镜像 `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- 主板：精粤 X99M-PLUS D3 V4.1/V4.2 主板
- 下载：[8MB 镜像][X99MD3-8M] · [16MB 镜像][X99MD3-16M] · [完整刷写套件（一键刷写）][X99MD3-KIT]（✅ 社区已实测：V4.2 实测一键开启原生 ReBAR 正常）
- 基底：官网 2024-07-03 版套件原厂未鸡血 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `V4.2`）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 FIT（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像升级至 `A134C001 v5.6`（`IntelSetup=0x17CB`，IA/CLR/SA 三路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md)，镜像 `8D3ZH.ROM` / `8D3ZH_8M.bin`
- 主板：精粤 X99-8D3/2.5G 双路主板
- 下载：[8MB 镜像][8D3-8M] · [16MB 镜像][8D3-16M] · [完整刷写套件（一键刷写）][8D3-KIT]（✅ 社区已实测）
- 基底：官方 `J9984301.bin`（2024-09-20）；E5 v4 微码保留 `0x0B00002E`，清理 `0x306F2` 微码并同步更新 FIT
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5 & `J8d3MpAll` v5 双路全动态鸡血/负压（`IntelSetup=0x17C5`，IA/CLR/SA 三路 `[-]` 负压 + 双路 PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存菜单

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)，镜像 `TID3ZH.ROM` / `TID3ZH_8M.bin`
- 主板：精粤 X99-TI D3 PLUS 主板（兼容 X99-TI D4 PLUS：D4 PLUS 可直接刷入本 D3 PLUS 固件正常使用）
- 下载：[8MB 镜像][TID3-8M] · [16MB 镜像][TID3-16M] · [完整刷写套件（一键刷写）][TID3-KIT]（✅ 社区已实测：TI D3 PLUS 点亮可用；社区反馈 TI D4 PLUS 亦可直接刷入正常使用）
- 基底：官网 2025-08-14 版原厂 `J99TI302.bin`（支持安全启动）；清理 `0x306F2 rev 0x43` 微码与 `FIT[5]`，保留 E5 v4 `0x406F1 rev 0x0B000036`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CA`，IA/CLR 全动态鸡血/负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README.md)，镜像 `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- 主板：精粤 X99M GAMING D3/ARGB 主板（`X9MPS007` / `V3.1`）
- 下载：[8MB 镜像][MGD3-8M] · [16MB 镜像][MGD3-16M] · [完整刷写套件（一键刷写）][MGD3-KIT]（✅ 社区已实测）
- 基底：官网 `X9MPS007.bin`（2026-03-18，`V3.1`）；移除 `0x306F2 rev 0x3D` 微码并更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarDxe` 与 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）取代固定 `Ser8989_DXETurboHack` + 解锁 `OverClocking Feature`/`XE Ratio Limit` + 四重默认值同步调优

**Koenao-ZX-X99D4M4-V1.11** — [`Koenao-ZX-X99D4M4-V1.11/`](Koenao-ZX-X99D4M4-V1.11/README.md)，镜像 `D4M411ZH.ROM` / `D4M411ZH_8M.bin`（`SnowMod-D4M411-v5.6`）
- 主板：科脑 ZX-X99D4M4 V1.11（`$FID = X99M4003` / `2023-09-05`，DDR4，桌面 8 系南桥 / `ME 9.1.37.1002`，`NCT5532D`；严禁与 `V1.13 / X99M4004` 混刷）
- 下载：[8MB 镜像][D4M411-8M] · [16MB 镜像][D4M411-16M] · [完整刷写套件（一键刷写）][D4M411-KIT]（⚠️ 暂未实机测试）
- 基底：编程器备份 `ZX-X99D4M4-V1.11-X99M4003.bin`（`2023-09-05`）；清理 `0x306F2 rev 0x43` 微码（保留 `MPDT` 与 `FIT`），保留 `0x406F1 rev 0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（双开关 `Above 4G` / `Re-Size BAR`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（896 字形 / 0 缺字）+ `A134C001` v5.6（`D4m411A134D`）+ `A134S3Pei` v5.6 + 保留原厂 `PpmInitialize`（防 D4M4 重启循环）+ 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` 与 `Form 0x0081` 内存时序（`$SPF` 平移 `2,111` 处指针）+ 四重默认同步（含 `FV[1]` `attr=0x88` 尾节点对齐）+ `SnowModBrandDxe` + `SnowModGopLogoDxe`

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README.md)，镜像 `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- 主板：科脑 X99D4M4（`ZX-X99D4M4 V1.13` / `X99M4004`）主板
- 下载：[8MB 镜像][D4M4-8M] · [16MB 镜像][D4M4-16M] · [完整刷写套件（一键刷写）][D4M4-KIT]（✅ 社区已实测）
- 基底：原厂 `X99D4M4.ROM`（2023-10-30）；清理 `0x306F2 rev 0x43` 微码，保留 `0x406F1 rev 0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` **v5.6** + `A134S3Pei` v5.6（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，修复 E5-1650 v3 等不锁倍频 CPU `OC_LOCK` `#GP(0)` 点不亮，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Koenao-X99-EV3-V1.23** — [`Koenao-X99-EV3-V1.23/`](Koenao-X99-EV3-V1.23/README.md)，镜像 `EV3V123ZH.ROM` / `EV3V123ZH_8M.bin`（`SnowMod-EV3-V123-v5.3`）
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.23` / `GHX99014`）主板
- 下载：[8MB 镜像][EV3V123-8M] · [16MB 镜像][EV3V123-16M] · [完整刷写套件（一键刷写）][EV3V123-KIT]（⚠️ 暂未实机测试）
- 基底：实机备份 `ZX-99EV3_V1.23.bin`（实际为华南 `HUANANZHI X99-TF` / `$FID: GHX99014`，`2019-10-28`，ME `9.1.37.1002`，非科脑原厂底包）；清理 `0x306F2 rev 0x3D` 微码（保留 `MPDT`），保留 E5 v4 `0x406F1 rev 0x0B00002E`
- ReBAR：`v5.3` 延续 `v5.2` 兼容方案，保留原厂 `PciBus`（解决跨代移植卡 `02`）并注入 `ReBarDxe`，甜点预设版默认启用 `Above 4G` 并禁用 `CSM`，进系统管理员运行 `ReBarState.exe`（输入 `32`）即可开启 Resizable BAR
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（901 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit`（`v5.2` 已修复 `IntelRCSetup` 选项卡缺失；原厂已开放 `0x0081` 内存时序）+ `v5.3` 解锁 `XE 倍频限制` 1–24 核、`CPU - 高级电源管理调优`（`PP0_CURT_CFG_CTRL_MSR`）、`CPU C/T 状态控制`、`CPU 温控管理`、`Uncore (SA 电压)`、`SVID/FIVR`、`TJ-Max 偏移` 并默认 `电源技术 = 自定义` + 四重默认同步（含 `EV3V123ZH_DEF*` 原版默认伴随版）

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README.md)，镜像 `EV3ZH.ROM` / `EV3ZH_8M.bin`
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.51` / `A9EV3403`）主板
- 下载：[8MB 镜像][EV3-8M] · [16MB 镜像][EV3-16M] · [完整刷写套件（一键刷写）][EV3-KIT]（✅ 社区已实测）
- 基底：原厂 `ZX-99EV3_V1.51.rom`（2023-03-31）；清理 `0x306F2 rev 0x43` 微码（保留 `MPDT`），保留 `0x406F1 rev 0x0B000036`
- ReBAR：移植 `TF_V3.0` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库 + `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README.md)，镜像 `BD3ZH.ROM` / `BD3ZH_8M.bin`
- 主板：华南金牌 X99-BD3（`V1.35` / `X9BD3011`）主板
- 下载：[8MB 镜像][BD3-8M] · [16MB 镜像][BD3-16M] · [完整刷写套件（一键刷写）][BD3-KIT]（✅ 社区已实测）
- 基底：原厂 `X9BD3011.bin`（2023-11-18）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（915 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单与四重默认同步

**Huananzhi-X99-QD4-V1.0** — [`Huananzhi-X99-QD4-V1.0/`](Huananzhi-X99-QD4-V1.0/README.md)，镜像 `QD4ZH.ROM` / `QD4ZH_8M.bin`（`SnowMod-QD4-v5.5`，✅ 社区已实测）
- 主板：华南金牌 X99-QD4 V1.0（`H81X9903`）主板
- 下载：[8MB 镜像][QD4-8M] · [16MB 镜像][QD4-16M] · [完整刷写套件（一键刷写）][QD4-KIT]（✅ 社区实机验证：`E5-2660 v3` 鸡血 + 原生 ReBAR 均正常）
- 基底：官网 `X99-QD4V1.022-10-10.rar` 内 `QD4V10.bin`（2022-10-10）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（`TF V3.0` 同源；该板原厂 `PciBus` 与 `TF V3.0`/`PF7` 逐字节相同且不含 ExtCap `0x15`，故走路径 B），直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（918 字形）+ 经典 `A134C001` 动态鸡血/IA·CLR 负压 + 原厂 `PpmInitialize` 完整保留（规避 1.2 GHz 锁频）+ 解锁隐藏超频菜单（原厂已开放 `0x0081` 内存时序，`$SPF` 零改动）+ 四重默认同步

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README.md)，镜像 `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- 主板：昂迅 X99-P8D3（`V2.2` / `XP8D3005`）主板
- 下载：[8MB 镜像][P8D3-8M] · [16MB 镜像][P8D3-16M] · [完整刷写套件（一键刷写）][P8D3-KIT]（✅ 社区已实测（仅确认点亮））
- 基底：原厂 `XP8D3005.bin`（2025-12-30）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（919 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单（原厂已开放内存时序）

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README.md)，镜像 `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- 主板：科脑 X99-D3M4（`X99M4005`）主板
- 下载：[8MB 镜像][D3M4-8M] · [16MB 镜像][D3M4-16M] · [完整刷写套件（一键刷写）][D3M4-KIT]（✅ 社区已实测）
- 基底：原厂 `X99D3M4_dump.bin`（2024-03-06）；移除末条 `0x306F2` 并更新 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（888 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,187 处指针 `+15` 平移）

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README.md)，镜像 `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin`（`SnowMod-JS8D3-v5.6`）
- 主板：劲鲨 X99-8D3 单路 8 槽 DDR3 主板（烈焰战神 / PCB `X99 V1.0Y`，`KLX99017`）
- 下载：[8MB 镜像][JS8D3-8M] · [16MB 镜像][JS8D3-16M] · [完整刷写套件（一键刷写）][JS8D3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99-8D3.rom`（2019-09-10）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（922 字形）+ 单路 `A134C001 v5.6` + `A134S3Pei v5.6` S3 恢复（已移除多余的 `Js8d3MpAll`，保留 `PpmInitialize` 3 补丁）+ 开放 `PP0` 电流墙与 `0x0081` 内存时序（`$SPF` 2,110 处指针 `+15` 平移）

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README.md)，镜像 `D8IZH.ROM` / `D8IZH_8M.bin`
- 主板：劲鲨 X99-D8I+ / X99-D8I（`X99-D007`，`Ver: X99-D8I 007` / `2020-10-17` 同底包通用，原厂 IFD/ME/驱动完全一致，无需另提 X99-D8I 适配需求）
- 下载：[8MB 镜像][D8I-8M] · [16MB 镜像][D8I-16M] · [完整刷写套件（一键刷写）][D8I-KIT]（✅ 社区已实测：QQ 群友「2698v3-劲鲨d8i」实测 X99-D8I 刷 v5.5 8MB 镜像完美使用；v5.3 亦已社区实测）
- 基底：原厂 `Jingsha_X99-D8I-PLUS_orig.rom`（2020-10-17）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,028 处指针 `+15` 平移）

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README.md)，镜像 `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- 主板：华南金牌 X99-F8 V5.0（`G3X99916`）主板
- 下载：[8MB 镜像][F8V50-8M] · [16MB 镜像][F8V50-16M] · [完整刷写套件（一键刷写）][F8V50-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `99F8V50.bin`（`G3X99916`，SMBIOS `HUANANZHI / X99-F8 GAMING`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `TF V3.0` 原生 `PciBus` 并重定位 `Setup[0x1E]`（绑定 `Above 4G Decoding`，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ SnowMod 三层品牌印记 + 解锁隐藏超频菜单与四重默认同步

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README.md)，镜像 `KBUD4ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99 Ultra D4（`X9UD4001`，仅 8 MB 纯 BIOS Region）
- 下载：[8MB 镜像][KBUD4-8M] · [完整刷写套件（一键刷写）][KBUD4-KIT]（✅ 社区已实测：B 站「蓝雨地」）
- 基底：原厂 8 MB 提取底包 `X9UD4001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D4`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（917 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Kingbox-X99-Ultra-D3** — [`Kingbox-X99-Ultra-D3/`](Kingbox-X99-Ultra-D3/README.md)，镜像 `KBD3ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99Ultra-D3（`X9UD3001`，仅 8 MB 纯 BIOS Region，兼容 `X99Ultra-V2.0-D3`）
- 下载：[8MB 镜像][KBD3-8M] · [完整刷写套件（一键刷写）][KBD3-KIT]（✅ 社区已实测；B 站「风挽寄遥舟」实测 8 MB 跨刷科脑 `ZX-D3M V1.2 / V1.21` 可修复 `SYSFAN` 调速与 `EFI Shell` 缺失）
- 基底：原厂 8 MB 底包 `X9UD3001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（913 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README.md)，镜像 `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- 主板：梅捷 SOYO SY-X99E-D3（`X9P31003`）
- 下载：[8MB 镜像][X99ED3-8M] · [16MB 镜像][X99ED3-16M] · [完整刷写套件（一键刷写）][X99ED3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `x9p31003-soyo.bin`（2025-03-26，SMBIOS `SOYO / X99E-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 双开关开箱启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（907 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存/RAPL 菜单 + 反向 `Overclocking Lock = 1` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`1920×1080 8bpp` 灰度 Logo）

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README.md)，镜像 `CD4ZH.ROM` / `CD4ZH_8M.bin`
- 主板：华南金牌 X99-CD4 GAMING V1.0（`X9CD4002`，2025-02-12）
- 下载：[8MB 镜像][CD4-8M] · [16MB 镜像][CD4-16M] · [完整刷写套件（一键刷写）][CD4-KIT]（✅ 社区已实测）
- 基底：原厂量产底包 `X9CD4002.bin`（SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（906 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README.md)，镜像 `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin`（`SnowMod-AD3V3-V10`，✅ 社区已实测）
- 主板：华南金牌 X99-AD3 V3.0（6 相供电版，`X9AD3010`，2023-11-21）
- 下载：[8MB 镜像][AD3V3-8M] · [16MB 镜像][AD3V3-16M] · [完整刷写套件（一键刷写）][AD3V3-KIT]（✅ 社区实机验证：[Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7)，`E5-2696 v3` + AMD R9700 32GB + Ubuntu 原生 32G ReBAR 直接生效）
- 基底：官网包 `X99AD3-V4.52023-11-21.rar` 内 `X9AD3010.bin`（SMBIOS `HUANANZHI / X99-AD3 / V4.5`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（907 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-AD4-V2.3** — [`Huananzhi-X99-AD4-V2.3/`](Huananzhi-X99-AD4-V2.3/README.md)，镜像 `AD4V23ZH.ROM` / `AD4V23ZH_8M.bin`（`SnowMod-AD4V23-v5.5`，✅ 社区已实测）
- 主板：华南金牌 X99-AD4 V2.3（DDR4，正统 C612 服务器南桥 `SPS 3.1.3.72`，`X9AD4010`，2023-11-21，`NCT5532D`）
- 下载：[8MB 镜像][AD4V23-8M] · [16MB 镜像][AD4V23-16M] · [完整刷写套件（一键刷写）][AD4V23-KIT]（✅ 社区实机验证：感谢 QQ 群友 **陈 2698bv3-昂讯xd4** 实测并协助验证 `E5-1650 v3` 超倍频、调压与电流限制）
- 基底：官网包 `X99_AD4V2.32023-11-20.rar` 内 `X9AD4010.bin`（SMBIOS `HUANANZHI / X99-AD4 / V2.3`）；移除 `0x306F2` 并维护 `FIT` 与末尾锁定 `MPDT`，`FV_MAIN` 零挪动原地 `PAD` 封装
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（927 字形）+ `A134C001` v5.5（`IntelSetup=0x17EC`，`ocBins == 7` `MSR 0x150` 超倍频/固定电压/`[+]`/`[-]` 接管、`MSR 0x601 <= 2040` 钳位、IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`）+ `A134S3Pei` v5.5 S3 唤醒恢复 + `PpmInitialize` 3 点补丁 + 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README.md)，镜像 `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V4.1（`X9MP2009`，2022-06-15）
- 下载：[8MB 镜像][MD4V41-8M] · [16MB 镜像][MD4V41-16M] · [完整刷写套件（一键刷写）][MD4V41-KIT]（⚠️ 暂未实机测试）
- 基底：官网原厂底包 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `X9MP2009` 原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（923 字形）+ `A134C001` v5.6（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，`PpmInitialize` 3 点补丁）+ `Platform` IFR 注入超频菜单与 `$SPF` 全表偏移重算（+15B，2,110 项）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99-P3-V5.23** — [`Angxun-X99-P3-V5.23/`](Angxun-X99-P3-V5.23/README.md)，镜像 `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-P3 V5.23（DDR3，`X99P3005`，2025-11-05；C612/SPS，仅限 V5.23，严禁 V1.x/V9.x 桌面南桥混刷）
- 下载：[8MB 镜像][AXP3-8M] · [16MB 镜像][AXP3-16M] · [完整刷写套件（一键刷写）][AXP3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-P3V5.23_X99_005_2025-11-5.rar` 内 `X99P3005.bin`（SMBIOS `INTEL / X99-P3 / V5.23`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5.5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，`A134S3Pei` v5.5 S3 唤醒恢复）+ `PpmInitialize` 3 点补丁 + 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99-P3-V1.6** — [`Angxun-X99-P3-V1.6/`](Angxun-X99-P3-V1.6/README.md)，镜像 `AXP3V16ZH.ROM` / `AXP3V16ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-P3 V1.6（DDR3，`X99P3010`，2026-03-11；桌面 8 系南桥 / ME 9.1，严禁与 V5.23/V9.x 混刷）
- 下载：[8MB 镜像][AXP3V16-8M] · [16MB 镜像][AXP3V16-16M] · [完整刷写套件（一键刷写）][AXP3V16-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-P3V1.6_010_2026-3-11.rar` 内 `X99P3010.bin`（SMBIOS `INTEL / X99-P3 / V1.6`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：`SnowMod-X99BIOS v5.5` + `A134C001/A134S3Pei v5.5` + `PpmInitialize` 3 点补丁 + `SimSun 16px` 点阵字库（899 字形，0 缺字）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）

**Angxun-X99-P3-V9.01** — [`Angxun-X99-P3-V9.01/`](Angxun-X99-P3-V9.01/README.md)，镜像 `AXP3V901ZH.ROM` / `AXP3V901ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-P3 V9.01（DDR3，`X99P3002`，2025-11-19；桌面 8 系南桥 / ME 9.1，严禁与 V5.23/V1.x 混刷）
- 下载：[8MB 镜像][AXP3V901-8M] · [16MB 镜像][AXP3V901-16M] · [完整刷写套件（一键刷写）][AXP3V901-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-P3V9.01_002_2025-11-19.rar` 内 `X99P3002.bin`（SMBIOS `INTEL / X99-P3 / V9.01`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：`SnowMod-X99BIOS v5.5` + `A134C001/A134S3Pei v5.5` + `PpmInitialize` 3 点补丁 + `SimSun 16px` 点阵字库（896 字形，0 缺字）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README.md)，镜像 `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99M-DM3 V3.2（DDR3，`X9DM3008`，2024-07-19）
- 下载：[8MB 镜像][AXDM3-8M] · [16MB 镜像][AXDM3-16M] · [完整刷写套件（一键刷写）][AXDM3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99M_DM3V3.2_008_2024-7-19.rar` 内 `X9DM3008.bin`（SMBIOS `INTEL / X99-DM3 / V3.2`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（912 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README.md)，镜像 `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST X99-K9 D4（`X9XK9008`，`V5.2`，2025-05-05）
- 下载：[8MB 镜像][K9D4-8M] · [16MB 镜像][K9D4-16M] · [完整刷写套件（一键刷写）][K9D4-KIT]（⚠️ 已进 BIOS，功能待测）
- 基底：原厂底包 `X99K9D450.bin`（SMBIOS `MACHINST / X99-K9 / V5.2`）；修复原厂 `FIT` Type 0x01 指针 `-0x110` 错位并完整保留 `MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README.md)，镜像 `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST F-X9D-D4（`FX9D1001`，`V1.0`，2026-06-02）
- 下载：[8MB 镜像][FX9D4-8M] · [16MB 镜像][FX9D4-16M] · [完整刷写套件（一键刷写）][FX9D4-KIT]（✅ 社区已实测）
- 基底：原厂提取底包 `YBIOS.rom`（SMBIOS `MACHINIST / F-X9D / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README.md)，镜像 `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- 主板：爱国者 aigo X99-D3MAX（DDR3，`X9MD3001`，2024-11-05）
- 下载：[8MB 镜像][D3MAX-8M] · [16MB 镜像][D3MAX-16M] · [完整刷写套件（一键刷写）][D3MAX-KIT]（⚠️ 暂未实机测试）
- 基底：原厂提取底包 `fullbackup_020826_115501.bin`（SMBIOS `aigo / X99M D3 MAX / V1.1`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README.md)，镜像 `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V2.0（初版老款 DDR3，`G3X99916`，2022-10-29）
- 下载：[8MB 镜像][T8V20-8M] · [16MB 镜像][T8V20-16M] · [完整刷写套件（一键刷写）][T8V20-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-T8V2.022-10-29.rar` 内 `99T8V20.bin`（SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `G3X99916`（`X99-F8 V5.0`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（921 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README.md)，镜像 `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- 主板：精粤 X99M GAMING D4（DDR4，`X9MPA002`，2024-10-09）
- 下载：[8MB 镜像][MGD4-8M] · [16MB 镜像][MGD4-16M] · [完整刷写套件（一键刷写）][MGD4-KIT]（⚠️ 暂未实机测试）
- 基底：官网官方套件 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README.md)，镜像 `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- 主板：精粤 X99M-H D3（DDR3，`X99H8816`，2023-07-21）
- 下载：[8MB 镜像][MHD3-8M] · [16MB 镜像][MHD3-16M] · [完整刷写套件（一键刷写）][MHD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网套件内原厂还原底包 `X99MHD3HY.rom`（SMBIOS `JGINYUE / X99M-H D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：`capstone` 反汇编重定位原生 `PciBus`（`+0x16` 平移全部 33 处 `Setup[0x6C]` 策略读取，绑定 `Above 4G = Setup[0x34]`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（903 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README.md)，镜像 `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- 主板：劲鲨 JINGSHA X99 V1.0（DDR3/ECC，`KLX99018` 2023 新版，2023-04-21）
- 下载：[8MB 镜像][JSV10-8M] · [16MB 镜像][JSV10-16M] · [完整刷写套件（一键刷写）][JSV10-KIT]（✅ 社区已实测）
- 基底：原厂底包 `jingsha_x99_orig.bin`（SMBIOS `X99-D3 / 1.0`）；移除 3 份 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `KLX99017`（`Jingsha-X99-8D3`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（914 字形）+ `A134C001` v5 + `Js8d3MpAll`（兼容单/双路识别，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingsha-X99SE-D3** — [`Jingsha-X99SE-D3/`](Jingsha-X99SE-D3/README.md)，镜像 `JSSED3ZH.ROM` / `JSSED3ZH_8M.bin`（`SnowMod-JSSED3-v5.6`）
- 主板：劲鲨 JINGSHA X99SE_D3 V1.0（单路双通道 4 槽 DDR3，`$FID = X94TP001`，非 C612 `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，`NCT5532D`，16 MB SPI；**严禁与同 `$FID` C612 的华南 `X99-4MT PLUS V1.0` 混刷**）
- 下载：[8MB 镜像][JSSED3-8M] · [16MB 镜像][JSSED3-16M] · [完整刷写套件（一键刷写）][JSSED3-KIT]（⚠️ 暂未实机测试）
- 基底：[Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) 原厂底包 `YBIOS.rom`（SMBIOS `JIKE / X99SE_D3 / V1.0`，`10/08/2026`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`，重建纯净单条 `StdDefaults` NVRAM
- ReBAR：原厂原生 `PciBus`（`Setup[0x48]` / `Setup[0x49]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（924 字形）+ `A134C001 v5.6`（`Jssed3A134D` + `PpmInitialize` 3 补丁 + `A134S3Pei v5.6`）+ 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` + 全 23 项四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记与自适应 `SnowModGopLogoDxe`

**Angxun-X99-A3-V1.2** — [`Angxun-X99-A3-V1.2/`](Angxun-X99-A3-V1.2/README.md)，镜像 `A3V12ZH.ROM` / `A3V12ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-A3 V1.2（`$FID = X99A3004`，2024-03-14，SIO `NCT5532D`）
- 下载：[8MB 镜像][A3V12-8M] · [16MB 镜像][A3V12-16M] · [完整刷写套件（一键刷写）][A3V12-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `X99A3004.bin`（SMBIOS `INTEL / X99-A3 / V1.2`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus`（`Setup[0x47]` / `Setup[0x48]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（920 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 同步解锁 `0x03F0` 双门防灰显（含 `0x13D5==1`）及 `0x007D`/`0x007E`/`0x0381` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`568×151 4bpp` Logo）

**Koenao-ZX-X99D3-V2.0** — [`Koenao-ZX-X99D3-V2.0/`](Koenao-ZX-X99D3-V2.0/README.md)，镜像 `ZXD3V2ZH.ROM` / `ZXD3V2ZH_8M.bin`
- 主板：科脑 KOENAO ZX-X99D3 V2.0（`$FID = JX9D3205`，2026-09-17 商家公包，SIO `NCT6796D`）
- 下载：[8MB 镜像][ZXD3V2-8M] · [16MB 镜像][ZXD3V2-16M] · [完整刷写套件（一键刷写）][ZXD3V2-KIT]（✅ 社区已实测）
- 基底：原厂公包 `JX9D3205.bin`；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus`（`Setup[0x36]` / `Setup[0x37]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（912 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`568×151 4bpp` Logo）

**Koenao-ZX-X99D3-V2.0-X99D3201** — [`Koenao-ZX-X99D3-V2.0-X99D3201/`](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)，镜像 `XD3201ZH.ROM` / `XD3201ZH_8M.bin`
- 主板：科脑 KOENAO ZX-X99D3 V2.0（`$FID = X99D3201`，2025-10-13 原厂版本，C612 / DDR3 四通道 / SIO `NCT6796D`）
- 下载：[8MB 镜像][XD3201-8M] · [16MB 镜像][XD3201-16M] · [完整刷写套件（一键刷写）][XD3201-KIT]（⚠️ 暂未实机测试）
- 基底：[Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10) 用户实机备份 `ZX99D3.rom`；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus`（`Setup[0x36]` / `Setup[0x37]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（904 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 主/备双 NVRAM 与四重默认同步（含 `_DEF` 伴随版）+ SnowMod 品牌印记（`AMITSE` 顶底栏 + `SnowModBrandDxe`）

**Koenao-X99-EV3-V2.0** — [`Koenao-X99-EV3-V2.0/`](Koenao-X99-EV3-V2.0/README.md)，镜像 `EV3V2ZH.ROM` / `EV3V2ZH_8M.bin`
- 主板：科脑 KOENAO ZX-99EV3 V2.0（`$FID = 99EV3408`，2024-08-29 原厂公包，SIO `NCT5532D`）
- 下载：[8MB 镜像][EV3V2-8M] · [16MB 镜像][EV3V2-16M] · [完整刷写套件（一键刷写）][EV3V2-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `ZX-99EV3_V2.0.rom`；完整保留 `FV_BB` 及 E5 v4 `0x0B000036` 微码（原包已不含 `0x306F2`）
- ReBAR：原厂原生 `PciBus`（`Setup[0x1D]` / `Setup[0x1E]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（915 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 插入 `Form 0x0081` 时序菜单入口并同步 2,111 处 `$SPF` 指针 + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` + 主/备双 NVRAM 与四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-F8D-V2.0** — [`Huananzhi-X99-F8D-V2.0/`](Huananzhi-X99-F8D-V2.0/README.md)，镜像 `F8DV2ZH.ROM` / `F8DV2ZH_8M.bin`
- 主板：华南金牌 HUANANZHI X99-F8D V2.0 双路（`$FID = X9F8D006`，2023-03-22 原厂底包 `F8DV27.bin`）
- 下载：[8MB 镜像][F8DV2-8M] · [16MB 镜像][F8DV2-16M] · [完整刷写套件（一键刷写）][F8DV2-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `F8DV27.bin`（SMBIOS `HUANANZHI / X99-F8D / V2.7`，保留原厂 `GenericSio` / `SioDxeInit` / `RTLG+RTLA` DSDT）；移除 `0x306F2` 并更新 `FIT`，保留 `MPDT` 与 `0x406F1 rev 0x0B000038`
- ReBAR：移植同系 `F8DV311` 原生 `PciBus`（`Setup` `0x7E → 0x7D`，33 处读取重定位并绑至 `Setup[0x48] Above 4G Decoding`，免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（916 字形）+ `A134C001` v5 & `F8dv2MpAll` 双路全动态鸡血（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,114 处偏移）+ 四重默认同步（保留 `Setup[0x73] Lan Wake up Control = Enabled`、关闭 DMI ASPM/RP L1 Substates/C3/C6，含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Yingjie-ZX-X99D3M-V2.1** — [`Yingjie-ZX-X99D3M-V2.1/`](Yingjie-ZX-X99D3M-V2.1/README.md)，镜像 `YJD3MZH.ROM` / `YJD3MZH_8M.bin`
- 主板：鹰捷 YINGJIE ZX-X99D3M V2.1（`$FID = 9D3MR202`，2026-01-29，8 系拆机桥 ME `9.1.37.1002`，DDR3 四通道）
- 下载：[8MB 镜像][YJD3M-8M] · [16MB 镜像][YJD3M-16M] · [完整刷写套件（一键刷写）][YJD3M-KIT]（⚠️ 暂未实机测试）
- 基底：[Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24) 用户实机备份 `yijieX99D3MBIOS.rom`；清理 186 条脏 NVAR 并移除 `0x306F2 rev 0x43`，维护 `FIT`/`MPDT` 与 E5 v4 `0x0B000036`
- ReBAR：原厂原生 `PciBus`（`Setup[0x36]` / `Setup[0x37]`）开箱默认启用（免 `ReBarState.exe`）
- 亮点：中英对照与批注菜单 + SimSun 16px 点阵字库（901 字形）+ `A134C001` v5-C（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR + `PpmInitialize` `sigB` 3 补丁 + `A134S3Pei`）+ 显示 Mode 0 对齐 `800×600` + 解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,111 处偏移）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 品牌印记

</details>

<!-- Release 下载链接 -->
[V30-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/TFZH_V30_8M.bin
[V30-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/TFZH_V30.ROM
[V30-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/X99-TF-V3.0-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[TF60-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60_8M.bin
[TF60-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60.ROM
[TF60-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[DD41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH_8M.bin
[DD41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH.ROM
[DD41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip
[PF7-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[YF3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH_8M.bin
[YF3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH.ROM
[YF3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip
[X99M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-V40-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40_8M.bin
[X99MD3-V40-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40.ROM
[X99MD3-V40-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[MGD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH_8M.bin
[MGD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH.ROM
[MGD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip
[D4M411-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/D4M411ZH_8M.bin
[D4M411-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/D4M411ZH.ROM
[D4M411-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3V123-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH_8M.bin
[EV3V123-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH.ROM
[EV3V123-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip
[EV3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip
[BD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH_8M.bin
[BD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH.ROM
[BD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip
[QD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH_8M.bin
[QD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH.ROM
[QD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip
[P8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH_8M.bin
[P8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH.ROM
[P8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip
[D3M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH_8M.bin
[D3M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH.ROM
[D3M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip
[JS8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH_8M.bin
[JS8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH.ROM
[JS8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip
[D8I-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH_8M.bin
[D8I-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH.ROM
[D8I-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip
[F8V50-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50_8M.bin
[F8V50-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50.ROM
[F8V50-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip
[KBUD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/KBUD4ZH_8M.bin
[KBUD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[AD4V23-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH_8M.bin
[AD4V23-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH.ROM
[AD4V23-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
[AXP3V16-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/AXP3V16ZH_8M.bin
[AXP3V16-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/AXP3V16ZH.ROM
[AXP3V16-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip
[AXP3V901-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/AXP3V901ZH_8M.bin
[AXP3V901-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/AXP3V901ZH.ROM
[AXP3V901-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V9.01/X99-P3-V9.01-flash-kit.zip
[AXDM3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH_8M.bin
[AXDM3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH.ROM
[AXDM3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip
[K9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH_8M.bin
[K9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH.ROM
[K9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip
[FX9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH_8M.bin
[FX9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH.ROM
[FX9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip
[D3MAX-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH_8M.bin
[D3MAX-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH.ROM
[D3MAX-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip
[T8V20-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH_8M.bin
[T8V20-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH.ROM
[T8V20-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip
[MGD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH_8M.bin
[MGD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH.ROM
[MGD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip
[MHD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH_8M.bin
[MHD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH.ROM
[MHD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip
[JSV10-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH_8M.bin
[JSV10-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH.ROM
[JSV10-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip
[JSSED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/JSSED3ZH_8M.bin
[JSSED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/JSSED3ZH.ROM
[JSSED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip
[A3V12-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH_8M.bin
[A3V12-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH.ROM
[A3V12-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip
[ZXD3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH_8M.bin
[ZXD3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH.ROM
[ZXD3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip
[XD3201-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH_8M.bin
[XD3201-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH.ROM
[XD3201-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip
[EV3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH_8M.bin
[EV3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH.ROM
[EV3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip
[F8DV2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH_8M.bin
[F8DV2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH.ROM
[F8DV2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip
[YJD3M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH_8M.bin
[YJD3M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH.ROM
[YJD3M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip

---

## 🧭 完整上手与调优流程（刷 BIOS → 超频降压 → 微码旁路 → 负载测试）

<a id="step-1-flash"></a>

### Step 1｜核对型号、刷写 BIOS 与清 CMOS

1. **核对硬件与版本**：上表点击主板详情确认 **PCB 丝印型号/版本号、内存规格（DDR3/DDR4）、单/双路与 `$FID`**，切勿仅凭商品名跨批次混刷。
2. **选对默认变体**：
   - **甜点预设版**（主镜像）：默认开启纯 UEFI（关 `CSM`）、原生 ReBAR 与 **v5.6 甜点预设**（`C0/C1`、`PL1/PL2 Auto 1.2x/1.4x TDP`、`Tau = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`；技嘉 M.I.T. 专板保持 `v5.5`），**仅限已确认系统盘为 GPT 分区（UEFI 引导）且显卡支持纯 UEFI/GOP（兼容 Above 4G/ReBAR）**。
   - **兼容默认版（`*_DEF`）**：完整保留全动态鸡血、三路负压与原生 ReBAR 引擎，默认关闭 `超频功能总开关`（114/116）并保留原厂默认配置（开启 `CSM`、关闭 `Above 4G`/ReBAR、`0 mV`、`Tau = 1s`），**MBR 系统盘（传统引导）必选！** 无 UEFI GOP 老卡（如 R9 390 等不支持 ReBAR 的老卡）、矿卡，或不确定分区表/显卡兼容性时必须先选 `_DEF`。
3. **选择刷写方式（二选一）**：
   - **方式 A｜[SnowMod 助手（GUI 安全刷写，Beta 推荐尝试）](https://github.com/snow930/SnowMod-X99-Safe-Flasher)**：独立维护的 Windows 桌面工具（[前往 Releases 下载](https://github.com/snow930/SnowMod-X99-Safe-Flasher/releases)），内置「只读体检 → 自动匹配固件与 SHA-256 校验 → 强制双读备份 → 7 项安全护栏 → 回读校验」流水线，并支持可视化菜单预设与开机 Logo 修改（目前处于 `Beta` 测试期，如遇软件 Bug 请在工具仓反馈）。
   - **方式 B｜离线套件** 解压对应的 `*-flash-kit.zip`，运行 `一键刷写BIOS.bat`。仅支持登记的 BIOS 区固件，编程器专用板型除外。
4. **清 CMOS / 载入默认值**：刷写完成后关机断电扣电池或短接清 CMOS，或开机进 BIOS 执行 **`Load Optimized Defaults`** 并保存重启，清除旧版 NVRAM 变量残留。

<a id="step-2-bios-tuning"></a>

### Step 2｜BIOS 超频降压与功耗 / 时间 / SVID 设置

> [!IMPORTANT]
> **为什么刚刷完 SnowMod 默认烤 FPU 频率比社区“S3 修改 / S3TurboTool 一键鸡血”低？**
> - **社区“S3 鸡血 / 一键鸡血”默认开了功耗欺骗**：这类固件在驱动里**写死了固定降压（如 `-50/-70 mV`）并默认开启 `SVID / FIVR 功耗欺骗 (PowerCut)`**，直接屏蔽 CPU 向功耗控制单元上报真实电流，所以刚刷完不调任何 BIOS 参数，一烤 FPU 就能无视出厂熔丝 TDP 墙直接跑满（代价是：软件功耗读数严重失真、弱供电/老主板毫无保护直接顶满功耗有烧供电风险，且体质紧的 CPU 容易一进系统就蓝屏）。
> - **SnowMod v5.6 甜点默认采用温和调优起步（非激进功耗欺骗）**：主镜像（甜点预设版）默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` + `PL1 Ovrd = 启用`（`Auto`，即 `1.2x / 1.4x` 出厂熔丝 TDP）+ `PL1 Tau = 56s` + `C0/C1` + `SVID = 启用`（不开功耗欺骗）**，兼顾全仓 **117 款** X99 主板（116 款 `v5.6`，技嘉 M.I.T. 专板保持 `v5.5`）的日常满载性能与真实 HWiNFO 功耗读数；**`_DEF` 伴随版保留 `0 mV` 且默认关闭 `超频功能总开关`（114/116，启用前驱动跳过 `ApplyPowerLimit` 等写入并保留原厂功耗墙）**。实扫全仓 **116/116 份** `*_DEF_8M.bin` 中 `长期功耗限制手动指定` 原值均为 `1（启用）`、`PL1/PL2 = 0`、`Tau = 1s`（115/116，仅 `I9TGUIZH_DEF_8M.bin` 为 `0`），因此手动开启 `超频功能总开关` 后默认按 **`1.2x / 1.4x TDP`** 写入；若想严格跑 **`1.0x / 1.2x TDP`**，须手动将 `长期功耗限制手动指定` 改为 **`禁用`**。
> - **想跑出同等甚至更高的满载频率**：按下方参数自主选择档位即可——① **日常甜点**：只调负压（降温又提频，读数准确）；② **进阶解软墙**：负压 + 手动调高 `PL1/PL2` 与 `长期功耗时间窗口 (56s)`；③ **发烧破熔丝硬墙**（供电散热过硬时）：将 `SVID 调压通信支持` 设为 **`禁用`**，即开启与 `S3TurboTool` 同源的 `PowerCut` 功耗欺骗，随时可关、清 CMOS 即回退。
> - **顺带区分**：本固件内置的 `A134S3Pei` 是 **“S3 睡眠唤醒后自动恢复鸡血/负压”** 的 32 位 PEI 驱动，并非社区 `S3TurboTool`。

全仓 SnowMod 固件已统一将顶栏 `IntelRCSetup` 规范译为 **`Intel 平台设置`**，且右栏首行均置顶 **`[Original English Name]`** 英文原名对照。**`Intel 平台设置` 一级列表中超频子菜单入口本身即名为 `超频功能总开关`（`[OverClocking Feature]`，按 Enter 进入 `超频设置` 子页，首项开关亦为 `超频功能总开关`）**。所有调优项均位于 **`Intel 平台设置`** 下，建议按 **“先降压治本 → 再按供电能力放宽功耗与时间窗口 → 最后视需决定 SVID”** 的顺序调节：

> 🔓 **不锁倍频 CPU 用户（E5-1650/1660/1680 v3、i7-5xxx/6xxx）**：请勿直接套用下表 E5-2600 v3 的 `-50 ~ -65 mV` 大负压起步值，请直接展开下方 [**不锁倍频 CPU 超倍频设置指南**](#step-2-unlocked-oc)。

| 精确中文菜单路径（`Intel 平台设置 → ...`） | 默认值 | 推荐起步 / 范围 | 作用与安全提示 |
| :--- | :--- | :--- | :--- |
| `超频功能总开关（超频设置） → 超频功能总开关`<br>`[OverClocking Feature]` | **`启用`**（已默认） | 保持 `启用` | 全核鸡血与三路调压总闸门；排障时设为 `禁用` 可一键回退原厂调度 |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频`<br>`[Core Max OC Ratio]` | `0`（自动满血） | `0` 或手动限频（如 `36`） | `0` 自动解锁全核最高睿频；想更凉快静音可直接填较低倍频 |
| `超频设置 → 处理器核心 (Core) → 核心电压偏移 / 偏移符号`<br>`[Core Voltage Offset]` | 甜点预设版 **`30` / `[-]`**（`_DEF` 为 `0`） | E5-26xx v3 建议 **`50` ~ `65`** / **`[-]`**<br>（保留 OC Mailbox `<= 1000 mV` 防溢出保护） | **最优先调节**。直接降低真实功耗与发热；锁倍频 E5-26xx v3 仅支持 **`[-]`** 负压（`[+]` 会被跳过），不锁倍频 XE / 16xx v3（`ocBins == 7`）已支持 `[+]` 正压与固定电压 Override |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频`<br>`[CLR Max OC Ratio]` | `0`（自动上限） | `0` 或 `28` / `29` | 大容量四通道内存高负载下退 1~2 档更稳（微码旁路后带宽异常亦可调至 `27–28`） |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号`<br>`[CLR Voltage Offset]` | 甜点预设版 **`20` / `[-]`**（`_DEF` 为 `0`） | E5-26xx v3 建议 **`35` ~ `45`** / **`[-]`**<br>（保留 `<= 1000 mV` 防溢出保护） | 缓存与内存控制器不宜降压过猛，建议比核心负压保守 `10–20 mV` |
| `超频设置 → 非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移`<br>`[Uncore Voltage Offset]` | **`0` / `[-]`** | `0` 或 **`20` ~ `30`** / **`[-]`** | 可选项；若零售 CPU 步进屏蔽 SA 域，驱动会自动安全跳过；高频/四通道内存不稳时先归 `0` |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗限制 (PL1) / 短期功耗限制 (PL2)`<br>`[SOCKET RAPL Config]` | 甜点预设版 **`0`（`1.2x / 1.4x` TDP）**<br>`_DEF` 见说明 | 按供电保持 `0` 或填目标瓦数<br>（上限钳位 **`300W / 350W`**） | 甜点预设版已默认启用 **`长期功耗限制手动指定`** (`[Long Pwr Limit Ovrd]`)，故 `Auto` 自动按 **`1.2x / 1.4x TDP`** 运行；`_DEF` 116/116 原值亦为 `1（启用）`（总开关关闭时跳过写入，手动开启总开关后改 `禁用` 才是 `1.0x / 1.2x TDP`） |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗时间窗口`<br>`[Long Dur Time Window]` | 甜点预设版 **`56`**（`56s`）<br>`_DEF` 为 `1`（`1s`，115/116） | 可调 **`1–56`** 秒<br>（弱供电板可改回 `1`） | **仅改大 PL1/PL2 不改时间窗口仍会迅速回落**；拉至 `56s` 可大幅抬高 FPU / AVX2 频率，同时升温更快（硬件按 SKU 上限钳制） |
| `高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR`<br>`[MSR 0x601]` | 默认不改 | 按需 **`启用`**（步进 `0.125 A`） | 不锁倍频 CPU 重载超频可拉高电流限制 (TDC)（驱动钳位 `<= 2040` 即 `255 A` 防 POST `92`）；**注意 VRM 散热，勿关 `FIVR 故障保护`！** |
| `超频设置 → SVID / FIVR 供电 → SVID 调压通信支持`<br>`[SVID Support]` | **`启用`** | 日常 **`启用`**<br>进阶破熔丝墙可 **`禁用`** | 设为 `禁用` 即由 `A134C001` 直发 PowerCut（`0x8000079A`）屏蔽 SVID IMON 上报，解除 E5 v3 熔丝墙（软件功耗读数会失真，功耗墙失效、仅靠温度墙限制）；冷启首次返回 `CC=0x07` 时会自动热复位额外重启一次（保存退出 BIOS 重启时，刚看到开机 Logo 或还没看到就会自动再重启一次，属正常现象，含单次防死循环保护） |
| `高级电源管理配置 → CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告`<br>`[CPU C State Control]` | 甜点预设版 **`C0/C1`** / `禁用` / `禁用` | E5 v3 保持默认；**E5 v4 将 `C6 报告` 改为 `启用`** | **E5 v3 建议默认禁 C3/C6**（单板实测 `E5-2696 v3` 开 C6 在 Windows 高性能下曾冻屏，不同体质/主板可能存在差异）；**E5 v4 无鸡血，需要开 `CPU C6 报告` 让空闲核休眠才能跑满单核/双核睿频**（`封装 C 状态` 保持 `C0/C1`，不稳再改回禁用） |

> [!NOTE]
> **不同品牌 / 原厂基底的菜单入口与细节差异说明**
> - **电源管理与 RAPL 入口位置**：绝大多数华南、精粤、科脑、劲鲨主板中，`高级电源管理配置` 直接位于 **`Intel 平台设置`** 一级列表下；少数早期底包（或沿用原汉化底包的型号，如早期昂迅 `X99-XD3`）可能归在 `处理器配置` 下或写作 `电源管理配置`，只需对照右栏首行 **`[Advanced Power Management Configuration]` / `[SOCKET RAPL Config]`** 即可快速定位。
> - **ReBAR 独立开关的有无与例外机型（`高级 → PCI 子系统设置`）**：
>   - **双开关原生基底**（华南 TF V3.0 / TF V6.0 / T8 V6.0 / AD3 V3.0、精粤 TI D3 PLUS / X99M-PLUS D4 V5.X、昂迅 XD3 / P3 / A3 V1.2、科脑 ZX-X99D3 V2.0 / EV3 V2.0 等）：同时可见 `大于 4G 地址解码` 与 `显存智取支持 (ReBAR)`。
>   - **单开关绑定原生基底**（华南 AD3 10 相版 / QD4 / F8 V5.0 / T8 V2.0、精粤 X99M-PLUS D3 V4.0 & V4.1 / D4 V4.1、昂迅 DD41、科脑 EV3 V1.51、劲鲨 8D3 / D8I+ 等）：原厂菜单表无独立 ReBAR 控件，原生 ReBAR 已直接绑定至 **`大于 4G 地址解码`**，下方无独立 ReBAR 选项属正常设计。
>   - **外挂 `ReBarDxe` 例外机型**：**`科脑 EV3 V1.23`**、**`火神革命 PF7` 原版**（`PF7ZH`）、**`超微 X10DRi`**、**`PASN I9T V1.3`**、**`PASN GAMER I9T V1.3 GUI`**、**`华擎 X99 Extreme3`** 与 **`技嘉 GA-X99-UD4`** 采用 `ReBarDxe + ReBarState.exe`（清 CMOS 后需在系统内重跑工具；`PF7ZH_NATIVE` 亦为原生单开关绑定）。
> - **C-State 与 S3 唤醒默认值**：v5.6 甜点预设版（含技嘉 `v5.5` 专板）已统一默认 `封装 C 状态限制 = C0/C1 状态` 并关闭 C3/C6 报告以提升 E5 v3 负压稳定性与低延迟；**使用 E5 v4（Broadwell-EP）时请将 `CPU C6 报告` 改为 `启用`**（`封装 C 状态限制` 保持 `C0/C1` 即可）以免单核/双核睿频被锁死在全核上限。支持 S3 的主板已在 `高级 → ACPI 电源设置 → ACPI 睡眠状态`（`[ACPI Settings]` / `[ACPI Sleep State]`）默认开启 `S3 (挂起到内存)`，唤醒时由 `A134S3Pei` 自动恢复全部睿频、负压与功耗墙状态。
> - **双路主板同步边界**：双路型号（华南 F8D 系列 / T8D V2.4、精粤 8D3、昂迅 2D3 V1.02 & V1.0 / DD31 / DD41、劲鲨 X99 V1.0）菜单路径与单路一致，**只需在 BIOS 中设置一次**，伴随驱动（`*MpAll`）会自动将**全核睿频、动态北桥、IA/CLR/SA 三路负压与 PL1/PL2/Tau** 同步应用到 Socket 0 与 Socket 1 两颗 CPU；双路平台满载功耗较高，**不建议关闭 SVID**（当前 `*MpAll` 亦仅同步倍频、负压与功耗墙，不含 SVID 功耗欺骗同步，且 `A134S3Pei` 仅在 Socket 0 上执行）。
> - **少数保留原厂 `PpmInitialize` 的主板**：华南 `X99-QD3` / `X99-QD4`、科脑 `X99D4M4`（`V1.11` / `V1.13`）、昂迅 `X99M-DM3 V3.2` 为避免特定基底锁频 `1.2 GHz` 或重启循环保留了原厂 `PpmInitialize`，功耗墙表现请以进系统后 HWiNFO 实测为准。

<a id="step-2-unlocked-oc"></a>

<details>
<summary>🔓 <strong>不锁倍频 CPU（E5-1600 v3 / i7-5xxx / 6xxx）超倍频设置指南</strong>（点击展开）</summary>

具体主板固件是否已解锁超频双门防灰显、预置 `A134C001 v5.6` 调压及 `PCU CSR` 功耗墙同步，请以对应主板目录 README 与右栏 `[本固件]` 批注为准。

- **适用（不锁倍频，可超倍频）**：
  - **Xeon E5-1600 v3 部分型号（Haswell-EP）**：如 `E5-1650 v3`、`E5-1660 v3`、`E5-1680 v3` 等。
  - **桌面级不锁倍频型号（Haswell-E / Broadwell-E）**：如 `Core i7-5820K`、`5930K`、`5960X` 及 `6800K`、`6850K`、`6900K`、`6950X` 等（实际可调项与兼容情况以对应主板固件与微码支持为准）。
- **不适用（锁倍频，无法拉高倍频）**：`E5-1620 v3` / `E5-1630 v3`（默认锁倍频）、**`E5-1600 v4`**（Broadwell-EP 原生锁倍频且已封死 OC Mailbox 接口）、**`E5-2600 v3 / v4`**（全系锁倍频）。

#### 1. 核心超倍频与总线设置（`Intel 平台设置 → ...`）

| 菜单路径 | 建议设置 | 说明 |
| :--- | :--- | :--- |
| `超频功能总开关（超频设置） → 超频功能总开关`<br>`[OverClocking Feature]` | 保持 **`启用`** | 超频与调压总开关，甜点预设版通常已默认开启 |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频`<br>`[Core Max OC Ratio]` | 先比默认全核睿频高 **1~2 档**（如 `38`~`40` 起步） | 默认 `0` 为自动睿频上限；超频直接填目标倍频，稳定后再逐档 `+1` 摸体质上限 |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频`<br>`[CLR Max OC Ratio]` | **`0`**（自动）或略低于核心（如 `28 ~ 30` 起步） | 环形总线倍频略低于核心更稳；高核数型号或四通道内存高负载不稳时可退 1~2 档 |
| `XE 倍频限制`（若在电源/处理器子菜单中可见）<br>`[XE Ratio Limit]` | 各核同步设为目标倍频 | 仓库已解锁该隐藏项；若单拉 `Core Max OC Ratio` 后进系统频率仍被卡住，检查 `1-Core ~ N-Core`（按实际核心数 4/6/8/10 核）是否一并放开 |

> 部分主板固件（如黑金刚 `X99 Ultra D4` / `X99Ultra-D3`、梅捷 `X99E-D3` 等）已专门处理 **`反向 Overclocking Lock = 1`**。若在菜单里看到 `[Overclocking Lock]`，请先看右栏 `[本固件]` 批注并保持固件默认值，不要随意反改，以免把倍频锁死。

#### 2. 电压与功耗墙差异要点（与 E5-2600 v3 鸡血不同之处）

1. **电压偏移先全部保持 `0`**：超倍频高于原厂默认频率，直接套用 E5-2600 v3 的 `-50 ~ -65 mV` 负压很容易蓝屏或不开机。建议先在 `Core / CLR / Uncore` 全保持 `0` 用默认自动电压摸清体质上限；若满载稳定但温度偏高，再确认符号为 **`[-]`** 后小幅微调（如 `-15 ~ -30 mV`）。`v5.6` 已为不锁倍频 XE / E5-16xx v3（`ocBins == 7`）支持 **`[-]` 负压、`[+]` 正压偏移（如 `+20 ~ +50 mV`）与固定电压 `Override`**，加压冲频时请紧盯 CPU 与 VRM 温度（若旧版 `v5.5` 专板或锁倍频 U 填 `[+]` 会被安全跳过不生效）。
2. **按核心数放宽功耗墙与时间窗口**：在 `高级电源管理配置 → CPU 封装 RAPL 配置`（`[SOCKET RAPL Config]`）确认 `长期功耗限制手动指定` 与 `短期功耗限制启用` 为 **`启用`** 后，按核心数、散热与 VRM 供电手动放宽 **`PL1 / PL2`**（例如 6 核可参考 **`160 ~ 220 W`**，8/10 核酌情上调，固件上限钳位 `300W / 350W`）；仅改大 PL1/PL2 不改窗口仍会回落，可按散热条件将 **`长期功耗时间窗口`**（`[Long Dur Time Window]`）从 `1`（1s）调大（范围 `1–56` 秒，长时满载可设 `32` 或 `56`）。
3. **`SVID` 与 C 状态**：`SVID 调压通信支持`（`[SVID Support]`）通常保持 **`启用`** 即可（放宽 PL1/PL2 后无需盲目关闭 SVID / PowerCut）；`CPU C 状态控制` 保持甜点预设版默认（`C0/C1`、`C3/C6 禁用`；若刷 `_DEF` 版且默认为 `C2`，可按需改为 `C0/C1`），避免轻重载切换掉压冻屏。

#### 3. 验证与恢复

- Haswell-EP（`E5-1600 v3` 等）进 Windows 后**先确认倍频与电压是否已生效**：已生效则无需开启微码旁路（以免增加内存延迟）；仅确认未生效时，再按上方 [**Step 3｜Windows 微码安全旁路**](#step-3-windows-microcode) 启用旁路（其他代际亦先核对是否生效再按对应主板说明处理）。
- 稳定性测试（[`鸡血超频检测.bat`](tools/鸡血超频检测.bat)、[`运行态诊断.bat`](tools/运行态诊断.bat)、Cinebench R23、AIDA64 单烤 FPU，紧盯 CPU 与 VRM 散热片温度，确认 `WHEA = 0`）与超黑后断电清 CMOS 恢复流程，直接参照上方 [**Step 4**](#step-4-stress-test) 与下方红线提示；反馈排查时请附上主板型号、CPU 型号及诊断报告或 HWiNFO 满载截图。

</details>

<details>
<summary>🔥 <strong>进阶极限参考：E5-2696 v3（18C/36T）关闭 SVID 实测（v5.6，高功耗/高发热警示）</strong>（点击展开）</summary>

> [!CAUTION]
> **高硬件压力警告**：关闭 `SVID 调压通信支持` 后，软件功耗读数会失真（仅显示几瓦），**功耗墙将失效，仅靠温度墙兜底**，整机功耗与散热/MOS 供电压力会大幅飙升。**仅限供电用料扎实、有良好风道/散热的平台尝试**，老旧或入门供电主板请保持 `SVID = 启用`，切勿盲目照抄烤机。

- **实测组合**：`v5.6` 甜点预设版 + `E5-2696 v3`（18 核 36 线程），刷完仅微调降压并关闭 SVID 即可跑满 FPU。
- **关键设置**：`Rev 0`（微码旁路开启）+ `CPU C3 报告：禁用` + `CPU C6 报告：禁用` + `SVID 调压通信支持：禁用` + `封装 C 状态保持`。
- **关于自动热重启**：在 X99 平台禁用 SVID 必须经过一次热重启才能锁存生效，v5.6 已内置单次防死循环自动热复位。**保存退出 BIOS 重启时，刚看到开机 Logo（甚至还没看到 Logo）会自动再重启一次，属于正常现象**，无需担心。
- **插座端整机功耗实测**（米家智能插座 3，含整机其余硬件与电源转换损耗）：空闲约 **`161 W`** → 单烤 FPU 全核约 `3.4 GHz` 时飙升至 **`505 W`**（净增 **`+344 W`**）；按理论估算此时 `E5-2696 v3` 的 **CPU 封装功耗大约 `260～280 W`**。

| 指标 | 单烤 CPU | 单烤 FPU |
| :--- | :---: | :---: |
| 最高频率 | **3400 MHz** | **3400 MHz** |
| 18 核同时达到的最高频率 | 3400 MHz | 3300 MHz |
| 全程有效频率中位数 | 3400 MHz | 3384 MHz |
| 56 秒后持续有效频率 | **3400 MHz** | **3390 MHz** |
| 最高温度 | 55°C | 83°C |
| 温控降频（仅靠温度墙限制） | 0/129 | 107/129 |
| 功耗超限标志 | 0/129 | 0/129 |
| 1.2 GHz 锁频 / 新增 WHEA | 0 / 0 | 0 / 0 |

*注：单烤 CPU 的 129 个满载采样点中，128 个采样点全部 18 核同时达到 `3.4 GHz`。*

</details>

> [!CAUTION]
> **供电与容错红线**
> - **严禁弱供电主板盲目拉满**：供电相数较少、无风道直吹 MOS 散热片或已老化的 X99 主板，**请保持 `长期功耗时间窗口 = 1` 与 `SVID = 启用`**（或手动限低 `PL1 / PL2` 瓦数），切勿拉长 `56s` 窗口并关闭 SVID 长时间烤机，以免烧毁主板供电。
> - **调参后无法启动**。如果只改了负压、倍频、功耗或 SVID 设置，先断电清 CMOS。若刷写后仍卡在开机自检，请按[编程器恢复步骤](#spi-recovery)处理。

<a id="step-3-windows-microcode"></a>

### Step 3｜Windows 微码安全旁路（按需执行：先看鸡血是否已生效）

> [!NOTE]
> **强烈建议先观察鸡血是否已生效**：刷入 BIOS 进 Windows 后，先用 **CPU-Z / HWiNFO** 确认全核睿频（鸡血）是否已经生效。
> - **已生效 → 无需运行** `微码开关工具.bat`（QQ 群 **小手不要抖** 等多位玩家实测反馈，开启微码旁路可能导致内存延迟升高（如由约 `71–71.9 ns` 升至 `83 ns`，增加约 `11–12 ns`）及内存读写速度下降）。
> - **未生效 → 再运行**：部分 Windows 环境会通过 `System32\mcupdate_GenuineIntel.dll` 重新注入新版微码，导致进系统后全核睿频与 OC Mailbox 调压失效，此时再运行本脚本。**E5 v4（Broadwell-EP）用户无需执行此步**。

1. **仅当确认全核鸡血未生效时**，在套件目录右键 **`微码开关工具.bat`** → **以管理员身份运行**。
2. 按提示输入 **`Y`** 启用旁路，脚本会自动利用系统同目录微软 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 原位覆盖 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限；随时可运行脚本按 **`R`** 一键无损还原）。
3. **重启电脑**使旁路生效。**严禁手动直接删除或重命名 `mcupdate_GenuineIntel.dll`**，否则 Win10/11 会触发开机蓝屏修复循环。

<a id="step-4-stress-test"></a>

### Step 4｜系统内验证与满载 / 轻载稳定性测试

1. **先确认四项基础指标全部生效**：
   - 管理员运行套件内的 [`运行态诊断.bat`](tools/运行态诊断.bat)（或 [`鸡血超频检测.bat`](tools/鸡血超频检测.bat) 读取 `SmOcSnap` 快照，以及 CPU-Z / HWiNFO64 / GPU-Z）核对：
     1. **微码状态**：BIOS 微码版本为 `0x0`；若鸡血已生效则保持原版 `mcupdate` 即可（仅未生效时才需启用旁路）；
     2. **全核睿频达标**：HWiNFO / CPU-Z 多核负载下全核倍频达到预期上限；
     3. **负压已下发**：`*A134D` / `*Dig` 诊断标志正常，HWiNFO `IA / Ring / SA Voltage Offset` 显示对应负偏移；
     4. **ReBAR 状态**：GPU-Z `Resizable BAR` 显示 `Enabled`（`_DEF` 版或无 GOP 老卡保持关闭属正常）。
   - `v5.6` 套件还附带 [`性能模式切换.bat`](tools/性能模式切换.bat)（切换 `SmPerfMode`：`全动态鸡血` / `游戏增强` / `高性能`）与 [`分线程测试.bat`](tools/分线程测试.bat)（配合 HWiNFO 共享内存采集传感器 CSV，辅助对比调优前后表现）。
2. **满载烤机测试（验证散热、VRM 与功耗设定）**：
   - 先跑 **Cinebench R23 多核**（10 分钟）观察分数与温度，再跑 **AIDA64 单烤 FPU**（15–30 分钟）。
   - 重点关注：**CPU 封装温度、主板 VRM 散热片温度（手触或红外测温）以及实际稳态全核频率**；若发现 VRM 过热或明显掉频降压，请调低 `PL1 / PL2`、`长期功耗时间窗口` 或恢复 `SVID = 启用`。
3. **轻载 / 瞬态切换 / 睡眠测试（X99 降压最容易翻车的场景）**：
   - **很多 X99 负压设定能过 FPU 满载，却在轻载待机、开浏览器/切软件瞬间冻屏或自动重启**。完成烤机后请正常使用半天以上，确认空闲待机、轻重负载切换及 S3 睡眠唤醒（支持 S3 的主板）均无异常，且 HWiNFO 底部 **`Windows Hardware Errors (WHEA)` 为 `0`**。
   - 若出现冻屏、蓝屏重启或 WHEA 报错，回 BIOS 将核心 / 环形总线负压**往回退 `5–10 mV`**（例如 `-65 mV → -55 mV`）后复测。
4. **实测打卡反馈**：全部稳定通过后，可直接复制 `运行态诊断.bat` 生成的脱敏摘要，点击上表对应主板的 **「打卡反馈」** 提交实机记录。

---

<a id="warnings"></a>

### ⚠️ 注意事项与风险提示

> [!CAUTION]
> **1. 全系 X99 主板批次与硬件核对红线（严禁盲目混刷）**
> 国产 X99 主板同一型号在不同出厂批次间，常存在供电 PWM、Super-I/O、网卡、芯片组（C612 / X99 / B85 / H81 / Q87）或内存规格（DDR3 / DDR4）换料差异。**刷写前请务必逐项核对：主板 PCB 丝印型号与版本号、内存类型（DDR3 / DDR4）、单/双路规格，以及原机 `$FID` / BIOS 日期**，严禁仅凭商品标题跨型号或跨批次混刷：
> - **同型号不同硬件批次不可互刷**：如华南 `X99-TF`（V3.0 版仅实测 V3.0 / V1.1，V1.0 / V2.0 须核对原厂底包和 `$FID`，严禁刷入 V6.0 / V7.0）、`X99-T8`（`V2.0` 与 `V6.0` 严禁互刷）、`X99-AD3`（10 相 `V1/V2` 与 6 相 `V3.0` 专用版严禁互刷）；科脑 `X99-EV3`（`V1.23` / `V1.51` / `V2.0` 基底不同）与 `ZX-X99D3 V2.0`（区分 `X99D3201` 等不同底包）；精粤 `X99M-PLUS` 需严格区分 `D3 / D4` 及 `V3.1-V4.0 / V4.1-V4.2 / V5.X` 批次。
> - **共 `$FID` 不同主板严禁混刷**：部分同厂主板共用 `$FID`（如 `G3X99916` 对应 `F8 V5.0 / T8 V2.0 / TF V3.0`；`HN368001` 对应 `T8 V6.0 / TF V6.0`；`X9MP2009` 对应精粤 `X99M-PLUS D3 V4.1 / D4 V4.1`），请务必以 **PCB 丝印型号** 与对应主板目录说明为准。
>
> **2. 刷写与备份规范**
> - 刷写第三方 BIOS 存在风险，**刷前务必完整备份原厂固件**；标注为 `⚠️ 未实机测试` 的型号强烈建议自备 CH341A 等 SPI 编程器。
> - **仅在系统能正常启动且板型支持 Windows 刷写时，优先运行对应目录下的 `一键刷写BIOS.bat` 仅刷写 8 MB BIOS 区**（不动原机 IFD / Intel ME / MAC，自带只读环境体检、8 MB 分区拦截与 SHA-256 回读校验）；刷完跨版本升级后建议断电清 CMOS 或进 BIOS 加载优化默认值并保存重启。
>
> **3. v5.6 功耗墙默认策略与供电安全警告**
> - `v5.6`（含技嘉 `v5.5` 专板）**甜点预设版（非 `_DEF` 主镜像）** 默认 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 **`1.2x / 1.4x`** 出厂熔丝 TDP 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保留 `0 mV` 且默认关闭 `超频功能总开关`（114/116，启用前驱动跳过 `ApplyPowerLimit` 并沿用原厂功耗墙，且 `Tau = 1s` [115/116]）**。注意实扫 116/116 份 `_DEF` 的 `长期功耗限制手动指定` 原值均为 `1（启用）`，手动开启总开关后若要严格跑 **`1.0x / 1.2x TDP`**，须将该项改为 **`禁用`**。供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板建议优先将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd` 或使用 `_DEF` 版（保持总开关关闭），严禁盲目拉高瓦数或关闭 SVID 长时间烤机，以免烧毁供电！

<a id="rebar-compat"></a>

### 🖥️ 显卡 Resizable BAR 与纯 UEFI（默认关闭 CSM）兼容性说明

> **版本选择建议**：
> - **仅限已确认系统盘为 GPT 分区（纯 UEFI 引导）+ 显卡支持 UEFI GOP 且兼容 Above 4G/ReBAR**：可刷入**甜点默认主版本**（开箱即开启纯 UEFI + 原生 ReBAR + 优化甜点设置）；
> - **MBR 系统盘（传统 Legacy 引导）必选 `_DEF`！** 显卡不支持 UEFI GOP / ReBAR（如 R9 390 等老卡/矿卡），或不确定自己分区表/显卡是否支持时，**必须优先刷入“保持原厂默认设置”的 `_DEF` 伴随版本**（`*_DEF.ROM` / `*_DEF_8M.bin`，保留原厂 CSM 等出厂默认配置），确保安全亮机进系统后再按需调整。

如遇 **开机黑屏** 或 **GPU-Z 显示 ReBAR 关闭**，请先按以下两张表排查显卡与系统条件，**切勿误判为主板 BIOS 未生效**：

#### 1. 哪些显卡不支持 Resizable BAR？

> **硬性前提**：Resizable BAR 必须同时满足 **`CSM = 禁用`** + **`大于 4G 地址解码 = 启用`** + **GPT 分区纯 UEFI 引导** + **显卡硬件与 VBIOS 支持**。**只要在 BIOS 中手动打开了 CSM，GPU-Z 就必然显示 `Resizable BAR: Disabled`**（点开 GPU-Z 的 `Resizable BAR` 按钮可查看具体哪一项为 `No`）。

| 品牌 | 典型型号与说明 | 支持情况 |
| :--- | :--- | :--- |
| **NVIDIA** | **RTX 20 系及更老全系**（Turing `RTX 20xx / GTX 16xx`、Pascal `GTX 10xx`、Maxwell `GTX 9xx` 等）；**矿卡 / 计算卡**（如 **CMP 30HX / 40HX / 50HX**、`P106 / P104 / P102`、`Tesla P40 / M40` 等）——此类显卡 VBIOS 本身无 ReBAR 能力，GPU-Z 会提示 BIOS/VBIOS 不支持，属显卡自身限制 | ❌ 不支持 |
| **NVIDIA** | **RTX 30 系首发早期批次**（如部分早期 RTX 3060 Ti / 3070 / 3080 / 3090）需先刷卡厂官方新版支持 ReBAR 的 VBIOS；**RTX 3060 / 40 / 50 系**出厂原生支持 | ⚠️ 需升级 VBIOS |
| **AMD** | **RX 6000 / 7000 / 9000 系（RDNA 2+）** 原生完整支持；**RX 5000 系（RDNA 1）** 需较新驱动与 VBIOS | ✅ 原生支持 |
| **AMD** | **RX 400 / 500 系（Polaris，如 RX 580）与 Vega** 依赖具体卡厂 VBIOS（部分原厂卡可开，大量矿卡改版 VBIOS 不支持）；**R9 300 / HD 7000 及更老架构**不支持 | ⚠️ 视卡而定 / 不支持 |
| **Intel** | **Arc A / B 系列（锐炫独显）** 原生支持且高度依赖 ReBAR，开启后性能提升显著 | ✅ 强烈推荐开启 |

#### 2. 哪些显卡 / 环境在纯 UEFI（关闭 CSM）下容易开机黑屏？

| 常见类型 | 典型例子 | 现象与原因 | 处理建议 |
| :--- | :--- | :--- | :--- |
| **无 UEFI GOP 的老显卡** | GTX 600 / 早期 GTX 700（如 GTX 650/660/760）、早期 HD 7000 / R7 / R9 | 仅含传统 Legacy VBIOS，关闭 CSM 后无 UEFI 显示输出 | 用 [SPI 编程器](#spi-recovery)恢复对应主板的完整 `*_DEF.ROM` 或原机整片备份 |
| **矿卡 / 魔改 VBIOS 卡** | **CMP 30HX / 40HX / 50HX**、`P106 / P104`、刷过挖矿/魔改 VBIOS 的 RX 470/570/580/590 或魔改显存卡 | VBIOS 缺少、精简或损坏了 UEFI GOP 模块（部分矿卡本身无显示输出接口） | 先确认显卡有显示接口，可用支持 GOP 的显卡排查。仍无法启动时，用 [SPI 编程器](#spi-recovery)恢复完整 `*_DEF.ROM` 或原机整片备份 |
| **双卡混插（亮机卡 + 算力卡）** | **AMD 亮机卡 + CMP 40HX / P104 等无头算力卡** | 若算力卡插在第一条主 PCIe x16 槽（优先初始化），纯 UEFI 关 CSM 下常找不到有效 GOP 输出导致黑屏；即使亮机，在 GPU-Z 中也表现为 **AMD 亮机卡 ReBAR 正常开启、40HX 提示 BIOS 原因关闭** | **将带 UEFI GOP 的 AMD/N 卡亮机卡插在第一条主 PCIe x16 槽，40HX 等算力卡插副槽**；仅单卡环境或副卡本身兼容时保持 CSM 禁用即可；40HX 提示 BIOS 原因属显卡自身 VBIOS 不支持 ReBAR，非主板故障 |
| **DP 固件老旧的 N 卡** | GTX 700 / 900 / 10 系（Maxwell / Pascal）及极少数早期 20 系，使用 **DP 1.3/1.4 线** | 关 CSM 下 DP 口黑屏（看不到 BIOS Logo），但 **HDMI 口正常** | 先改插 **HDMI / DVI 线** 进系统，运行 NVIDIA 官方 [DisplayPort Firmware Update Tool](https://www.nvidia.com/en-us/drivers/nv-uefi-update-x64/) 升级显卡 DP 固件；完整步骤见[门户排障教程](https://snow930.github.io/guides/04-troubleshooting-recovery/) |
| **MBR 传统分区系统盘** | 旧机迁移过来的 Legacy + MBR 分区 Windows 系统 | 关 CSM 后找不到 UEFI 启动项，直接进 BIOS 或黑屏无引导 | 能进 BIOS 时先关闭 4G/ReBAR，再开启 CSM，设存储为 Legacy。仍无法启动时按[编程器恢复步骤](#spi-recovery)处理 |

> **刷完黑屏或卡 POST 代码，无法启动时**，按[整片恢复步骤](#spi-recovery)核对 MD5，用 SPI 编程器写入匹配的完整镜像或原机整片备份，回读一致后断电清 CMOS。

> [!WARNING]
> **避免中文 BIOS 乱码（使用 `_DEF` 版或开启 CSM 时必看）**：**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**！当同时启用 `CSM`、`Video = Legacy` 与 `Above 4G` 时，现代 UEFI 显卡的 64 位显存 BAR 会映射到 4 GB 以上地址空间，导致传统 VBE 初始化失败并回退到 80×25 纯文本模式，使中文 BIOS 界面变成满屏乱码/问号。若现代显卡需开启 4G/ReBAR，请直接刷入甜点预设版并断电清 CMOS，或在 BIOS 内严格按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 并保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。如已误设导致乱码，断电并短接清除 CMOS 即可恢复。

---

<a id="power-limit-deep-dive"></a>

## ⚡ 深度原理：E5 熔丝功耗墙、动态北桥与社区“一键鸡血”对比

不少用户在接触 X99 魔改固件时会有一个疑问：既然 E5-2600 v3/v4 的 TDP 写死在 CPU 熔丝里，单纯拉高 BIOS 功耗墙并不能直接突破上限，那国内社区流行的“一键鸡血”、各类“功耗欺骗”以及常说的“动态鸡血”究竟是怎么工作的？与 **SnowMod-X99BIOS** 的方案又有哪些区别？

### 1. 底层原理：为什么只拉高 `PL1 / PL2` 破不了熔丝墙？

Haswell-EP（E5 v3）和 Broadwell-EP（E5 v4）采用**片内集成调压器（FIVR）**架构。主板 VRM 提供单一主输入电压 `VCCIN`（约 1.8V–1.9V），并通过检流电路将输入电流汇总为 `IMON` 信号，经由 **SVID** 总线实时汇报给 CPU 内部的电源控制单元（PCU）。PCU 算出封装功耗后，会同时对照两道上限：

- **软上限**：BIOS 或系统写入 `MSR 0x610`（及 MMIO / PCU CSR）的 `PL1 / PL2`。
- **硬上限**：出厂烧死在 CPU 硅片熔丝里的 **Fused TDP**（例如 E5-2696 v3 为 145W）。

对于锁频的 E5-2600 v3/v4，PCU 在稳态负载下遵循软硬取严原则。单纯在 BIOS 里把 `PL1 / PL2` 拉到 `220W / 250W` 甚至 `4095W`，只能解除主板原厂 BIOS 较保守的软墙，无法直接突破 CPU 熔丝硬墙；一旦跑 AVX2 或 FPU 满载，真实功耗撞上熔丝 TDP，CPU 依然会降频。

### 2. 国内社区最流行的“一键鸡血”是怎么做的？

国内贴吧、B 站和各类工具箱里流传的“一键鸡血”，大幅降低了 E5 v3 解锁全核睿频的上手门槛。它的底层做法通常是把 **“解锁全核睿频 + 固定降压 + CPU 侧功耗欺骗”** 打包进同一套流程：

1. **移除微码暴露接口**：删除 BIOS 里的 `06F2` 微码（部分 Windows 环境还需按需屏蔽 `mcupdate_GenuineIntel.dll`），使 Haswell-EP 保留未封堵的 OC Mailbox（`MSR 0x150`）接口（该接口的电压控制机制详见 [Plundervolt 论文](https://plundervolt.com/doc/plundervolt.pdf)）。
2. **注入固定降压驱动**：注入预编译、参数预设好的 PEI 或 DXE 驱动（早期常见写死 `-50mV/-70mV` 的现成 `.ffs`，后来演进为用 [S3TurboTool](https://miyconst.github.io/hardware/cpu/intel/2023/11/18/tbu-s3turbotool.html) 替换 `PchS3Peim` 或追加 DXE 驱动，或通过 [Mi899](https://github.com/miyconst/Mi899) 刷入预制鸡血 BIOS）。
3. **配合开启 CPU 侧 SVID/FIVR 功耗欺骗**：即 [freecableguy/v3x4](https://github.com/freecableguy/v3x4) 中的 `PowerCut`，在 [S3TurboTool 文档](https://github.com/Koshak1013/HuananzhiX99_BIOS_mods/blob/master/README.md) 中常被称为 `SVID/FIVR bug`。其原理是禁用 CPU 的动态 SVID 遥测，让 PCU 读不到真实高功耗，从而绕过熔丝 TDP 触发的降频；部分早期偏激进的版本（如 [v3x4 Releases 中的 `pc1.9v` 变体](https://github.com/freecableguy/v3x4/releases)）还会同时启用固定 `1.90V` 的 `VCCIN`。
   - **冷启首启 `CC=0x07`（`OC_MB_REBOOT_REQUIRED`）与自动热复位机制**：Haswell-EP（`0x306F2`）在断电冷启后的首次开机向 `MSR 0x150` 命令 `0x13` 写入 `0x8000079A` 禁用 SVID 时，PCU 会暂存低 12 位目标但不会立即置位 `bit31`，并固定返回完成码 **`CC=0x07`**（`OC_MB_REBOOT_REQUIRED`），必须再经历一次**热复位（Warm Reset）**锁存后才会在后续启动真正生效（且生效后可跨连续暖重启保持）。若仅停留在第 1 启，不仅功耗读数仍为几十瓦、禁用未生效，还会留下 `0x12 = 0x0000079A` 的半生效状态。`A134C001` 现已内置**单次防死循环自动热复位**：冷启 POST 收到 `CC=0x07` 时，先写入 1 字节非易失 NVRAM 守卫变量 `SmSvidRst = 1` 并立即回读核验（写入或回读失败则拒绝复位），确认 `ResetArchProtocol` 就绪后（未就绪则延后至 `EndOfDxe`）调用 `ResetSystem(EfiResetWarm)` 自动热复位额外重启一次（保存退出 BIOS 重启时，刚看到开机 Logo 或还没看到就会自动再重启一次，属正常现象），断电冷启开机一次即可完成 SVID 禁用；第 2 启会立即将 `SmSvidRst` 清零并置位诊断位 `0x00040000`（`SVID_WARM_RESET_DONE`），即使第 2 启仍异常返回 `CC=0x07` 也绝不会再次复位，彻底杜绝重启死循环。

至于社区偶尔提到的另外两种“功耗欺骗”：通过 BIOS 改写主板 PWM 的 **IMON 斜率/偏移量**，主要适用于采用可编程数字 PWM 的大厂主板，在国产 X99 主板（PWM 型号较杂且不同批次可能换料）上较难做通用适配；而直接动烙铁改主板检流电阻的硬改方案，在普通玩家社区里几乎很少见。

### 3. 顺带厘清：社区常说的“动态鸡血”到底指什么？

中文 X99 社区里常说的“动态鸡血”，绝大多数时候核心指的是**动态北桥（Dynamic Uncore / Ring）**，即对 `MSR 0x620`（`MSR_UNCORE_RATIO_LIMIT`）的不同处理方式：

- **早期定频北桥（Static Uncore）**：写 `MSR 0x620` 时把 Uncore 的 `Min Ratio` 和 `Max Ratio` 一起锁死在最大值（如 `0x1E1E`）。优点是内存与 L3 延迟最低，但待机功耗偏高；且满载时北桥会与核心争抢 Package TDP，反而容易把核心全核睿频顶下来。
- **动态北桥（Dynamic Uncore）**：保留 `Min` 在 `12x`（`0x0C` / 1.2GHz）附近、只把 `Max` 拉高，让北桥频率随负载动态升降——轻载/待机时回落到 1.2GHz 附近显著降低功耗与发热；重载/烤机时不死磕最高北桥频，给核心让出更多功耗墙余量，往往能让全核睿频稳得更高。

由于社区叫法并不完全统一，“动态鸡血”有时也会顺带涵盖另外两层含义：**保留 EIST / C-States 的动态变频**（待机能降频、满载全核拉满，区别于定频锁核）以及 **Offset 动态降压**（保留 PCU 调压曲线并施加负向偏移，区别于定压 Override）。**SnowMod-X99BIOS 的“全动态”默认同时兼顾这三层机制**，并在本仓库文档与方案说明中明确区分标注为 `动态北桥 (Dynamic Uncore)` 与 `Offset 动态负压`。

### 4. 传统“一键鸡血”的不便之处与 SnowMod-X99BIOS 的改进

从底层破墙机制来看，SnowMod-X99BIOS 的 `A134C001.efi` 同样基于 Haswell-EP 的 `MSR 0x150` 接口，但传统一键鸡血在日常使用和多板维护上有几个比较明显的不便之处，这也是本方案重构交互和架构的原因：

- **降压参数固化在驱动里，微调与容错不太方便**
  传统方案多把降压幅度和驱动一起打包写死，遇到体质偏紧的 CPU 时，若预设降压过低导致不开机或蓝屏，无法在 BIOS 里直接回调，往往需要重新打包刷写甚至借助编程器恢复。本方案将 **IA（核心）、CLR（缓存/环形总线）、SA（系统代理）三路 Offset 电压偏移** 全部开放到双语 IFR 菜单中（锁倍频 E5-26xx v3 仅支持 `[-]` 负压；`v5.6` 对不锁倍频 `ocBins == 7` 亦开放 `[+]` 正压与定压 `Override`），先通过降压从物理上降低真实功耗与发热（$P \propto C \cdot V^2 \cdot f$），调得过激时清 CMOS 即可恢复。
- **各项机制打包在一起，缺少独立控制与状态区分**
  不少二次流转的成品鸡血包并未标明内部参数细节（如是否锁死定频北桥、是否启用固定高压 `VCCIN`），用户较难预判待机功耗表现，也容易遇到 S3 睡眠唤醒后状态不一致的问题（连 [ThrottleStop](https://www.techpowerup.com/download/techpowerup-throttlestop/?version=7.4) 也专门为此加入了唤醒后自动重开 PowerCut 的机制）。本方案将 **动态北桥（Dynamic Uncore）+ 三路 Offset 降压（治本）+ IFR 可配 `PL1 / PL2` 与 PCU CSR `0x0A0040E8/EC` 功耗墙同步（兼容 E5-1600 v3）+ Haswell-EP `PowerCut`（`MSR 0x150` `0x80000013`）** 清晰分层，并在已验证主板与众测主板间做好驱动版本隔离，兼顾多款国产主板的通用性与稳定性。
- **单点解锁之外，平台级体验仍需自行补齐**
  传统一键工具主要聚焦删微码与注入鸡血驱动，而本方案在同一套固件中一并整合了中英对照批注菜单、原生 ReBAR、IIO MMIO 大显存资源分配，以及刷写前的强制备份与校验流程，减少反复拆包拼凑的成本。

### 5. 方案横向对比

| 维度 | SnowMod-X99BIOS（本方案） | 社区主流“一键鸡血”包 | 大厂 BIOS 改 IMON 欺骗 |
| :--- | :--- | :--- | :--- |
| **核心原理** | 动态北桥 + 三路 Offset 负压 + 可配软墙 + CPU 侧 `PowerCut` | 删微码 + 固定降压驱动 + SVID/FIVR 欺骗 | 改写数字 PWM 的 IMON 斜率 / 偏移 |
| **北桥策略** | **默认动态北桥（Dynamic Uncore，`MSR 0x620`）** | 视具体驱动而定（部分早期包锁死定频北桥） | 不涉及北桥策略 |
| **E5 v3 表现** | 全核满血 + FPU 不降频，待机与满载发热更低 | 可全核满血，参数固定 | 有效（仅限支持的数字 PWM） |
| **E5 v4 表现** | 无法破熔丝墙（OC Mailbox 已封死） | 无法破熔丝墙 | **有效**（依赖特定大厂主板） |
| **国产 X99 通用性** | **极高**（纯 CPU 寄存器，不挑 PWM） | 高（但驱动版本与参数组合较杂） | **极低**（寨板 PWM 杂且常换料） |
| **可调性与容错** | **BIOS IFR 实时可调，清 CMOS 即恢复** | 参数写死在驱动内，不稳需重刷或用编程器 | 依赖隐藏菜单，设错易不开机 |
| **功耗读数与保护** | 开 `PowerCut` 后读数失真；不破坏硬件 OCP | 含 `PowerCut` 时读数失真；固定 `VCCIN` 待机功耗偏高 | 读数按比例缩水；保留硬件 OCP |

> [!CAUTION]
> **⚡ 供电与散热安全警告（v5.6 必读）**
> 1. **`PL1 时间窗口 (Tau)` 与 `SVID` 烤机烧供电风险**：`v5.6`（含技嘉 `v5.5` 专板）甜点预设版默认已开启 `PL1 Ovrd`（`1.2x / 1.4x TDP`）与 `56s` 时间窗口，可让 FPU / AVX2 满载频率显著提高、整包功耗大幅飙升。**供电散热较弱、机箱无风道直吹供电或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 改回 `1s`、关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高功率或关闭 SVID 通信长时间满载烤机，否则存在烧毁主板供电（MOS / 电感）的风险！**
> 2. **安全建议**：普通风冷或老旧/入门 X99 主板建议保持 `SVID = 启用`，并在良好供电风道下配合负压降压循序渐进测试。
> 3. **关于 E5 v4（Broadwell-EP）与读数**：Intel 已在 v4 上从微码与硬件层面封死了 OC Mailbox 接口，**无论是本方案还是社区一键鸡血，都无法靠通用 BIOS 寄存器破解 v4 的熔丝功耗墙**；开启 `SVID 禁用 / PowerCut` 后 AIDA64 / HWiNFO 封装功耗读数会失真，此时**主板 VRM 的相数、MOS 规格与散热风道就是实际上的功耗上限**。

---
## ❤️ 支持项目 | Support This Project

如果本项目对您有所帮助，欢迎自愿支持项目的持续维护。赞助将用于固件研究、硬件测试、兼容性验证、中英对照文档完善及后续维护。

<p align="center">
  <a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/爱发电-Afdian-946CE6?style=for-the-badge" alt="爱发电"/></a>
</p>

### 微信支付 | WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="微信支付赞助二维码"/></p>
<p align="center"><sub>扫码自愿支持项目 / Scan to support voluntarily</sub></p>

**所有 BIOS 文件及项目资源均免费开放。赞助完全自愿，不与下载权限、服务承诺或特殊权限绑定。**

详细支持方式：[docs/SUPPORT.md](docs/SUPPORT.md)。


## 📄 开源协议与免责声明

### 1. 开源协议与版权边界
* **本项目原创及修改部分**：本仓库中的自研/定制 EFI 驱动配置、IFR 菜单修改、中英对照与批注界面补丁、一键刷写批处理脚本（`*.bat`）及配套文档，均基于 **[MIT License](LICENSE)** 开源。
* **第三方与原厂组件**：各主板原厂固件基底（`原厂底包/` 目录及 ROM 中的原厂模块）、Intel CPU 微码（Microcode）、Intel Management Engine（ME）固件、Intel Flash Programming Tool（FPT）及第三方开源工具（如 `ReBarDxe` 等）的版权归各自原厂及原作者所有，仅作技术研究、硬件兼容性修复与个人学习用途提供，不包含在本项目的 MIT 授权范围内。

### 2. 二次修改与引用规范
欢迎社区开发者、UP 主及折腾爱好者基于本项目进行二次修改、适配新主板或研究学习。根据 **MIT License** 要求，二改分发时请遵守以下约定：
1. **保留版权与协议**：在二改仓库或发布包的显眼位置（如 `README` 或 `LICENSE` 文件中）保留原仓库名称（**SnowMod-X99BIOS / Snow X99**）、原作者署名（**snow930**）及 MIT 许可声明。
2. **标注修改内容与出处**：若基于本项目的 SimSun 16px 点阵字库、IFR 菜单、一键刷写脚本或定制驱动进行二次开发并公开发布，请注明修改自本项目并附上原仓库链接：`https://github.com/snow930/SnowMod-X99BIOS`。
3. **非商用与防倒卖提示**：本项目免费开源初衷是服务广大 X99 玩家；若发现有人直接搬运本仓库固件用于闲鱼/淘宝等平台有偿代刷或倒卖，请玩家注意甄别，切勿上当。

### 3. 硬件风险与刷写免责声明
> ⚠️ **使用前请务必阅读以下风险提示：**
1. **刷写风险自担**：刷写第三方修改版 UEFI/BIOS 固件属于高风险底层操作。如因型号核对错误、硬件批次不符、供电异常、刷写过程断电或操作不当导致主板无法开机（“变砖”）、NVRAM/MAC 地址丢失或需使用编程器救砖，**所有后果及维修成本均由使用者自行承担**。
2. **超频与调压风险**：本系列固件开放了全动态睿频、功耗墙（PL1/PL2）解锁及核心/缓存/非核心（IA/CLR/SA）电压偏移调节功能。不当的功耗或电压设置可能导致系统不稳定、数据损坏甚至硬件永久性损伤，请在充分了解硬件规格与散热能力的前提下循序渐进调试。
3. **未实机测试版本提示**：标注为 `⚠️ 未实机测试` 的方案基于对应原厂固件构建，作者未在物理主板上完整验证，刷写前强烈建议自备 CH341A 等 SPI 编程器及**本机原始备份**（参考基底见各板 `原厂底包/`）。
4. **按原样提供（AS IS）**：本仓库所有固件、工具与文档均按“现状”提供，不附带任何明示或暗示的适销性、特定用途适用性或无故障担保。下载或使用本仓库内容即视为您已完全理解并同意上述条款。
