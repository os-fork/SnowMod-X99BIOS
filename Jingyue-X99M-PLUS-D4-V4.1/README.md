# 精粤 JGINYUE X99M-PLUS D4 V4.1（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `MD4V41ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `MD4V41ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `MD4V41ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `MD4V41ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `MD4V41ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `MD4V41ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：精粤 JGINYUE X99M-PLUS D4 V4.1（单路 LGA2011-3 DDR4，16MB SPI 芯片，`$FID = X9MP2009`；**同时兼容精粤 `X99M PRO D3` 与夸克备份的 `X99M-PLUS D3 V4.1/V4.2`（`2022-06-15` 批次）**：经 [Discussion #59](https://github.com/snow930/SnowMod-X99BIOS/discussions/59) 与包内文件去重核验，原厂底包 `JGINYUE_X99M.bin` MD5 `1F7E630B4FFB5C9D8C18561857261495` 与 `X99M PLUS D3(V4.1)主板BIOS文件(1).rar` **100% 逐字节相同**；若原厂为 `2023-04-25` 批次 D3 V4.1/V4.2 请使用 [`Jingyue-X99M-PLUS-D3-V4.1/`](../Jingyue-X99M-PLUS-D3-V4.1/README.md)）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip)

基于精粤官网 `X99M PLUS D4 (V4.1)` 官方套件 [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) 内原厂未鸡血底包 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `JGINYUE / X99M / 06/15/2022`）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（配合 `PpmInitialize` 3 点安全补丁防止锁死功耗墙与倍频），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 也可直插使用。
* **自带原生 ReBAR（单开关联动，免工具）**：移植同源 `X9MP2009` 原生 `PciBus` 并绑定至 **`大于 4G 地址解码`**，清 CMOS 后开箱生效，**不需要运行 `ReBarState.exe`**（BIOS 菜单里没有独立 ReBAR 选项属正常设计）。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（及 `内存时序与电压手动调节`），默认调优 C-State（C0/C1 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示**：本固件**仅限精粤 X99M-PLUS D4 V4.1（`$FID = X9MP2009`）**；后期 **V5.X（`$FID = X9MP2014`）** 请使用 [`Jingyue-X99M-PLUS-D4-V5.X/`](../Jingyue-X99M-PLUS-D4-V5.X/README.md)，切勿混刷！本固件 **⚠️ 暂未实机测试**（已完成全部 FV/FFS 校验和、LZMA 流回环、点阵字库、四重默认存储、原厂 IFD/ME 逐字节一致校验及 DXE 审计，尚待实机反馈），首次刷写请务必保留备份并建议备好编程器。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `MD4V41ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\MD4V41\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\MD4V41\`）。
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
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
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
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`MD4V41ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`MD4V41ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`MD4V41ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 兼容默认版（`MD4V41ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？**  
A：这是**正常设计**，不是漏加！本板原厂 `JGINYUE_X99M.bin`（`X9MP2009`）菜单结构中没有预留独立的 ReBAR 控件，因此在 `高级 → PCI 子系统设置` 中，`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`。本固件已将原生 ReBAR 直接绑定到 **`大于 4G 地址解码`**（默认已开启，右侧帮助栏也有说明）：保持启用即自动开启 ReBAR；如需关闭 ReBAR，将 `大于 4G 地址解码` 设为 `禁用` 即可。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **退回原厂 16MB 底包**：将 [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f JGINYUE_X99M.bin`。
* **恢复 Win10/11 原版微码**：运行 **`微码开关工具.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于精粤官网 `X99M PLUS D4 (V4.1)` 官方套件 [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) 内原厂未鸡血底包 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `JGINYUE / X99M / 06/15/2022`）深度定制（已完成全部 FV/FFS 校验和、LZMA 流回环、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * `MD4V41ZH.ROM` 与 `MD4V41ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) 逐字节一致；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符并重算 PE CheckSum），保留原厂开机 Splash Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-MD4V41-V11` / `12/11/2026`）、Type 1、Type 2 Version（`V4.1 / SnowMod-V11`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明；
   * 从零构建 **923 字形**（103 半角 + 820 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.6 全动态鸡血 + IA/CLR/SA 独立负压 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`Uncore (SA) = 0x1684/0x1686`、`CLR Min Ratio = 0x17A7`）注入 `A134C001` v5.6 驱动（`19,968 B` PE），支持全动态睿频解锁、PL1/PL2 IFR 读取 + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进）；
   * 已对 **`PpmInitialize (3FFCAE95)`** 应用 3 点安全补丁并重算 PE OptionalHeader `CheckSum`，防止 `ExitPmAuth` 锁死功耗墙与 PCU CSR。
4. **隐藏超频与内存时序菜单解锁（`$SPF` `+15` 精确平移）**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；
   * 在 `Memory Configuration (0x0004)` 内插入 15 字节 `EFI_IFR_REF`（`0x0081 Memory Timings & Voltage Override`）入口，并同步将 `$SPF (FE612B72)` 内全部 **`2,110` 处** `Platform` IFR 偏移（`>= 0x22214`）精确平移 `+15` 字节。
   * **`SnowMod-MD4V41-V11` 修复记录**：同步修复 `$SPF + 0x7AB98` 处 `Platform` FormSet 包长度（`207019 → 207034`，`+15`）、`A134C001` 小端序 `DEPEX`、PAD GUID 规范化及 `FV_MAIN` `17088572` 16 字节对齐。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   * 从 `FV[2]` `17088572` 中仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，完整保留末尾 `MPDT` 与全部非微码 `FIT` 条目（保持 `FIT[0].C_V = 0` 原厂约定）。
6. **移植同源原生 `PciBus` Resizable BAR 引擎（路径 B：与`大于 4G 地址解码`联动）**
   * 本板原厂 `PciBus (3C1DE39F)` 不含 PCIe ExtCap `0x15` 分支；移植同源 `X9MP2009`（`Jingyue-X99M-PLUS-D3-V4.1`）已验证重定位好的原生 ReBAR `PciBus`（`GetPolicy` 按 `Setup` 长度 `0x7D` 重定位，并将 ReBAR 策略字节直接绑定至 `Setup[0x47] Above 4G Decoding`）；
   * 清 CMOS 后开箱默认开启 `Above 4G` 并禁用 `CSM`，进系统即可开启原生 ReBAR，无需运行 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled`（`0x0047=1`，联动开启原生 ReBAR）、`CSM Support = Disabled` (`0x0073=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x0079/0x007A/0x007B=1`)、`ACPI Sleep State = Suspend Disabled` (`0x002A=0`)、`OverClocking Feature = Enabled` (`0x161E=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13DC=1`）、`CPU C State = Enable` (`0x0069=1`)、`Package C State limit = C0/C1` (`0x006C=0`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`)、`IA/CLR/SA Offset Prefix = [-]`；
   * **`MD4V41ZH_DEF_8M.bin` / `MD4V41ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-PLUS-D4-V4.1/
├─ MD4V41ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ MD4V41ZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ MD4V41ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ MD4V41ZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat            # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ 原厂底包/
   └─ JGINYUE_X99M.bin                 # 原厂 16MB 底包（$FID = X9MP2009）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MD4V41ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `96b74bc80a374e36a4b5d73ed093a5f6` | `79019fa234c4e3820655422872f4d942039558e50d5b7c84a3c95c972677bd7f` |
| **`MD4V41ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `00e59734a1ad9399f02e5d77c960e3bf` | `559e4923e07a380b28b0d6f1d3ed6b0f78aedbd04569b288746aaa8ddf0f481e` |
| **`MD4V41ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `1f0841fef0ac2ee14ec84ac6ef3c26d7` | `38454beef621453c03e4c4edbdd19b1995b33f8c02205c47f8a2ffec985fb6ae` |
| **`MD4V41ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `8eac6047e8bed9284dc7377c349b3976` | `859b1b2d25e26aaef13ae6340da5daa9208a53d9cf2abb85bcda9f5f6f4f859d` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | `16,777,216` | 原厂 16MB 底包（`X9MP2009`，2022-06-15） | `1f7e630b4ffb5c9d8c18561857261495` | `30c2072cd3be9c2aa9fd2fad1d81d6f3c8c6f6620e157731a52d4d5ce08950f9` |

</details>
