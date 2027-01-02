# 华南金牌 X99-QD4 V1.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `QD4ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `QD4ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `QD4ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `QD4ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `QD4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `QD4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 **X99-QD4 V1.0**（单路 LGA2011-3，16MB SPI 芯片，`$FID = H81X9903`）｜**验证状态**：✅ 社区已实测（[Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5)：`E5-2660 v3` 微码 `0x0`，满载全核 `3.27 GHz`，GPU-Z 原生 `Resizable BAR = Enabled`、`BAR1 = 8192 MB`）  
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip)

基于华南金牌 **X99-QD4 V1.0** 原厂 16MB 固件 [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin)（2022-10-10）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 及硬件驱动。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR 独立降压**：免外挂 EFI 驱动，内置实机验证稳健的经典 `A134C001` 引擎（搭配原厂未改动的 `PpmInitialize`），直接在 BIOS 中调节核心（IA）、缓存（CLR）负压与倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 也可直插使用。
* **自带原生 ReBAR（免工具）**：移植同源原生 `PciBus` 并绑定 `大于 4G 地址解码`，清 CMOS 后开箱生效，**不需要再运行 `ReBarState.exe`**。
* **开箱稳定性优化**：默认调优 C-State（C0/C1 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与实测说明**：仅限 **华南金牌 X99-QD4 V1.0**（16MB SPI Flash，DDR4）使用，严禁跨型号混刷；**尤其注意与 [`X99-QD3`](../Huananzhi-X99-QD3/README.md)（DDR3）共享 `$FID = H81X9903`，严禁跨内存类型混刷（混刷必不开机）！**本版已在社区玩家实机验证通过（`E5-2660 v3` 鸡血 + 原生 ReBAR 均正常），首次刷写仍请务必保留备份。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `QD4ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：使用 `一键刷写BIOS.bat` 最安全，不动原机 ME 和网卡 MAC，且刷前会自动备份 `本机本机备份/<run>-BIOS备份.bin`。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）
1. 下载并解压刷写套件到**纯英文短路径**（例如 `D:\QD4\`，不要放桌面或带中文的文件夹）。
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
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，上限 `110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0`（保持默认） | 经典稳健版 `A134C001` 仅调控 IA 与 CLR 两路，保持 `0` 即可 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压符号必须是 `[-]`（负压）**！填 `[+]` 正数无效（引擎只处理负压，正值会被直接忽略）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）
1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
   > **切勿手动直接删除** `System32\mcupdate_GenuineIntel.dll`，Win10/11 会触发蓝屏修复循环！
2. **重启电脑**，打开 **GPU-Z / CPU-Z / HWiNFO** 即可确认全核睿频、IA/CLR 负压与 Resizable BAR 已生效（**全程无需运行 `ReBarState.exe`**）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`QD4ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`QD4ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`QD4ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

* **Q：刷完开机黑屏 / 进不去系统怎么办？**
  * 多半是老显卡/矿卡不支持关闭 CSM，或系统盘为 MBR 传统引导。先断电清 CMOS；若仍黑屏，换支持 UEFI 的显卡亮机后改刷 **`_DEF` 兼容默认版**，或在 BIOS 中重新开启 `CSM 支持`。
* **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有独立的 ReBAR 开关？**
  * **这是正常设计**。本板原生 `PciBus` 将 ReBAR 直接绑定到 `大于 4G 地址解码 (Above 4G Decoding)`（已默认启用），无需单独二级开关。
* **Q：GPU-Z 显示 Resizable BAR 是 Disabled 怎么办？**
  * 点开 GPU-Z 的 `Resizable BAR` 按钮查看哪一项为 `No`。常见原因：① 显卡本身不支持（如 RTX 20 系及更老 N 卡、矿卡）；② 手动开启了 CSM；③ 系统为 MBR 而非 GPT 纯 UEFI 引导。
* **Q：怎么回退到刷机前或官方原厂 BIOS？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  * **方式 2（退回华南官方原厂 BIOS）**：下载仓库留存的原厂底包 [`QD4V10.bin`](原厂底包/QD4V10.bin) 放到刷写目录，以管理员身份运行 `fptw64.exe -f QD4V10.bin` 整片刷回即可。
  * **还原 Win10/11 官方微码**：再次运行 `微码开关工具.bat` 按 **`R`** 即可无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情（SnowMod-QD4-v5.6 / 原生 PciBus / 默认值同步）</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   * 来源：官网 `X99-QD4V1.022-10-10.rar` → <https://www.huananzhi.com/attach/Drive/X99-QDDrive/X99-QD4V1.022-10-10.rar>（`$FID = H81X9903`，BIOS 版本 `5.11` / 日期 `2022-10-10`）。
   * `QD4ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin) 逐字节一致；
   * 完整保留原厂 `DAF4BF89` SMBIOS 静态表 Type 0（`American Megatrends Inc.` / `5.11` / `10/10/2022`）与 Type 2 厂商/型号（`HUANANZHI / X99-QD4`）；`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-X99BIOS (AMI)` / `SnowMod-QD4-v5.5` / `12/23/2026`）、Type 1 产品名（`X99-QD4 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-v5.5`）与首条 Type 11 OEM 串。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 547 / 帮助 127、`Platform` 左栏 4310 / 帮助 862、`AMITSE` 152 条全部汉化；
   * 注入 **918 字形**（103 半角 + 815 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **经典 `A134C001` 全动态鸡血 + IA/CLR 独立负压 + 完整保留原厂 `PpmInitialize`**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`**）注入实机验证稳健的经典 `A134C001` 驱动（动态解锁全核睿频与 IA / CLR 双路 `[-]` 独立负压）；
   * **完整保留原厂未改动的 `PpmInitialize (3FFCAE95)`**：[Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5) 实机排查证实，跳过 `PpmInitialize` RAPL 流程的补丁会在 `X99-QD4` 上触发 CPU 锁频 `12x (1.2 GHz)`，因此 `SnowMod-QD4-v5.5` 正式版恢复原厂 `PpmInitialize` 与经典 `A134C001` 组合（已在 `E5-2660 v3` 实机验证满血全核 `3.27 GHz`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解除 `OverClocking Feature (0x03F0)`（`EqIdVal(0x13D7,0x00)` → `0xFF`）、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`（`SUPPRESS TRUE → FALSE`）的隐藏限制；
   * 本板原厂 `Memory Timings & Voltage Override (0x0081)` 已原生可达，**未插入 15 字节 `EFI_IFR_REF`**，故 `$SPF (FE612B72)` 仅同步 15 项默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   * 移除 `0x000306F2 rev 0x0000003D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**（2019-06-18）；
   * 微码区紧凑前移（`0x17C00` 之后全 `0xFF`），`MPDT` 原位保留，`FIT` 同步为 `0xFFE7BBA0 / 0xFFE843A0 / 0xFFE8BFA0` + 1 个空槽（全 `0xFF`）；`FIT[0]` 的 `C_V=0` 原厂约定未改。
6. **原生 `PciBus` Resizable BAR 开箱启用（路径 B：同源移植）**
   * 本板原厂 `PciBus (3C1DE39F)` 与华南 `TF V3.0` / 火神 `PF7` **逐字节相同**，反汇编确认**不含 PCIe ExtCap `0x15` 分支（即无原生 ReBAR）**，故移植 `TF V3.0` 已验证的同源原生 `PciBus`（弃用外挂 `ReBarDxe`）；
   * 移植体直接读取本板 `Setup (0x53)` 与 `IntelSetup (0x17CB)`，并将 ReBAR 策略字节**绑定至 `Above 4G Decoding = 0x1E`**：`Setup`/`Platform` 与 `TF V3.0` 的 IFR 变量映射逐项一致（`Setup 70/70`、`Platform 4742/4742`，0 差异）。
7. **四重默认存储全同步**
   * `FV_NVRAM StdDefaults` + `9221315B` 模板 + `$SPF` + `Setup/Platform IFR` 同步为甜点配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向逻辑 `RAW=1`）、`Above 4G = Enabled`、`CSM = Disabled`、`ACPI Sleep State = Suspend Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-QD4-V1.0/
├─ QD4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ QD4ZH_DEF_8M.bin                    # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ QD4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ QD4ZH_DEF.ROM                       # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat      # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat           # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ 原厂底包/
   └─ QD4V10.bin                       # 原厂 16MB 底包（$FID = H81X9903）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `f49bdabfda6280e0f853957446df5f3f` | `cbf54cfc01c0a89c4aee00bf73370515cdc1f105d9cebff77b3c472abc9e78f6` |
| **`QD4ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `b746402a85896e1f988e7c01a54d4f50` | `b403c45c508b35e7f35b5fe6a691e2a428be21ccdc5a4c3a7a116ed23b440722` |
| **`QD4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `1586f5289963aa1fd6f2436b68e6dbb7` | `e6789445b85eaeaa926309177c0643adbcd9bf83fde9fc2ef9b25f7ca73c211b` |
| **`QD4ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `68db6ec0867d1975022ed403cabeb6c1` | `1260c37071e233cade5bbc997a81788cd5f7f1d5a807585615a57aea4ca8bfce` |
| [`原厂底包/QD4V10.bin`](原厂底包/QD4V10.bin) | `16,777,216` | 原厂 16MB 底包（`H81X9903`，2022-10-10） | `1b8da14b7968af4f76f35c1204ccd7e5` | `67fb351308197c5a4fa4dd9343b0470ed99a682e7e6e4f18ee060337ea2447c0` |

</details>
