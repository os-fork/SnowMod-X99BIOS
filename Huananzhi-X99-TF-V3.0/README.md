# 华南金牌 X99-TF V3.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `TFZH_V30_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `TFZH_V30_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `TFZH_V30_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `TFZH_V30.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**  仅在能正常进入 Windows 时运行 `一键刷写BIOS.bat`，按文件名选择固件，菜单编号可能变化。`B` 仅备份 BIOS 区，`A → B` 备份整片，`I` 查看信息，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `TFZH_V30_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `TFZH_V30_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **实测范围为华南金牌 X99-TF V3.0 / V1.1（16 MB SPI）。** V1.0 / V2.0 须先核对原厂 BIOS 批次和 `$FID`。**严禁刷入 TF V6.0 或 TF V7.0。**<br>
> **验证状态**：✅ 已实机验证（B 站网友 [脑容量](https://www.bilibili.com/video/BV1bi1RzKEr2#reply327849167456) 12-23 09:06 反馈：2696v4 调整后「可以了，睿频正常了」）  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-TF-V3.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0/X99-TF-V3.0-flash-kit.zip) ｜ [English](README_EN.md)

基于长期实机验证的 V3.0 稳定硬件底座深度定制，精确移植官方 V6.0 原生 Resizable BAR 引擎并升级为 **SnowMod v5** 动态鸡血与三路负压调节。刷完加载默认值即可开箱享受全核睿频、简体中文界面与免工具原生 ReBAR，彻底告别 `ReBarState.exe`。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血（支持菜单随时限频）**：开机自动识别 CPU 并解锁全核最高睿频（保持 `0` 即满血，也可在 BIOS 内直接手动限频降温），智能放宽功耗墙；换插 E5 v4 时自动跳过倍频解锁，无需重刷固件。
- **三路独立负压调节（SnowMod v5.6）**：支持处理器核心（IA）、环形总线（CLR）与非核心/系统代理（SA）三路独立负压降压（已解除 `-110 mV` 人为上限，保留 OC Mailbox 11 位防溢出保护 `<= 1000 mV`），甜点预设版默认 `Core -30 mV`、`CLR -20 mV`、`SA 0 mV` 且**`偏移符号` 已默认设为 `[-]`**；同时支持不锁倍频 XE / E5-16xx v3 CPU（`ocBins == 7`）`MSR 0x150` 接管、`Core Max OC Ratio = 0` 保留出厂/分核 `XE 倍频限制`、`MSR 0x601 <= 2040`（255 A）电流上限钳位，并导出 56 B `SmOcSnap` 运行态快照（配合 `tools/鸡血超频检测.bat` 读取）。
- **移植 V6.0 原生 Resizable BAR（免工具）**：移除外挂 `ReBarDxe`，开机默认启用 `大于 4G 地址解码` 与 `显存智取支持 (ReBAR)` 并关闭 CSM；即使扣电池清 CMOS，进系统后也**无需再运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，显示锐利清晰、全固件 0 缺字。
- **V3.0 稳定硬件底座 + V6.0 稳定性优化**：完整保留 2021 版 Realtek 网卡驱动、NVMe 与 `NCT5532D` 温控风扇链路，同时默认关闭 `PCH DMI ASPM`、`PCIe L1 Substates` 与 `MemTest`，附带微软签名级 Win10/11 微码旁路脚本。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对 PCB 丝印和原厂 BIOS**。本版基于 `TFV30JX`（`$FID=G3X99916`），仅在 TF V3.0 / V1.1 有实测记录。V1.0 / V2.0 不能只看型号，须核对原厂底包批次与 `$FID`。V1.0 的 `G3X99016` 批次请用 [V1.0 专版](../Huananzhi-X99-TF-V1.0/README.md)。批次不明请停手。**TF V6.0（`HN368001`）和 TF V7.0（`HN368206`）严禁使用本版，包括 8 MB BIOS 区镜像。**
> 2. **按文件名选择默认设置**
>    - **甜点预设版**（`TFZH_V30_8M.bin` / `TFZH_V30.ROM`，适合 GPT 系统盘和支持 UEFI GOP 的显卡）：默认开启鸡血总开关、C0/C1 封装限制（关 C6）、PL1 Ovrd 开启 + Auto（`1.2x/1.4x` 出厂 TDP）+ `Tau = 56s`、三路默认负压（`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`）、纯 UEFI（关 CSM）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **兼容默认版**（`TFZH_V30_DEF_8M.bin` / `TFZH_V30_DEF.ROM`，适合 MBR 系统盘或无 GOP 老显卡）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> 3. **正常升级优先仅刷 8 MB BIOS 区**。套件会先核对主板、备份 BIOS 区，写入后回读校验，保留原机 IFD 和 ME 区。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. 将本套件解压到**纯英文短路径**（例如 `D:\TF_V3R\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
   - 脚本会自动备份当前 8MB BIOS 至 `本机备份/<run>-BIOS备份.bin` 后写入 `TFZH_V30_8M.bin`（或 `_DEF_8M.bin`）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节参数

1. 确认回读校验通过后关机断电清 CMOS，或进 BIOS 执行 **`Load Optimized Defaults`** 并保存重启，使原生 ReBAR 与新增稳定性默认项生效。
2. 开箱即为 **v5.5 甜点状态**（默认 `Core -30 mV`、`CLR -20 mV`、`SA 0 mV`，`C0/C1`，`PL1/PL2 = 1.2x/1.4x` 出厂 TDP，`Tau = 56s`），如需进一步降温提频，可进入 **`Intel 平台设置 → 超频设置`** 参考下表调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 全核鸡血与调压总开关；禁用可一键恢复全原厂调度 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁 CPU 最高睿频（如 E5-2696 v3 为 `38x`）；想更凉快静音可填 `36` |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `30`（默认）~ `65` / `[-]` | 甜点预设版已默认 `-30 mV`，如需进一步降温可逐步尝试 `-50 ~ -65 mV` 并做烤机测试 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动） | 大容量多通道内存高负载下，退 1~2 档可显著提升稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `20`（默认）~ `45` / `[-]` | 甜点预设版已默认 `-20 mV`，缓存与内存控制器不宜降压过猛，建议不超过 `-35 ~ -45 mV` |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0`（默认）~ `30` / `[-]` | 按需微调；若 CPU 步进屏蔽了 SA 调压域，引擎会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` | `C0/C1 状态` / `禁用`（已默认） | 消除轻载表显低频并进一步提升负压下轻重负载切换稳定性 |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗时间窗口` | `56`（甜点预设版默认）或 `1` | 控制 PL1/PL2 爆发时间窗口（`0–56 秒`）；`v5.6` 甜点预设版开启 `PL1 Ovrd` 并设 `Auto`（`1.2x/1.4x` 出厂 TDP）+ `56s`；供电散热偏弱可调低至 `1s` 或改刷 `_DEF`（保持 `1.0x/1.2x`） |
| `超频设置 → SVID / FIVR 供电 → SVID 调压通信支持` | `启用`（默认）或 `禁用` | 保持`启用`最稳妥；仅当散热与供电充足、需解除 `pcode` 145W 熔丝墙持续跑 `165W+` 时再设`禁用`（直发 `0x8000079A`） |
| `高级 → ACPI 设置 → ACPI 睡眠状态` | `S3 (挂起到内存)`（甜点预设版已默认） | 支持系统休眠唤醒后经 `A134S3Pei` 自动恢复全核睿频、降压与功耗墙 |

> [!WARNING]
> **调压务必确认符号：`偏移符号` 必须为 `[-]`（负压）！**  
> 本版 SnowMod v5.6 已将 IA / CLR / SA 的 `偏移符号` **默认设为 `[-]`**（甜点预设版默认 `Core -30 mV`、`CLR -20 mV`、`SA 0 mV`；已解除 `-110 mV` 人为上限，保留 OC Mailbox 11 位防溢出保护 `<= 1000 mV`）。引擎禁止正压超压，若符号选为 `[+]` 将被直接跳过不生效。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` 甜点预设版默认开启 `PL1 Ovrd = 启用` + `PL1 = Auto`（即自动放宽至 **`1.2x / 1.4x` 出厂熔丝 TDP**）并将 **`长期功耗时间窗口 (PL1 Tau)` 默认设为 `56s`**（`_DEF` 兼容默认版与 `PL1 Ovrd = 禁用` 时严格保持 **`1.0x / 1.2x` 出厂 TDP** 与原厂 `Tau`）。满载频率与功耗会显著上升；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，请将 `PL1 Tau` 调回 `1s`、保持 `SVID = 启用` 或手动限低 PL1/PL2，或直接改用 `_DEF` 版本，严禁盲目长时间极限烤机，否则有烧供电风险！**

### 第三步：按需开启 Win10/11 微码安全旁路

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已内置 V6.0 原生 ReBAR，**无需再运行 `ReBarState.exe`**。重启电脑后，用 GPU-Z、HWiNFO 或 FanControl 确认 ReBAR 显示 `Enabled` 及全核频率、温度风扇正常即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启。仍无法启动时按下方编程器步骤恢复 |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**，并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡可能不支持 UEFI GOP | 用 SPI 编程器写入完整的 `TFZH_V30_DEF.ROM`，校验和断电清 CMOS 步骤见下文 |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**刷完后黑屏、卡 POST 代码、进不了 BIOS 或系统，怎么恢复？**

甜点预设版默认关闭 CSM，无 GOP 的老显卡可能因此没有画面。若机器已无法启动，请用 **SPI 编程器** 恢复。没有设备或不熟悉操作时，请交给维修人员。

1. 核对主板批次和 16 MB 芯片容量。现代 GOP 显卡配 GPT 系统盘用 `TFZH_V30.ROM`，无 GOP 老显卡或 MBR 系统盘用 `TFZH_V30_DEF.ROM`。也可写回本机刷前的 **16 MB 整片备份**。
2. 对照下方文件清单核对完整镜像的 **MD5**。原机备份按备份时保存的校验值核对。校验不符请停止。**切勿把 8 MB BIOS 区文件当成整片镜像。**
3. 断开主板电源，用编程器写入整片并回读比对。确认一致后移除编程器，保持主板断电，**清 CMOS** 后再通电开机。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次核对以下几点：
1. 刷完后是否执行了清 CMOS 或 **`Load Optimized Defaults`**（清除旧版 `ReBarDxe` 的 NVRAM 变量残留）；
2. BIOS 中 `高级 → PCI 子系统设置` 下的 `大于 4G 地址解码` 和 `显存智取支持 (ReBAR)` 是否均为启用，且 `CSM` 为禁用；
3. Windows 系统盘是否为 GPT 分区 + 纯 UEFI 启动（非 Legacy），以及显卡硬件与驱动本身是否支持 ReBAR。本版无需使用 `ReBarState.exe`。

**怎么回退到刷机前的 BIOS？**

按上面的 SPI 编程器步骤写回本机原始的 16 MB 整片备份。`本机备份/` 里的 `*-完整SPI备份.bin` 才是整片文件，`*-BIOS备份.bin` 只有 8 MB。目录里的原厂底包也不等于本机备份。

---

## 📸 实机效果图

以下 8 张均为 **HUANANZHI X99-TF V3.0 + `V3.0` 固件** 实机拍摄（BIOS 照片已按显示器黑框透视校正并缩放至 1920 px 宽，GPU-Z 为原图）。

![主菜单实机效果图](screenshots/01-main-menu.jpg)  
*主菜单实机参考图（初版实拍）：当前新版镜像已调整为 `项目版本` 显示 `V3.0`、`固件版本` 显示 `V3.0` 仓库建立日期 `2026-11-29`，并在菜单界面单独隐藏原厂 `构建日期和时间`（`06/06/2022 23:58:08`）以避免误解，右栏常驻 `[System Language]` 与 GitHub 项目地址*

<details>
<summary>📷 点击展开：更多 BIOS 设置与 GPU-Z 实机验证截图（共 7 张）</summary>

| | |
| :---: | :---: |
| ![PCI 子系统设置](screenshots/02-pci-subsystem-rebar.jpg)<br>**高级 → PCI 子系统设置**：`大于 4G 地址解码` 默认启用，其下新增独立开关 `显存智取支持 (ReBAR)`，右栏为 `[Re-Size BAR Support]` 说明 | ![Intel 平台设置](screenshots/03-intel-platform-setup.jpg)<br>**Intel 平台设置**：处理器、内存、IIO、PCH 等子菜单入口，光标停在 `超频功能总开关`（右栏 `[OverClocking Feature]`） |
| ![核心电压偏移](screenshots/04-core-voltage-offset.jpg)<br>**处理器核心 (Core)**：`核心电压偏移` 项，右栏 `[Core Voltage Offset]` 标注 `-20 ~ -110 mV`、`5 mV` 步进 | ![环形总线电压偏移](screenshots/05-clr-voltage-offset.jpg)<br>**环形总线 (CLR/Ring)**：`环形总线电压偏移` 项，右栏 `[CLR Voltage Offset]` 说明经 OC Mailbox 下发至 `MSR 0x150` Plane 2 |
| ![核心电压偏移已设 65 mV](screenshots/06-core-voltage-offset-65mv.jpg)<br>**核心电压偏移实测值**：偏移量填 `65`、符号 `[-]`，即 IA 负压 `-65 mV`（大内存稳定甜点区间） | ![环形总线最大倍频](screenshots/07-clr-max-oc-ratio.jpg)<br>**环形总线最大倍频**：默认 `0` 自动取硬件上限 `30x`，右栏 `[CLR Max OC Ratio]` 说明可填 `12–38` 手动限频与 `MSR 0x620` 下发 |

### 系统内验证：Resizable BAR 已生效

<img src="screenshots/08-gpuz-rebar-enabled.png" alt="GPU-Z Resizable BAR 已验证启用" width="470">

*GPU-Z（TechPowerUp GPU-Z 2.71.0，AMD Radeon RX 7900 XT）`PCI-Express Resizable BAR` 显示 **Enabled**；下方 `Resizable BAR Requirements` 各项前置条件全部为 **Yes**：`GPU Hardware Support` / `Above 4G Decode enabled in BIOS` / `Resizable BAR enabled in BIOS` / `CSM disabled` / `Boot from GPT` / `64-Bit Operating System` / `Windows running in UEFI Mode` / `Graphics Driver Support`，`BAR0` 已扩展至 `32768 MB`。这正是本版 `Above 4G` + `CSM Off` + 原生 ReBAR 默认项共同作用的结果，且全程**未运行 `ReBarState.exe`**。*

</details>

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **V3.0 稳定硬件底座全保留（零兼容性妥协）**
   - **只动 8MB BIOS 关键模块**：Flash Descriptor、ME（`0x000000..0x7FFFFF`）、DMI 机型信息、开机 LOGO 与微码卷 FV3（`0xDA0000..0x1000000`）均与官方原片逐字节一致（原生不含 `0x306F2` 微码，POST 阶段天然保持 `MSR 0x8B = 0`；同时保留较新的 E5 v4 `0x406F1 rev 0x0B000038` 微码）；
   - **2021 版 Realtek UEFI UNDI 网卡驱动（`8D59EBC8`）**：在开启 `Above 4G Decoding` + `Resizable BAR` + 纯 UEFI（`CSM Disabled`）环境下，插着网线冷启动/重启直进系统，彻底杜绝跨代旧版驱动卡 POST `9A` 的问题；
   - **完整 `NCT5532D` 监控与全栈 NVMe**：完整保留 `NCT5532DPeiInit` / `SioDxeInit` / `SBPEI` 传感器链路与 `Nvme` / `NvmeSmm` / `NvmeDynamicSetup` 模块组，BIOS、LibreHardwareMonitor、FanControl 均可准确读取主板温度与 PWM 风扇转速。
2. **移植 V6.0 原生 Resizable BAR 引擎（彻底告别外挂工具）**
   - **内核级 `PciBus` 原生驱动**：从官方 V6.0（`TFV60.bin`）提取原生 `PciBus`（`3C1DE39F`）模块并完成针对 V3.0 变量结构的二进制重定位，直接移除外挂 `ReBarDxe`；
   - **清 CMOS 免工具自动生效**：将 `ResizeBarSupport` 与菜单中的 `Above 4G Decoding`（默认 `Enabled`）深度绑定，**即使扣电池清 CMOS 或恢复出厂默认设置，也无需再进系统运行 `ReBarState.exe`**，开机即自动激活大显存智取。
3. **专业术语精修中英对照与批注 UI + 全量 Help 精校**
   - **左栏精简硬件级中文**：基于原厂英文逐项精译，严格区分 `环形总线 (CLR/Ring)` 与 `非核心/系统代理 (Uncore)`，统一将 `IntelRCSetup` 规范译为 `Intel 平台设置`，标准总线/协议缩写保持简洁不折行；
   - **右栏 Help 英文对照 + 实效批注**：全量精译帮助说明并在首行置顶 `[Original English Name]` 便于随时对照原厂术语，在超频、调压、功耗墙与 C-State 等关键项补充 `[本固件]` 实际生效边界提示；
   - **内置 `SimSun 16px` 1bpp 点阵字库**：完整收录 `958` 个窄/宽字形，覆盖全部设置项、帮助说明与快捷键提示，实机显示锐利清晰、全固件 **0 缺字**。
4. **`A134C001` v5.6 全动态鸡血与三路调压引擎 + `PpmInitialize` 防覆写**
   - **总闸门可控**：绑定 `超频功能总开关`（`OverClocking Feature`，默认 `启用`），设为 `禁用` 时一键跳过全部倍频与电压写入；
   - **IA / CLR / SA 三路独立负压调节**：独立读取核心（Plane 0 `0x80000011`）、环形总线（Plane 2 `0x80000211`）与非核心/系统代理（Plane 3 `0x80000310` 探测后写 `0x80000311`）电压偏移，已解除 `-110 mV` 人为负压上限（保留 OC Mailbox 11 位防溢出保护 `<= 1000 mV`），写前后轮询 `MSR 0x150[63] RUN_BUSY`，甜点预设版默认 `Core -30 mV`、`CLR -20 mV`、`SA 0 mV`（`_DEF` 保持 `0 mV`）且 **`偏移符号` 默认已是 `[-]`**；
   - **SDM 标准自检 + XE/16xx v3 接管 + 免重刷动态倍频 + `SmOcSnap` 快照**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 识别 Haswell-EP（`0x306F2`）并自动读取熔丝最高睿频（如 E5-2696 v3 满血 `38x` 核心 / `30x` 环形总线）；自动识别不锁倍频 XE / 16xx v3 CPU（`ocBins == 7`）接管 `MSR 0x150`（IA/CLR/SA `MaxOcRatio`、Override 与 `[+]`/`[-]` 偏移），`Core Max OC Ratio = 0` 时保留出厂/分核 `XE 倍频限制`；菜单保持 `0` 即自动满血，也可随时在 BIOS 内手动限频（如核心 `36x`、CLR `28/29x`）而无需反复改固件重刷；DXE 阶段导出 56 B 纯内存 `BS|RT` 快照变量 **`SmOcSnap`**（配合 `tools/鸡血超频检测.bat` 读取）；
   - **IFR 功耗墙优先 + `Auto` TDP 分档缩放 + `Tau` 时间窗口 + `SVID` 通信直控 + `MSR 0x601` 钳位 + `PpmInitialize` 防覆写**：解锁 `Form 0x3C0`（PL1/PL2/`Tau`）与 `CPU C State` 菜单；`PL1 Ovrd = 启用` + `PL1 = Auto` 时自动放宽至 **`1.2x / 1.4x` 出厂 TDP**（`PL1 Ovrd = 禁用` 或 `_DEF` 严格保持 `1.0x / 1.2x`），并支持 IFR 手动功耗（钳位 300W/350W）与 `Tau` 时间窗口（`0x13B8`，`1–56 s`）同步写入 `MSR 0x610[23:17]` 与 PCU CSR `0x0A0040E8[23:17]`；支持 `SVID 调压通信支持 (0x168D)` 直控与 `MSR 0x601 <= 2040`（255 A）PP0 ICC 电流限制钳位（避免填 `2048` 溢出卡 POST `92`）；配合 `PpmInitialize (3FFCAE95)` 三点补丁跳过覆写与锁定，最后置位 `MSR 0x194[20]` (`OC_LOCK`，`ocBins == 7` 不锁）并记录 UEFI 诊断变量 `TFV30A134Dg`（`SnowModBrandDxe` 更新为 `SnowMod-TF-V30-v5.6`，日期 `01/01/2027`）。
   - **S3 睡眠唤醒全状态恢复（`A134S3Pei` v5.6）**：在 `FV[2]` 末尾空闲 `PAD` 槽位（`0xE93710`，紧邻 `VTF` 之前，按 XIP 基址重定位并保持 `17088572` 微码与 `VTF` 偏移不变）注入 32 位 PEI 驱动 `A134S3Pei`（`A134C001-0002-...`）。当 `BootMode == BOOT_ON_S3_RESUME (0x11)` 时，在 `DxeIpl → S3Resume2Pei` 执行 BootScript 与 `PiSmmCpuDxeSmm` 锁定 `MSR 0x194[20]` 前读取 `IntelSetup`，自动恢复 `MSR 0x1AD/1AE/1AF`（`ocBins == 7` 不锁）、`MSR 0x620`、`MSR 0x150` 三路负压与 SVID 状态、`MSR 0x601` PP0 电流限制（`<= 2040`），以及 `MSR 0x610` / PCU PCI `Dev 30 Fun 0` `0xE8/0xEC` 功耗墙与 `Tau`。
5. **四路默认库同步 + V6.0 稳定性调优（开箱即用）**
   - 同步写入 `FV0 NVAR`、`9221315B`、`FE612B72`（`$SPF`）与 `ABBCE13D`/`Setup` IFR 四套默认存储，清 CMOS 后即自动加载全套 v5.5 甜点配置：
   - **超频与低负载稳压预设**：默认开启 `OverClocking Feature`、`Overclocking Lock = Disable`、`CPU C State = Enable`、`Package C State limit = C0/C1`（消除轻载表显低频并提升负压稳定性）、`CPU C6 report = Disable`、`PL1 Ovrd = Enable` + `PL1 = Auto`（`1.2x/1.4x` TDP）+ `PL1 Tau = 56s`、`Core -30 mV`、`CLR -20 mV`、`SA 0 mV`（`[-]`）、`CSM Support = Disabled`、`Above 4G Decoding = Enabled`、`ACPI Sleep State = S3 (挂起到内存)`（甜点预设版；`_DEF` 保持原厂 `0 mV`、`1.0x/1.2x` TDP、CSM 与禁用挂起）；
   - **同步 V6.0 PCIe / 内存稳定性默认项**：默认关闭 `PCH DMI ASPM` 与 `PCIe Root Port 1~8 L1 Substates`（降低独显与 NVMe 节能状态切换延迟及掉卡风险），默认设置 `MemTest = Disable` 与 `Command Timing = Auto`（加快大容量多通道内存自检启动并提升兼容性）。
6. **配套 Win10/11 微软签名级微码旁路脚本**
   - 附带 `微码开关工具.bat`，采用系统同目录微软 WHQL 内核签名的 `mcupdate_AuthenticAMD.dll` 原位覆盖 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），彻底规避 Win10/11 新版系统直接删改微码 DLL 导致的开机蓝屏修复循环。
7. **实机诊断结果**
   - 已在 HUANANZHI X99-TF V3.0 与 X99-TF V1.1 实机刷入并验证通过——开机自动开启 Resizable BAR，无需运行 `ReBarState.exe`；V3.0 网卡、NVMe、NCT5532D 风扇/温度监控与`高级 → NCT5532D 监控芯片配置 → 断电恢复状态`（来电自启）全部正常；**SnowMod v5** 实机诊断 `TFV30A134Dg = 0x000013BE`（IA/CLR/SA 三路负压、`MSR 0x610` + PCU CSR `0x0A0040E8/EC` 同步、全核睿频与 `OC_LOCK` 全部命中且无锁定标志）。
   - **2026-12-15 `$SPF` 64 位条件指针与 PCH 断电自启修复**：修正此前 `$SPF` (`FE612B72`) 同步 `Setup` (`899407D7`) 偏移时 `Form 0x2711[5]`（`构建日期和时间`）的 64 位 `ControlConditionalPtr` 被按 32 位写入（`0x00000000FFFFFFFC` → 修正为 `-4` / `0xFFFFFFFFFFFFFFFC`）的问题，并同步解锁 `Intel 平台设置 → PCH 芯片组配置 → PCH 设备 → 断电恢复后的 AC 电源状态`（`Form 0x0060 @0x0099D: 46 → 47`），使断电来电自启选项在 PCH 菜单中直接可见可调。
   - **2026-12-15 `SnowModGopLogoDxe`（`5A90D302`）高分自适应开机 Logo**：移除原 `1200×900` 静态 `Logo.bmp`（`7BB28B99`，以等长 `FFS_PAD` 原位占位，不动 `AMITSE` 任何字节），注入低耦合 DXE 驱动 `SnowModGopLogoDxe`——在启动期自动探测显卡物理 GOP 最高可用模式并临时同步至 `EFI_EDID_ACTIVE_PROTOCOL` DTD #1（`ReadyToBoot` 自动还原），同时实现 `EFI_OEM_BADGING_PROTOCOL` 按屏高 `18.5%` 整数盒式下采样渲染 8-bit 灰度 BMP（4K 1:1 直出 `492×400`、2K `328×266`、1080p `248×200`）。已在 4K DP 显示器实机验证：POST 分辨率从 `1280×960`（`Offset=(40,30)`）提升至显卡 GOP 上限 `2560×1440`，`BGRT` `Valid=True`、`Offset=(1116,417)`，Logo `328×266` 比例锐利居中，进 BIOS Setup 与 S3 睡眠唤醒均正常。
   - **2026-12-16 `SnowModGopLogoDxe` v2 原生 EDID 上限防呆**：为 `SnowModGopLogoDxe`（`5A90D302`）补齐显示器原生 EDID 1.x 校头与像素时钟验证，限制仅在 `w <= origW && h <= origH` 范围内选取最大物理 GOP 模式；当显示器原生 EDID 已被 GOP 支持或未检测到有效真实 EDID（如老 VGA / 无 EDID / CSM 场景）时保持原生 EDID 不变，彻底规避 1080p / 老显示器 POST 阶段出现“超出范围”黑屏。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V3.0/
├─ TFZH_V30.ROM                     # 16MB 完整镜像（V3.0 稳定基底 + 原生 ReBAR + 稳定性默认项）
├─ TFZH_V30_DEF.ROM                 # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ TFZH_V30_8M.bin                  # 对应 8MB BIOS 区镜像（推荐仅刷此区）
├─ TFZH_V30_DEF_8M.bin              # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ 微码开关工具.bat        # Windows 10/11 微软签名微码安全旁路脚本
├─ fpt.exe / fptw64.exe / ...       # 官方 FPT 9.1 刷写工具链
├─ screenshots/                      # 实机 BIOS 界面效果图（8 张）
├─ README.md / README_EN.md         # 中英文说明文档
├─ 原厂底包/
│  └─ TFV30JX.bin                   # 官方原厂 V3.0 16MB 底包备份
└─ （免工具）                        # 已移植原生 ReBAR，不再需要 ReBarState.exe
```

| 文件 | 大小 (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V30.ROM`** | 16,777,216 | `33f8343457add72509e880b96093e167` |
| **`TFZH_V30_DEF.ROM`** | 16,777,216 | `a0c9432431bd5fbb19d9e5b01b320745` |
| **`TFZH_V30_8M.bin`** | 8,388,608 | `f06c704a7bdafdfffeade5486160d7c1` |
| **`TFZH_V30_DEF_8M.bin`** | 8,388,608 | `9af2da40820567c1170b043ce63e3652` |
| [`原厂底包/TFV30JX.bin`](原厂底包/TFV30JX.bin) | 16,777,216 | `e874c4531a47c5202b715ea670d763e2` |

* `TFZH_V30.ROM` SHA-256：`3b32cac3bd8cce240a6f3410ab0e14ed20d8fa108125aa1883e92ef86ed7dad1`
* `TFZH_V30_8M.bin` SHA-256：`576279e50549510779890a844be060e8367599567a32e2c0ff8a35a334677596`
* `TFZH_V30_DEF_8M.bin` SHA-256：`c9e0833e3839bbd435373a8b1cda0021883ee7918d12aa603ebcac6d881e94cf`
* `TFZH_V30_DEF.ROM` SHA-256：`61f3d79a720437a8a29665b2ffc03680fc1b696d49446301aa073eabfc5ea51d`
* [`原厂底包/TFV30JX.bin`](原厂底包/TFV30JX.bin) SHA-256：`8a83a33eb4ec383c0a5c2342b1851638e137b5935679630c7e03e18a9d96e4d5`

</details>
