# 华南金牌 HUANANZHI X99-F8D PLUS V1.2 双路（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `F8DPV12ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `F8DPV12ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `F8DPV12ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `F8DPV12ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `F8DPV12ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `F8DPV12ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 HUANANZHI X99-F8D PLUS V1.2 双路（LGA2011-3 DDR4，正统 Intel C612 服务器南桥 `SPS 3.1.3.72`，`NCT5532D`，双 Realtek 千兆网卡 (`RtkUndiDxe`)，`$FID = X9F8P003`，`2022-12-10`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/F8DPV12/Huananzhi-X99-F8D-PLUS-V1.2-flash-kit.zip) ｜ [English](README_EN.md)

基于华南金牌官方包 `X99-F8DPLUSV1.2 22-12-10.rar` 内原厂底包 [`原厂底包/F8DPV12.bin`](原厂底包/F8DPV12.bin)（`$FID = X9F8P003`，`2022-12-10`，GitHub Discussion #53 / #43 征集）深度定制，完整保留原厂前 8MB IFD/SPS (`3.1.3.72`)、原厂 SMBIOS/DMI 硬件标识、Super I/O (`NCT5532D`) 与板载双 Realtek 千兆网卡 (`RtkUndiDxe`) 支持；提供中英对照与批注菜单、`A134C001` v5.1 + `F8dp12MpAll` 双路全动态鸡血、IA/CLR/SA 三路负压、功耗墙解耦、S3 唤醒保活与同源移植的原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `818` 宽，共 `921` 字形），**0 缺字**、无空白点阵、术语黑名单 0 命中。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.6 主引擎（`IntelSetup = 0x17CB`，诊断变量 `Sm17CBA134D`）与双路同步伴生驱动 `F8dp12MpAll`，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；**在 BIOS 中配置一次即可同步作用于两颗 CPU**；插 E5 v4 自动跳过倍频解锁并保留调压。
- **移植同源原生 Resizable BAR 开箱即用（免工具）**：移植 `Huananzhi-X99-F8D-V2.0`（`F8DV2ZH_8M.bin`）同源原生 `PciBus`（`69,376 B`，与本板同为 `Setup = 0x7D`，零重定位精确匹配），直接绑定至 **`大于 4G 地址解码`（`Above 4G Decoding @ Setup[0x48]`）**，无需独立的 `Re-Size BAR Support` 选项；甜点预设版默认开启 `Above 4G Decoding` 并关闭 `CSM`，**不需要运行 `ReBarState.exe`**。
- **隐藏菜单解锁 + S3 / WOL 保留**：解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）与 `0x0381`（`XE Ratio Limit`），并插入 **`Form 0x0081`**（15B `EFI_IFR_REF`，`Memory Timings & Voltage Override`）且全量同步 `$SPF`；完整保留原厂 **`Lan Wake up Control = Enabled`**（`Setup[0x73]=0`）与 `Other PCI OpROM = UEFI`（`Setup[0x7C]=1`）；原厂底包即已默认开启 `ACPI Sleep State = S3`（`Setup[0x2A]=2`），甜点预设版同步调优封装 `C2`、关闭 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板版本与内存类型（DDR4 双路，严禁跨刷）**：本固件**仅限华南金牌 HUANANZHI X99-F8D PLUS V1.2 双路（DDR4，正统 Intel C612 服务器南桥 `SPS 3.1.3.72`，`$FID = X9F8P003`，`2022-12-10`，16MB SPI Flash，`NCT5532D`）**；**严禁与 `X99-F8D PLUS V1.3 (X9F8P009)`、`X99-F8D V2.0/V3.x` 或 `X99-T8D (DDR3)` 跨刷，跨刷必砖！** 本版本容器、PE 校验和、ReBAR 重定位、IFR 表单与字库覆盖检查均已通过，但**暂未实机测试**，首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `F8DPV12ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\F8DPV12\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/SPS，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `C:\F8DPV12\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 双路平台只需设定一次，`F8dp12MpAll` 会自动将 Socket 0 的 MSR 与 PCU CSR `Tau` 同步至 Socket 1，两颗 CPU 同步生效。进入 **`Intel 平台设置 → 超频设置`** 按需微调：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点预设版已默认） | 鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（甜点预设版已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |
| `功耗限制 → 长时/短时功耗限制` | `0`（Auto）或手动设值 | `0` 按 CPU 出厂熔丝 TDP 运行；手设上限 `300W / 350W` 且 `PL2 ≥ PL1` |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.6 保留 OC Mailbox 防溢出保护 `<= 1000 mV`（锁倍频 E5-26xx v3 仅支持 `[-]`；不锁倍频 XE / 16xx v3 已支持 `[+]` 与固定电压 Override）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 Win10/11 微码开关与验证（仅 E5 v3 鸡血需要）

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版已内置移植原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题、WOL 排查与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`F8DPV12ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`F8DPV12ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`F8DPV12ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`F8DPV12ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 是否为启用、`CSM` 是否为禁用（本版 ReBAR 直接绑定 `Above 4G Decoding @ Setup[0x48]`，无独立 `Re-Size BAR Support` 开关，也无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：网络唤醒 (WOL) 不生效怎么排查？**  
A：本版甜点预设版与 `_DEF` 均完整保留原厂 **`Lan Wake up Control = Enabled`**（`Setup[0x73]=0`）。请检查：
1. BIOS 中 `网络唤醒控制 (Lan Wake up Control)` 确认为 `启用`；`断电恢复状态 (AC Power Loss)` 建议设为 `Power Off` 或 `Last State`；
2. 操作系统/驱动侧需启用 WOL（Windows 网卡属性勾选“魔术封包唤醒”，Linux 执行 `ethtool -s eth0 wol g`）；本板为双 Realtek 千兆网卡 (`RtkUndiDxe`)，ESXi 下 Realtek 驱动在系统正常关机时可能不会配置 PHY 进入 Magic Packet 监听模式，建议改用支持 `WakeOnMagicPacket` 的驱动，并在 S5 关机后确认网口指示灯仍常亮/闪烁；若关机后网口灯彻底熄灭，说明系统关机流程切断了网卡 PHY 供电。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/F8DPV12.bin`](原厂底包/F8DPV12.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f F8DPV12.bin`（或编程器整片写入）。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌官方包 `X99-F8DPLUSV1.2 22-12-10.rar` 内原厂底包 `F8DPV12.bin`（`$FID = X9F8P003`，`2022-12-10`，GitHub Discussion #53 / #43）深度定制（已完成容器校验、SimpleFont 零缺字校验、术语黑名单校验与 DXE 审计）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / SPS / SMBIOS）**
   * 保留原厂前 8MB IFD 与 Intel C612 `SPS 3.1.3.72`、原厂 SMBIOS/DMI 硬件标识、Super I/O `NCT5532D` 与板载双 Realtek 千兆网卡 (`RtkUndiDxe`) 支持；
   * `AMITSE.efi` 顶底栏与开机热键更新为 `SnowMod-X99BIOS`；
   * 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`），品牌标识 `SnowMod-F8DPV12-v5.6`，**完整保留原厂 Type 2 主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与防乱码警示；
   * 嵌入 **921 字形**（`103` 半角 + `818` 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，验证结果：`SimpleFont coverage: 921 glyphs (103 narrow + 818 wide), missing_glyphs=0`、`Dirty mistranslation blacklist hits: 0`、`ALL VERIFICATION CHECKS PASSED!`。
3. **双路 v5.1 驱动栈（`A134C001` v5.5 + `F8dp12MpAll` + `A134S3Pei`）**
   * 内置 `A134C001` v5.6（GUID `A134C001-0001-4C34-9A00-000000000001`，适配本板 `IntelSetup = 0x17CB`，诊断变量 `Sm17CBA134D`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 同步双路伴生驱动 `F8dp12MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）在 DXE 期将 Socket 0 的 MSR 与 PCU CSR `Tau` 镜像同步至 Socket 1，**单次 BIOS 配置即同步作用于两颗 CPU**；
   * 对 `PpmInitialize`（`sigB`，`15,008 B`）应用 3 点防覆写补丁；
   * 在 `FV[2]` 注入 32 位 XIP PEI 驱动 `A134S3Pei`，实现 S3 唤醒全状态恢复；
   * DXE 审计 3/3 通过（`A134C001`、`F8dp12MpAll`、`SnowModBrandDxe`，均无告警）。
4. **同源移植原生 `PciBus` Resizable BAR**
   * 移植 `Huananzhi-X99-F8D-V2.0`（`F8DV2ZH_8M.bin`）同源原生 ReBAR `PciBus`（`69,376 B`），与本板 `Setup = 0x7D` 零重定位精确匹配；
   * 直接绑定至 **`Above 4G Decoding @ Setup[0x48]`**（无需独立 `Re-Size BAR Support` 选项），甜点预设版默认启用 `Above 4G Decoding` 并禁用 `CSM`，清 CMOS 后无需 `ReBarState.exe`。
5. **隐藏菜单解锁、`$SPF` 同步与 S3 / WOL 默认值**
   * 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，并插入 **`Form 0x0081`**（15B `EFI_IFR_REF`，`Memory Timings & Voltage Override`）且全量同步 `$SPF` 偏移；
   * 保留原厂 `Lan Wake up Control = Enabled`（`Setup[0x73]=0`）与 `Other PCI OpROM = UEFI`（`Setup[0x7C]=1`）；
   * 原厂底包已默认开启 `ACPI Sleep State = S3`（`Setup[0x2A]=2`），甜点与 `_DEF` 均保持启用；甜点预设版同步调优封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`；
   * **`F8DPV12ZH_DEF_8M.bin` / `F8DPV12ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将默认存储恢复为原厂默认设置（保持原厂 CSM 开启）。
6. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，锁定 `MPDT` / `FIT`）**
   * 底包微码：`0x0306F1 (rev=0x80000013)`、`0x0306F2 (rev=0x3D)`、`0x0406F0 (rev=0x14)`、`0x0406F1 (rev=0xB000038)`；
   * 魔改后仅移除 Haswell-EP `0x0306F2 (rev=0x3D)`，保留 `0x0306F1 (rev=0x80000013)`、`0x0406F0 (rev=0x14)` 与 E5 v4 `0x0406F1 (rev=0xB000038)`，同步更新 `FIT` 并严格锁定末尾 `MPDT`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-F8D-PLUS-V1.2/
├─ F8DPV12ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/SPS）
├─ F8DPV12ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ F8DPV12ZH.ROM                          # 16MB 完整镜像（原厂 IFD/SPS + 魔改 BIOS 区）
├─ F8DPV12ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat              # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # 中英文说明文档
└─ 原厂底包/
   └─ F8DPV12.bin                          # 原厂 16MB 底包（$FID = X9F8P003，2022-12-10）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`F8DPV12ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `605138e6e05e2334013288c28e3eebad` | `3b902d40f0fea01b5837fca75b12e8704142c7c11a3d2b1c9a9c02d469d484dd` |
| **`F8DPV12ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `a6d7d5e7a2de60fed702a20193a8a420` | `122a1889ac3cdfd63a65d7eb2375a6a38fdea6e22c5f408408404a3a20631ee8` |
| **`F8DPV12ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/SPS 与原厂逐字节一致） | `c64a544ee8fb3bbed6879730fe648349` | `278ffd85b3579775074d35844efd1cbd86308bfcb93d9f3541ad31971478d19a` |
| **`F8DPV12ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/SPS，保持原厂默认设置，老显卡兼容） | `7b6b8a6fb083666a209f08223a3f17fa` | `b1236c0f1433124a0ec86d2e732413d7865da599458c8b98e1bb5dcf99afcd71` |
| [`原厂底包/F8DPV12.bin`](原厂底包/F8DPV12.bin) | `16,777,216` | 原厂 16MB 底包（`$FID = X9F8P003`，`2022-12-10`） | `79BE30D903C458F411AF32CC06C9486A` | `657368742AA47515BA4BBC45F5E30E6793C1B212058BFD6FBC217D13C3DC69DA` |

</details>
