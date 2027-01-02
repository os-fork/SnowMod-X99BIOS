# 昂迅 ANGXUN X99M-DM3 V3.2（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `AXDM3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `AXDM3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `AXDM3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `AXDM3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `AXDM3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `AXDM3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 ANGXUN X99M-DM3 V3.2（LGA2011-3 DDR3，16MB SPI 芯片，`$FID = X9DM3008`）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip)

基于昂迅官网 `X99M-DM3 V3.2` 官方包 `X99M_DM3V3.2_008_2024-7-19.rar` 内 `X9DM3008.bin`（`$FID = X9DM3008`，SMBIOS `INTEL / X99-DM3 / V3.2`，2024-07-19）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（保留原厂未改动 `PpmInitialize` 以确保 H81 芯片组稳定点亮与重启，并集成 `A134S3Pei` S3 休眠恢复），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心（SA）负压（`5–110 mV`，`5 mV` 步进）与功耗墙/倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎，默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（及 `内存时序与电压手动调节`），默认调优 C-State（C0/C1 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示**：本固件 **⚠️ 暂未实机测试**（已完成全部 FV/FFS 校验和、LZMA 流回环、点阵字库、四重默认存储、原厂 IFD/ME 逐字节一致校验及 `audit-ffs` DXE 审计，尚待实机反馈），首次刷写请务必保留备份并建议备好编程器。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `AXDM3ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\AXDM3\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\AXDM3\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`**（`_DEF` 保持 `0 mV` 起步）。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.6 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已内置原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`AXDM3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`AXDM3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`AXDM3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏、无法进 BIOS 或老显卡无画面显示怎么办？**  
A：若机器已黑屏/卡自检无法进系统，**切勿**再尝试在 Windows 下刷写，请直接按下面两步用**编程器**排查恢复：
1. 若使用的是无 UEFI GOP 老显卡/矿卡，先用编程器整片写入 16 MB 的 **[`AXDM3ZH_DEF.ROM`](AXDM3ZH_DEF.ROM)**（兼容默认版，开启 CSM 且已恢复原厂未改动 `PpmInitialize` 对齐 H81 `X99-QD4`），写完后务必**拔掉电源线并扣电池清一次 CMOS** 再通电；或先用编程器写回您刷机前的原机备份确认硬件正常；
2. 若刷入最新版 `AXDM3ZH_DEF.ROM` 并清 CMOS 后依然黑屏无法开机，请继续使用编程器整片写入单变量诊断包 **[`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM)**（与 `AXDM3ZH_DEF.ROM` 相比**仅移除了 `FV[2]` 内的 `A134S3Pei`**，其余区域 100% 一致），并反馈刷机前自动生成的 `本机本机备份/<run>-BIOS备份.bin` 以便定位是否为不同批次主板（`$FID` / SIO 芯片差异）或 `A134S3Pei` 兼容问题。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？（仅适用于仍可正常进入系统时）**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f X9DM3008.bin`。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅官网 `X99M-DM3 V3.2` 官方包 `X99M_DM3V3.2_008_2024-7-19.rar` 内 `X9DM3008.bin`（`$FID = X9DM3008`，SMBIOS `INTEL / X99-DM3 / V3.2`，2024-07-19）深度定制（已完成全部 FV/FFS 校验和、LZMA 流回环、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * `AXDM3ZH.ROM` 与 `AXDM3ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME `9.1.30.1008`）与 [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) 逐字节一致；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符并重算 PE CheckSum），保留原厂开机 Splash Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-AXDM311-v5.5` / `12/13/2026`）、Type 1、Type 2 Version（`V3.2 / SnowMod-v5.1`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明；
   * 从零构建 **912 字形**（103 半角 + 809 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.6 全动态鸡血 + IA/CLR/SA 独立负压 + `A134S3Pei`（保留原厂 `PpmInitialize`）**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`Uncore (SA) = 0x1684/0x1686`、`CLR Min Ratio = 0x17A7`）注入 `A134C001` v5.6 驱动，支持全动态睿频解锁、IFR PL1/PL2 与 `PL1 Tau` 读取、CPU 出厂熔丝 TDP `Auto` 默认策略及 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进），全部通过 `audit_dxe_driver.py audit-ffs` 审计；
   * **保留原厂未改动 `PpmInitialize (3FFCAE95)`**：参考同为 H81 + `ME 9.1.30.1008` 平台（`X99-QD4`）及 `Koenao-X99D4M4` 实机经验，本板加入 `ORIG_PPM_BOARDS`，保持与 [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) 逐字节一致的原厂 `PpmInitialize`（含原厂外层 `0x13 DXE_DEPEX`），避免 `PpmInitialize` 三点补丁引发重启黑屏或锁频；
   * 在 `FV[2]` 空闲 `PAD` 槽位（`0xEAED40`，不移动微码/FIT/VTF）注入 32 位 XIP PEIM `A134S3Pei`（`A134C001-0002`，`ImageBase = 0xFFEAED98`）；另提供仅移除 `A134S3Pei` 的单变量排查镜像 `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；
   * 本板原厂 `Memory Timings & Voltage Override (0x0081)` 已原生开放，**未插入 15 字节 `EFI_IFR_REF`**，故 `$SPF (FE612B72)` 仅同步默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   * 仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，完整保留末尾 `MPDT` 与全部非微码 `FIT` 条目。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 本板原厂 `PciBus (3C1DE39F)` 已原生内置 PCIe ExtCap `0x15` 引擎（`cmp word ptr [rsp + 0x34], 0x15`），分别读取 `Above 4G Decoding` 与 `Re-Size BAR Support`；
   * 四重默认存储已同步开启 `Above 4G` + `Re-Size BAR` 并禁用 `CSM`（含显式 `EFI_IFR_DEFAULT 0x5B` 与 `Storage/Video/Other PCI OpROM = UEFI`），清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 NVRAM `StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled` (`0x0047=1`)、`Re-Size BAR Support = Enabled` (`0x0048=1`)、`CSM Support = Disabled` (`0x0074=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x007A/0x007B/0x007C=1`)、`ACPI Sleep State = Suspend Disabled` (`0x002A=0`)、`OverClocking Feature = Enabled` (`0x161E=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13DC=1`）、`CPU C State = Enable` (`0x0069=1`)、`Package C State limit = C2` (`0x006C=1`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`)、`IA/CLR/SA Offset Prefix = [-]`；
   * **`AXDM3ZH_DEF_8M.bin` / `AXDM3ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99M-DM3-V3.2/
├─ AXDM3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ AXDM3ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ AXDM3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ AXDM3ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat            # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
├─ diag/
│  ├─ AXDM3ZH_DIAG_NOS3PEI_DEF.ROM      # 单变量排查 16MB 镜像（仅移除 A134S3Pei，供编程器排查）
│  └─ AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin   # 单变量排查 8MB BIOS 区镜像（仅移除 A134S3Pei）
└─ 原厂底包/
   └─ X9DM3008.bin                      # 原厂 16MB 底包（$FID = X9DM3008）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AXDM3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `d23fdbda29922db9369f86104bc58aea` | `17c8af1106b4de7cbf7fffe56d0c9370ca32d1f290dd3dfc7b3d2df7cde8755d` |
| **`AXDM3ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `949951369913da08cb06f8146172baa9` | `2849e2cbc97513bf339cf27037a1595f96412706a460868fc51841cfc53a942a` |
| **`AXDM3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `ae05d4bb0927ab285aaf6dfd14dd4747` | `796eb375089d1b31e43903281d534e800432d56c61a6b8333fcfc7f84dd84cd4` |
| **`AXDM3ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `b7754b70805b3b7086376121ca1bea66` | `47503a7066d21932b1f87d79619e95edc0719108cbbd1bc6755d191576b3ea47` |
| [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF_8M.bin) | `8,388,608` | 单变量排查 8MB 镜像（基于 `_DEF` 仅移除 `A134S3Pei`） | `b4704bb14fd1068d84546e1eb90a4f0e` | `97e160096df2e048da9270157e4e5cf827d1119edfc8d427e59fa7b3db8f5580` |
| [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) | `16,777,216` | 单变量排查 16MB 镜像（基于 `_DEF` 仅移除 `A134S3Pei`，编程器排查用） | `5e5559607255e8b352d2e6eaa0027c80` | `1cb90c2009c3a8050c15d4a30dcbfb8bf1b99106b21e1762703779f37af4540a` |
| [`原厂底包/X9DM3008.bin`](原厂底包/X9DM3008.bin) | `16,777,216` | 原厂 16MB 底包（`X9DM3008`，2024-07-19） | `88ead35f85ee9054fc23866c6522b6f4` | `75debd9bf304d2df75f48cf555c2c0c365a444ecad11d8bba2f8f504109204e8` |

</details>
