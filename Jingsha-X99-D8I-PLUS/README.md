# 劲鲨 JINGSHA X99-D8I+ / X99-D8I（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `D8IZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `D8IZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `D8IZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `D8IZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `D8IZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `D8IZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：劲鲨 JINGSHA X99-D8I+ / X99-D8I（单路 LGA2011-3，`$FID = X99-D007`，`Ver: X99-D8I 007` / `10/17/2020`，16 MB SPI Flash，两款实为同一原厂底包且 IFD/ME/驱动完全一致，可直接通用，无需另提 X99-D8I 适配需求；严格不含双路伴随驱动）
> **验证状态**：✅ 社区已实测（官网玩家实测 E5-2698 v3 正常点亮并开启 ReBAR；2026-12-31 QQ 群友 **2698v3-劲鲨d8i** 实测 **X99-D8I** 主板搭配 `E5-2698 v3` 编程器写回原版 BIOS 后再刷入最新 `v5.5` 8 MB 定制镜像完美使用；延续 `v5.3` 修复旧版卡 POST `79` 问题并在 `v5.4` 补全 FV1 NVRAM 链尾默认值同步后统一升级至 `v5.5`；已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `UEFIExtract` 0 告警终检）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip) · [📄 官方原厂底包备份](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom)

本定制版 BIOS 基于劲鲨 **X99-D8I+** 原厂 16 MB 固件 [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom)（`$FID = X99-D007`，`Ver: X99-D8I 007` / 日期 `10/17/2020`）深度定制，带来**中英对照与批注菜单、E5 v3 全核鸡血与三路独立降压、原生 Resizable BAR 开箱启用与隐藏内存时序解锁**，并完整保留原厂 IFD/ME 与硬件驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字、不缺字不乱码。
- **E5 v3 全核鸡血 + 三路独立降压降温**：注入 `A134C001` v5.6 驱动，开机自动解锁全核最高睿频，支持在 BIOS 内直接调节 Core / Ring / SA 负压偏移与限频（无需反复重刷 BIOS）。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植同源原生 `PciBus` ReBAR 驱动并与“大于 4G 地址解码”单开关联动，甜点预设版默认开启纯 UEFI 与 ReBAR，直接发挥现代独显性能。
- **隐藏超频与 `0x0081` 内存时序全面解锁**：开放原厂隐藏的超频菜单以及 `Memory Timings & Voltage Override` 入口，可在 BIOS 中直接微调内存时序与电压。
- **精准微码清理 & 稳态预设**：清理 `0x306F2` 微码并保留 E5 v4 `0x406F1` 支持与 `MPDT`，默认启用 C0/C1 封装限制与稳态电源设置，兼顾高温降压稳定性。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **劲鲨 JINGSHA X99-D8I+ / X99-D8I（`$FID = X99-D007`，`Ver: X99-D8I 007` / `10/17/2020`，8 系拆机桥 `ME 9.1.40.1000` / `PCHSTRP0 = 0x0020D783`，两款同底包通用；单路 LGA2011-3，16 MB SPI Flash，严格不含双路伴随驱动）**。本固件已升级至 **`SnowMod-JSD8I-v5.6`**（v5.3 及最新 v5.5 8MB 均已 ✅ 社区实机验证正常使用），刷写前仍请保证供电稳定并做好备份。
> 2. **按显卡新旧选择 `[1]` 甜点预设版或 `[2]` 兼容默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点预设版**（默认关闭 CSM、开启 Above 4G/ReBAR 与调优预设）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 兼容默认版（`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`一键刷写BIOS.bat`**，只刷写 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Jingsha-X99-D8I-PLUS` 目录放到**纯英文短路径**下（如 `D:\D8I\`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**。脚本会自动硬件预检、将当前 BIOS 区备份为 **`本机本机备份/<run>-BIOS备份.bin`**，根据你的选择（`[1]` 或 `[2]`）写入镜像并执行 `fc /b` 回读校验（FPT 提示时按 **`Y`**）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 ReBAR（`Above 4G`）、纯 UEFI 与 C0/C1 封装限制均已甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 如需降压降温或手动锁频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Windows 10/11 微码安全旁路
- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`D8IZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`D8IZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`D8IZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点预设版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 的亮机卡无法在纯 UEFI 模式下显示画面。
  - 可先清 CMOS 或暂换支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；也可以重刷时选择 **`[2]` 兼容默认版（`D8IZH_DEF_8M.bin` / `D8IZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用的是甜点预设版（或已在 BIOS 中确保 **`大于 4G 地址解码 (Above 4G Decoding)` = `启用`** 且 **`CSM 兼容支持` = `禁用`**）。
  - 注意：本板已将原生 ReBAR 直接与 **`大于 4G 地址解码`（`Setup+0x1E`）单开关联动**，BIOS 菜单中没有单独的 `Re-Size BAR` 选项属于正常现象，无需再找其他开关，也无需运行 `ReBarState.exe`；同时需确保显卡/驱动支持且系统为 GPT 纯 UEFI 引导。
- **Q：怎么回退到刷机前或官方原厂底包？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  - **回退到官方原厂底包**：将 [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) 复制到同级目录并执行 `fptw64.exe -f Jingsha_X99-D8I-PLUS_orig.rom`（或用编程器刷回）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`微码开关工具.bat`** 按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `D8IZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom)（原文件 `劲鲨 X99-d8i+2020原bios.rom`，`$FID = X99-D007`，平台串 `Ver: X99-D8I 007` / 日期 `10/17/2020`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`JINGSHA / X99-D8I`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-JSD8I-v5.5`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **906 字形**（103 半角 + 803 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5.6 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17A4`**，`OverClocking Feature = 0x15F8`、`Core Max OC Ratio = 0x161A`、`Core Voltage Offset = 0x161E`、`CLR Max OC Ratio = 0x1655`、`CLR Voltage Offset = 0x1659`）注入单路 `A134C001` v5.6 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA / CLR / SA 三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进），`MSR 0x610` 与 PCU CSR **`0x0A0040E8 / 0x0A0040EC`** 同步 RMW（禁设 Lock）并对 `PpmInitialize (3FFCAE95)` 打 3 处防覆写/防锁死补丁（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **移植同源原生 `PciBus` Resizable BAR（绑定 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动）**
   - 原厂 `PciBus` 不含 ExtCap `0x15` ReBAR 分支，已从同源 `Koenao-X99D4M4` 移植原生 `PciBus (3C1DE39F)` 并指令级重定位至本板 `Setup(0x55)` / `IntelSetup(0x17A4)` / `Above 4G (0x1E)`；默认开启 `Above 4G Decoding` 并禁用 `CSM`，开箱自动启用原生 ReBAR（免 `ReBarDxe` 与 `ReBarState.exe`）。
5. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`，插入 15 B `REF` 开放 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `$SPF (FE612B72)` 内 **2,028 处**指针精确 `+15` 平移校验。
   - **`SnowMod-JSD8I-v5.4` 修复记录（补全 FV1 NVRAM 默认值链尾，`v5.5` 完整沿用）**：v5.3 只同步了 FV0 的 Setup/IntelSetup 链尾与两份 StdDefaults，漏了 FV1 的 Setup（5 B）/IntelSetup（25 B）链尾（仍是原厂值：CSM=Enabled、Above4G=Disabled、Video=Legacy），会出现「恢复默认能出启动项、改设置保存重启后又消失」；v5.4（`12/15/2026`）将 FV1 两个链尾同步为各自 StdDefaults（`_DEF` 为原厂默认），后续已统一升级至 `SnowMod-JSD8I-v5.5`（`12/23/2026`）。
   - **`SnowMod-JSD8I-v5.3` 修复记录（解决卡 POST `79`）**：基于原厂底包改为 **`FV[2]` 零挪动原地 `PAD (0xF0)` 封装**（不再压缩前移未改动原厂模块），将微码区 `MPDT` 尾标严格保留在原厂 FFS 末尾 `0xeaa260`（`end - 0x10`），并同步修复 `AMITSE` PE 头 `DataDirectory[2].Size`（`0x2258 → 0xA609`）；实机验证完整版（含原生 `PciBus` ReBAR 与 `A134C001`）正常点亮。
6. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 移除 2 份 `0x000306F2` 微码并紧凑前移，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000021`**（2017-03-01）及 `MPDT`，同步维护 `FIT`。
7. **四重默认存储全同步**
   - 甜点预设版配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C0/C1`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
   - 兼容默认版（`D8IZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`原厂底包/` 文件夹说明**：本目录 [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Jingsha-X99-D8I-PLUS/
├─ D8IZH_8M.bin                          # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ D8IZH_DEF_8M.bin                      # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ D8IZH.ROM                             # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ D8IZH_DEF.ROM                         # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat        # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat             # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # 本说明文档
└─ 原厂底包/
   └─ Jingsha_X99-D8I-PLUS_orig.rom      # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D8IZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `6e2b97d17c62888315619418f5047c14` | `8c51edc6701e55e9d4b539ca59672bc241028f0d9a54b6053555a24d2debea3e` |
| **`D8IZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `1c951580bcd756d4949a5f7789a10c43` | `b0d9c01e3cbdcee2c3ba623db853d60628db8ad4e418d6f7a06b34bd1ed12e7f` |
| **`D8IZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `226bf454c8b6dcbed53f5225c3dc8d5b` | `99a671654721eaf21aacda57c44fe26268ecc3e75b9176a66758a3e6411c4aff` |
| **`D8IZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `33185a5ff5358a39090c302cc8a1a2fd` | `9a190686a9cf2f10969bf4ab66d26dead34458afb11a7e4e18b749726a099e74` |
| [`原厂底包/Jingsha_X99-D8I-PLUS_orig.rom`](原厂底包/Jingsha_X99-D8I-PLUS_orig.rom) | `16,777,216` | 原厂 16MB 底包 | `8fbd40849bc15feeccd3418a71c4ccd9` | `a2cefde0e7007df9dd4f9400b68fcb1d023e629aa3af6221e00c1ecf27fb4fa2` |

</details>
