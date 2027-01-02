# 火神革命 X99-YF3（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `YF3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `YF3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `YF3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `YF3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `YF3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `YF3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：火神革命（HSGM）**X99-YF3**（单路 LGA2011-3，16MB SPI 芯片，`$FID = G3X99911`，`2021-06-28`）｜**验证状态**：✅ 社区已实测（感谢 QQ 群友 **小手不要抖** 实机验证：`E5-2696 v3` 12 核 24 线程全核 `3.7 GHz` 稳定鸡血、`1N` 命令时序生效，并实测发现开启 Windows 微码旁路会导致内存延迟由约 `71 ns` 升至 `83 ns`）  
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip) ｜ [English](README_EN.md)

基于火神革命（HSGM）**X99-YF3** 原厂英文 16MB 固件 [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin) 深度定制，完整保留原厂 IFD/ME 与硬件驱动。刷入后即可直接获得**中英对照与批注菜单、E5 v3 动态鸡血 + 三路独立降压 + S3 唤醒恢复、移植原生 ReBAR 与开箱稳定性优化**，无需外挂 EFI 驱动。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库（`900` 字形），全固件 0 缺字。
* **E5 v3 全核鸡血 + 三路独立降压 + S3 唤醒恢复**：免外挂驱动，内置 `A134C001` v5.6 引擎 + `A134S3Pei`（S3 休眠恢复），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心（SA）负压（`5–110 mV`）与倍频，默认 `0 mV` 稳妥起步；插 E5 v4 也可直插使用并支持动态调压。
* **自带原生 ReBAR（免工具）**：从同源 `G3X99911`（`HSGM-X99-PF7 NATIVE`）移植原生 `PciBus` 并绑定 `大于 4G 地址解码`，清 CMOS 后开箱生效，**不需要再运行 `ReBarState.exe`**。
* **隐藏超频与内存菜单全解锁**：开放 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 菜单，并补回 `内存配置 → 内存时序与电压手动调节`（Form `0x0081`）入口（同步维护 `$SPF` 静态缓存）；默认调优 C-State（C0/C1 封装限制、关闭 C3/C6）、关闭 PCIe DMI ASPM 与 MemTest 快速开机。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与批次说明**：仅限 **火神革命（HSGM）X99-YF3**（16MB SPI Flash，`$FID = G3X99911`，`2021-06-28`，SMBIOS `HSGM / X99`）使用；虽然其底层硬件驱动架构与共 `$FID` 的 `HSGM-X99-PF7` 同源，但请务必确认主板为 **X99-YF3**，严禁刷入其他品牌或非 `G3X99911` 批次主板。本版已由 QQ 群友 **小手不要抖** 实机验证通过（`E5-2696 v3` 全核鸡血与 `1N` 命令时序均正常生效），首次刷写仍请务必保留原厂备份。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `YF3ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：使用 `一键刷写BIOS.bat` 最安全，不动原机 ME 和网卡 MAC，且刷前会自动备份 `本机本机备份/<run>-BIOS备份.bin`。若已卡代码/黑屏无法进系统，请使用编程器整片写入 16MB 完整 `.ROM`（现代显卡用 `YF3ZH.ROM`，老无 GOP 卡用 `YF3ZH_DEF.ROM`）并断电清 CMOS，切勿将 `_8M.bin` 夹写进 16MB 芯片。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）
1. 下载并解压刷写套件到**纯英文短路径**（例如 `D:\YF3\`，不要放桌面或带中文的文件夹）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压
1. 刷完重启，进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启（或关机断电清 CMOS），确保原生 ReBAR 与新默认项生效。
2. 默认状态下，超频总开关与原生 ReBAR 已自动启用，电压偏移为 `0 mV`。如需降温/降功耗，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| 设置项（路径：`Intel 平台设置 → 超频设置`） | 新手建议值 | 白话说明 |
| :--- | :--- | :--- |
| `超频功能总开关` | `启用`（已默认） | 设为“禁用”可一键跳过所有鸡血与降压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血） | `0` 自动解锁最高全核睿频；长时满载想降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `40` ~ `50` / **`[-]`** | 建议从 `-40 ~ -50 mV` 起步烤机测试（`5 mV` 步进，上限 `110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 建议从 `-35 mV` 起步，避免缓存降压过深报 WHEA |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 可选；若零售 CPU 不支持 Domain 3 会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压符号必须是 `[-]`（负压）**！填 `[+]` 正数无效（引擎只处理负压，正值会被直接忽略）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）
1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
   > **切勿手动直接删除** `System32\mcupdate_GenuineIntel.dll`，Win10/11 会触发蓝屏修复循环！
2. **重启电脑**，打开 **GPU-Z / CPU-Z / HWiNFO** 即可确认全核睿频、三路负压与 Resizable BAR 已生效（**全程无需运行 `ReBarState.exe`**）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`YF3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`YF3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`YF3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

* **Q：刷完开机黑屏 / 进不去系统怎么办？**
  * 多半是老显卡/矿卡不支持关闭 CSM，或系统盘为 MBR 传统引导。先断电清 CMOS；若仍黑屏，换支持 UEFI 的显卡亮机后改刷 **`_DEF` 兼容默认版**，或在 BIOS 中重新开启 `CSM 支持`。
* **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有独立的 ReBAR 开关？**
  * **这是正常设计**。本板原生 `PciBus` 将 ReBAR 直接绑定到 `大于 4G 地址解码 (Above 4G Decoding)`（已默认启用），无需单独二级开关。
* **Q：GPU-Z 显示 Resizable BAR 是 Disabled 怎么办？**
  * 点开 GPU-Z 的 `Resizable BAR` 按钮查看哪一项为 `No`。常见原因：① 显卡本身不支持（如 RTX 20 系及更老 N 卡、矿卡）；② 手动开启了 CSM；③ 系统为 MBR 而非 GPT 纯 UEFI 引导。
* **Q：怎么回退到刷机前或官方原厂 BIOS？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  * **方式 2（退回原厂底包）**：下载仓库留存的原厂底包 [`X99YF3.bin`](原厂底包/X99YF3.bin) 放到刷写目录，以管理员身份运行 `fptw64.exe -f X99YF3.bin` 整片刷回即可。
  * **还原 Win10/11 官方微码**：再次运行 `微码开关工具.bat` 按 **`R`** 即可无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情（SnowMod v5.6 / 原生 PciBus / $SPF Form 0x0081 / 默认值同步）</summary>

1. **原厂基底与品牌印记（IFD / ME / SMBIOS）**
   * `YF3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin) 逐字节一致（`[:0x800000]` SHA-256 = `33616cfa071a9ab75c1903f45a21ee5fb8b4294f427129f858985599a5b360ea`）；
   * 清理原厂实时转储底包 `FV[0]/FV[1]` 中的 698/660 条脏 NVRAM 记录，重建为纯净 `StdDefaults`-only `FV[0]` 并清空 `FV[1]`；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；保留原厂开机 Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-YF3-v5.6` / `12/22/2026`）、Type 1（`X99-YF3 (SnowMod-X99BIOS)`）、Type 2 Version（`YF3 / SnowMod-YF3-v5.6`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂厂商与型号（`HSGM / X99`）**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup`（左栏 `478` / 帮助 `118`）、`Platform`（左栏 `4310` / 帮助 `862`）、`AMITSE`（`155` 条）全部汉化；
   * 从零构建 **900 字形**（103 半角 + 797 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.5 全动态鸡血 + 三路负压 + S3 恢复 + `PpmInitialize` 解耦（2026-12-22 统一升级）**
   * 新增 **`MSR 0x601`（PP0 ICC 电流限制）直控**、**解除 `-110 mV` 负压上限**与 **`XE OC bypass`**，`PL1/PL2` 仍默认 `Auto` 安全起步（手动可设上限 `300W / 350W`）。
   * 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入单路 `A134C001` v5.6 驱动（`DEPEX = 665E3FF6... AND 0067835F...`）；
   * 在 `FV[2]` 注入 32 位 XIP `A134S3Pei`（`A134C001-0002-...`，`ImageBase = 0xFFE9BB78`）实现 S3 睡眠唤醒全状态恢复；
   * `PpmInitialize (3FFCAE95)` 完成 `sigA` 三点补丁，解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（重算 PE CheckSum 并保留外层 `0x13 DXE_DEPEX`）。
4. **隐藏超频菜单解锁 + Form `0x0081` 入口与 `$SPF` 同步**
   * 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；
   * 在 `Platform` IFR 的 `内存配置 (Form 0x0004)` 中插入 15 字节 `EFI_IFR_REF`（`Target = Form 0x0081`，`QID = 0x2852`，保留外层 `0x13 DXE_DEPEX`），同步平移 `$SPF (FE612B72)` 内 2,112 处 `ControlPtr`、更新 `IfrInfo` 长度（`207024 -> 207039`）、追加 `Form 0x0081` `CONTROL_INFO`（`[77/96]`）并修正 `PageParentID` 为 `0x0004`。
   * **解除原厂 `UncoreInitPeim` 命令时序（Command Timing）`3N` 硬编码锁（2026-12-22 修复，方案 B）**：针对实机反馈“菜单选 `1N / 2N` 进系统仍只认 `3N`”，反汇编确认原厂 `UncoreInitPeim`（`0x8E261`）直接硬编码 `mov byte ptr [esi+0x3d5], 3`。本版通过 `.text` 尾部 `0x926C0` Trampoline 补丁动态读取 `IntelSetup+0x1245`：**`自动 (0)`（或非法值 `>3`）仍安全回退 `3N` 保底兼容；手动选择 `1N / 2N / 3N` 按玩家设定真实生效**。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4，保留 `MPDT`）**
   * 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，`MPDT` 完整保留并同步维护 `FIT`。
6. **原生 `PciBus` Resizable BAR 开箱启用（同源移植）**
   * 从同源 `G3X99911`（`HSGM-X99-PF7 NATIVE`）移植原生 ReBAR `PciBus (3C1DE39F)`（内部节严格 4 字节对齐），将 ReBAR 开关直接绑定至本板 `Above 4G Decoding (Setup+0x1E)`，默认开启且禁用 `CSM`，免 `ReBarState.exe`。
7. **四重默认存储全同步（含 `_DEF` 伴随版）**
   * `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR`（含 `CSM` / `OpROM` 显式 `EFI_IFR_DEFAULT`）同步甜点配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`Storage/Video OpROM = UEFI`、`ACPI Sleep State = S3 (2)`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`MemTest = Disabled`；`*_DEF` 版将上述默认项全量回落原厂默认。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
HSGM-X99-YF3/
├─ YF3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ YF3ZH_DEF_8M.bin                  # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ YF3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ YF3ZH_DEF.ROM                     # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat         # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 中文说明文档
├─ README_EN.md                      # 英文说明文档
└─ 原厂底包/
   └─ X99YF3.bin                     # 原厂 16MB 底包（$FID = G3X99911）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YF3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `95c0d326cc393b864ede3fee808006d2` | `d23c3ea0904c467775407712932dbe0b8302d1e6b0c41c12e92042785ac99979` |
| **`YF3ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `80570c199e9409d7ce3d216ddb77b0b4` | `2f74bc0a3ec1e3d2c59671de9449b4a2325634c2e783ac7f8ba4ee3cdc1222c3` |
| **`YF3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `7e88b0ab0bcc5919b8a5dae580a000b0` | `cd38001d3e600866f4f31b6cfcb847a3cdbdccb28aa143fa51f79f37dea60078` |
| **`YF3ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `97024c64285679a64525d3495d7b6809` | `d8979ce396aa275bd4dd402b02f5fd07f9eb2deee2f848f415a4bcbc29a00e04` |
| [`原厂底包/X99YF3.bin`](原厂底包/X99YF3.bin) | `16,777,216` | 原厂 16MB 底包（`G3X99911`，`2021-06-28`） | `dfe48c0ae50056f9c78f54b1bc80eced` | `21f3e9ffcf88e8701661c49f6b756dd5264760427e79c8cf86c3bd5870da8a57` |

</details>
