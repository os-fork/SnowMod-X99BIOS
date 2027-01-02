# 精粤 JGINYUE X99 TITANIUM D4 大板 V1.21（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `TID4ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `TID4ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `TID4ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `TID4ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `TID4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `TID4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：精粤 JGINYUE X99 TITANIUM D4 大板 V1.21 / V1.01（单路 LGA2011-3 DDR4，桌面 8 系芯片组 ME，`$FID = X99H8816`，`2023-12-06` 原厂还原底包，16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（GitHub 玩家 [Zhyupe2468](https://github.com/snow930/SnowMod-X99BIOS/discussions/61) 实测打卡：V1.01 原厂板通刷成功，ME 与 `$FID` 完全一致；`E5 2690 v3` + DDR4 12G（8+4）+ GT 720/P106-100，甜点预设版点亮，动态全核 3.5GHz，IA `-60 mV` / CLR `-50 mV` / SA `-30 mV` 稳定运行；`Above 4G` 已开启，混插内存建议保持 CR 2T；QQ 群友 **亚** 实测打卡（2026-12-24）：`E5-2696 v4` + 32 GB DDR4（4×8 GB / 2400 MHz）+ `AMD Radeon RX 580 2048SP`（GPT），`SnowMod-TID4-v5.1` 更新成功并正常进系统）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip) ｜ [English](README_EN.md)

基于精粤官网 **X99 TITANIUM D4 大板 V1.21** 套件（`2024-05-08` 包内 `1.bios还原U盘自动刷` 原厂还原底包 [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin)，`$FID = X99H8816`，SMBIOS `Intel / JGINYUE X99 TITANIUM D4`，`12/06/2023`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 硬件标识与板载硬件驱动；提供中英对照与批注菜单、`A134C001` v5.1 全动态鸡血与三路负压、功耗墙解耦、S3 唤醒恢复与原厂原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `786` 宽，共 `889` 字形），**0 缺字**、无空白点阵。
- **全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.6 主引擎（适配本板 `0x17A4` `IntelSetup` 结构）与 `A134S3Pei` S3 唤醒恢复驱动，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：启用大板官方原厂 `PciBus`（`69,440 B`）原生 PCIe ExtCap `0x15` ReBAR 支持（`Setup[0x34] Above 4G` + `Setup[0x35] Re-Size BAR`）；甜点预设版默认开启 `Above 4G Decoding`、`Re-Size BAR Support` 与 `UEFI OpROM` 并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **微码精简 + 隐藏菜单解锁与稳定调优**：仅移除 `17088572` 实微码区内的 `0x306F2`（保留 E5 v4 `0x0406F1` rev `0xB00002E` 与 `MPDT`，同步更新 `FIT`）；解锁 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与 `Memory Timings & Voltage Override`；甜点预设版默认开启超频、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严格核对版本，严禁与共 `$FID` 的其他精粤板混刷**：`$FID = X99H8816` 为精粤部分 8 系/9 系桌面南桥公版共用代号。本固件仅适用 **精粤 X99 TITANIUM D4 大板 V1.21 / V1.01（DDR4，`12/06/2023` 原生 ReBAR 底包，16 MB SPI Flash；V1.01 已社区实测与 V1.21 的 `$FID` 及 ME 校验一致并通刷成功）**，**严禁刷入 DDR3 的 `X99M-H D3` 或 `X99-TI D3/D4 PLUS`（`J99TI302`）**！本版已获 **✅ 社区已实测**，刷前仍请务必核对型号并做好备份。
> 2. **按显卡选择 `[1]` 或 `[2]`**：
>    - 现代支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点预设版**（`TID4ZH_8M.bin`，默认关 CSM、开 Above 4G/原生 ReBAR）；
>    - 老显卡、无 GOP 亮机卡或 MBR 引导，请选 **`[2]` 兼容默认版**（`TID4ZH_DEF_8M.bin`，保留全部魔改功能与菜单解锁但四重默认恢复原厂设置）。
> 3. **强烈推荐仅刷 8 MB BIOS 区**：优先运行 **`一键刷写BIOS.bat`**（自动备份原片至 `本机本机备份/<run>-BIOS备份.bin`、8MB 硬拦截与 `SHA256` 回读校验）。编程器夹子刷写时必须整片写入 16 MB `.ROM`（严禁夹写 `_8M.bin`）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `D:\TID4\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 进入 **`Intel 平台设置 → 超频设置`** 按需微调（默认 `0 mV` 起步）：
   - `超频功能总开关 = 启用`（甜点预设版已默认）、`核心/环形总线/非核心电压偏移` 建议从 `-50 mV` / `-35 mV` / `-20 mV` 起步，**`偏移符号` 必须选 `[-]`**；
   - `CPU C 状态控制` 已默认设为 `C2 状态` / `C3 禁用` / `C6 禁用`。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）

- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与校验值</summary>

1. **驱动与偏移适配（`A134C001` v5.6 + `A134S3Pei`）**：
   - `IntelSetup` `0x17A4` 字节（`OC_FEATURE=0x15F8`、`CORE_MV=0x161E`、`CLR_MV=0x1659`、`SA_MV=0x165E`），诊断变量 `Tid4A134Dig`；`FV[2]` 注入 32 位 XIP `A134S3Pei`；`PpmInitialize` (`3FFCAE95`, `15,008 B` `sigB`) 应用 3 点补丁并保留外层 `0x13 DXE_DEPEX`。
2. **微码清理与品牌印记**：
   - 从 `FV[2]` 实微码 `17088572` 移除 `0x306F2` rev `0x3D`（`0x8400` B），保留 E5 v4 `0x0406F1`（rev `0xB00002E`）与 `MPDT`，更新 `FIT`；`AMITSE` 顶底栏与开机热键（`<DEL> / <ESC>`）原位更新；注入 `SnowModBrandDxe`（`SnowMod-TID4-v5.5`，保留原厂 Type 2 `Intel / JGINYUE X99 TITANIUM D4`）。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TID4ZH_8M.bin`** | 8,388,608 | `5cb04e2fc25a32b0cecc80dd5372b040` | `1258edccc27dcc6d66a0d1f3fdeabefa2f66b69d01b2816573b40ba7b33d30d6` |
| **`TID4ZH_DEF_8M.bin`** | 8,388,608 | `4c3201035960c2655a99b41d9e3654d2` | `32a97aa32e9644041b76536dd0b8c4170f12cdfc13d62288153db5a03b3d0ad5` |
| **`TID4ZH.ROM`** | 16,777,216 | `7a1d03886716c48c514cadedcabd3f8f` | `9f33529e5f2e4b0755caeacaf6e9ee1a7416b12b45d0359280093b4b66f31420` |
| **`TID4ZH_DEF.ROM`** | 16,777,216 | `9274fedd0b74ccae37e898511cd1ab9c` | `0c8699f7c9f3362c99f8742c0b2262d6e3770ce7f88a5f82141886c0f1f175b0` |
| [`原厂底包/JGINYUE_X99M.bin`](原厂底包/JGINYUE_X99M.bin) | 16,777,216 | `769c5792ff5e319c2c0bbe93803d9842` | `3baa38e3d705a8bbcf7ec036f269aea40fc894ea42d95e2ba1ff9b36fd15d9f5` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
