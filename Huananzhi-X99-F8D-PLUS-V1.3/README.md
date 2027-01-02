# 华南金牌 HUANANZHI X99-F8D PLUS V1.3 双路（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `F8DPZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `F8DPZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `F8DPZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `F8DPZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `F8DPZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `F8DPZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 HUANANZHI X99-F8D PLUS V1.3 双路（LGA2011-3 DDR4，12 层板，8+8 相供电，双 RTL8125BG 2.5G 网卡，`$FID = X9F8P009`，`2023-12-12`，16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（GitHub 玩家 [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453) 实测通过：双路正常点亮、鸡血解锁 38x、原生 ReBAR 版与温度均正常；PL Auto 下满载 ~30x 属出厂熔丝功耗墙正常行为）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip) ｜ [English](README_EN.md)

基于华南官方 **X99-F8D PLUS V1.3** 官网原厂底包 [`原厂底包/F8DPV13.bin`](原厂底包/F8DPV13.bin)（`$FID = X9F8P009`，`2023-12-12`，C612 SPS `3.72.0.0`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 硬件标识、Super I/O 与双 RTL8125BG 2.5G 网卡支持；提供中英对照与批注菜单、`A134C001` v5.1 + `F8dpMpAll` 双路全动态鸡血、三路负压、功耗墙解耦、S3 唤醒保活与原厂原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `810` 宽，共 `913` 字形），**0 缺字**、无空白点阵。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.6 主引擎、`F8dpMpAll` 双路同步驱动与 `A134S3Pei` S3 唤醒恢复驱动，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：启用官方底包 `PciBus`（`69,312 B`）原生 ReBAR（含 PCIe ExtCap `0x15` 枚举），甜点预设版默认开启 `Above 4G Decoding`、`Re-Size BAR Support` 与 `UEFI OpROM` 并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **微码精简 + 隐藏菜单解锁与稳定调优**：仅移除 `17088572` 实微码区内的 `0x306F2`（保留 E5 v4 `0x0406F1` 与 `MPDT`，同步更新 `FIT`）；解锁 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与 `Memory Timings & Voltage Override`；甜点预设版默认开启超频、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest` 并默认开启 `S3` 挂起到内存。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严格核对批次，严禁与老款 F8D 混刷**：本固件仅适用 **华南金牌 X99-F8D PLUS V1.3 双路（`$FID = X9F8P009`，`2023-12-12`，双 2.5G 网卡，16 MB SPI Flash）**。**严禁刷入老款 `X99-F8D V2.0`（`X9F8D006`）或 `X99-F8D V3.x`（`X9F8D012`）**，跨刷必砖！现已获 **✅ 社区已实测**（[Issue #34](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453) 玩家 GaleFu 反馈双路点亮、鸡血 38x、原生 ReBAR 与温度均正常；默认 `PL = Auto` 下满载 ~30x 属出厂熔丝功耗墙正常行为），刷前仍请务必核对批次并做好备份。
> 2. **按显卡选择 `[1]` 或 `[2]`**：
>    - 现代支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点预设版**（`F8DPZH_8M.bin`，默认关 CSM、开 Above 4G/原生 ReBAR）；
>    - 老显卡、无 GOP 亮机卡、传统 MBR 引导或不确定兼容性，请选 **`[2]` 兼容默认版**（`F8DPZH_DEF_8M.bin`，保留全部魔改功能与菜单解锁但四重默认恢复原厂设置）。
> 3. **强烈推荐仅刷 8 MB BIOS 区**：优先运行 **`一键刷写BIOS.bat`**（自动备份原片至 `本机本机备份/<run>-BIOS备份.bin`、8MB 硬拦截与 `SHA256` 回读校验），不触碰原厂 IFD 与 ME。编程器夹子刷写时必须整片写入 16 MB `.ROM`（严禁夹写 `_8M.bin`）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `D:\F8DP\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 进入 **`Intel 平台设置 → 超频设置`** 按需微调（双路平台只需设定一次，`F8dpMpAll` 会自动同步至双路两颗处理器）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点预设版已默认） | 动态鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时高载可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做稳定性测试（有效 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动） | 降 1~2 档可改善大内存多通道满载稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 有效 `5–110 mV`；须选 **`[-]`** |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态 / C3 / C6` | `C0/C1 状态` / `禁用` / `禁用` | 降低负压轻重负载切换掉压风险与核间唤醒延迟 |
| `功耗限制 → 长时/短时功耗限制` | `0`（Auto）或手动设值 | `0` 按 CPU 出厂熔丝 TDP 运行；手设上限 `300W / 350W` 且 `PL2 ≥ PL1` |

> [!WARNING]
> 三路电压偏移的 **`偏移符号` 必须选 `[-]`**！驱动只处理负压，`[+]` 正压会被忽略。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）

- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与校验值</summary>

1. **双路驱动架构（`A134C001` v5.6 + `F8dpMpAll` + `A134S3Pei`）**：
   - 适配本板 `IntelSetup` 结构体（`0x17EC` 字节：`OC_FEATURE=0x163F`、`CORE_MV=0x1665`、`CLR_MV=0x16A0`、`SA_MV=0x16A5`），诊断变量 `F8dpA134Dig` / `F8dpMpAll*`；`F8dpMpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）在 DXE 期赶在 `ExitPmAuth` 之前同步双路两颗 CPU；`FV[2]` 注入 32 位 XIP `A134S3Pei` 实现 S3 唤醒全状态恢复。
2. **`PpmInitialize` (`3FFCAE95`) 3 点补丁**：
   - `15,040 B` `sigA`：`+0x1FA0` (`72 08 → EB 08`)、`+0x3003` (`0F 83 → 90 E9`)、`+0x32D2` (`0F 83 → 90 E9`)，重算 PE `CheckSum` 并保留外层 `0x13 DXE_DEPEX`。
3. **微码清理与 `FIT` / `MPDT` 保护**：
   - 仅从 `FV[2]` 实微码 `17088572` 中移除 `0x306F2` rev `0x3D`（`0x8400` B），前移 `0x406F0` / `0x406F1`（E5 v4 rev `0xB000038`），保留 `MPDT` 并同步更新 `FIT`（不动 `FV[1]` 空微码占位 FFS）。
4. **品牌印记（`AMITSE` + `SnowModBrandDxe`）**：
   - 原位更新 `AMITSE.efi` 顶底栏与开机热键（`<DEL> / <F7>`）；注入 `SnowModBrandDxe`（`SnowMod-F8DP-v5.5`，保留原厂 Type 2 `HUANANZHI / X99-F8D PLUS`）。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DPZH_8M.bin`** | 8,388,608 | `335bb9e5887f8b7ffc12c3bf53029c90` | `140ccb20395d8748158ecd8f0036b1a7fa45252768b37c32b1d30469e4c6c8dc` |
| **`F8DPZH_DEF_8M.bin`** | 8,388,608 | `1ddd1086f7c71ef157b52fde85ca86c3` | `e50ccb3aa22060fa4b0bb3dd80a63803700cdab952f4efc3e46e77b0bc567f75` |
| **`F8DPZH.ROM`** | 16,777,216 | `82d777d964c4f390d79182c29051746a` | `12d36db0023415fb0fe27a228c3d24c89ddb6d318fcaea7f7bfc3f81b9a1129c` |
| **`F8DPZH_DEF.ROM`** | 16,777,216 | `ca18cb83f6d714526126ed01c878dedc` | `4ed1a6b5640820c725a3a2e8dd9b6a0f1331e47841fd388cdc699b11c7e5c2f8` |
| [`原厂底包/F8DPV13.bin`](原厂底包/F8DPV13.bin) | 16,777,216 | `ba159abdb3d82a5fcbf6c9d6a75a42e5` | `43a6d89eb7a58eef40c9df566d943865385908181d1d8d4ca90a99319abbf30c` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
