# 昂迅 ANGXUN X99-XD4 V2.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `XD4ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `XD4ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `XD4ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `XD4ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `XD4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `XD4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 ANGXUN X99-XD4 V2.0（单路 LGA2011-3 DDR4，C612 SPS `3.72.0.0`，`$FID = X9XD4001`，`2025-01-04`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip) ｜ [English](README_EN.md)

基于昂迅官网 **X99-XD4 V2.0** 官方原厂底包 [`原厂底包/X9XD4001.bin`](原厂底包/X9XD4001.bin)（`$FID = X9XD4001`，`2025-01-04`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI（`INTEL / X99-XD4 / V2.0`）与板载硬件驱动；提供中英对照与批注菜单、`A134C001` v5.4 全动态鸡血与三路负压（已支持不锁倍频 XE CPU 自动放行、MSR `0x601` 电流墙同步并解除 `-110 mV` 负压上限）、功耗墙解耦、S3 唤醒恢复与原厂原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `809` 宽，共 `912` 字形），**0 缺字**、无空白点阵。
- **全动态 E5 v3 鸡血 + 不锁倍频 XE 放行 + 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.6 主引擎与 `A134S3Pei` v5.6 S3 唤醒恢复驱动，**自动识别不锁倍频 `E5-16xx v3 / i7-5xxx`（`ocBins == 7`）放行 `MSR 0x1AF` 与 `OC_LOCK` 交还原厂 `PpmInitialize` 处理 `XE 倍频限制`**，同步 `MSR 0x601` 电流墙（`Current Config`/`Current Limitation`）；支持核心（IA）、环形总线（CLR）与系统代理（SA）三路独立负压（**已解除人为 `-110 mV` 上限**，保留 OC Mailbox 11 位硬件防溢出保护；建议从 `40~60 mV` 起步、每步 `5 mV`，过激不开机断电清 CMOS 即可恢复），并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：原厂 `PciBus`（`69,376 B`，与社区已实测的 `Angxun-X99-XD3` 逐字节一致）原生内置 PCIe ExtCap `0x15` ReBAR 支持；甜点预设版默认开启 `Above 4G Decoding`、`Re-Size BAR Support` 与 `UEFI OpROM` 并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **微码精简 + 隐藏菜单解锁与稳定调优**：仅移除 `17088572` 实微码区内的 `0x306F2`（保留 E5 v4 `0x0406F1` 与 `MPDT`，同步更新 `FIT`）；解锁 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与 `Memory Timings & Voltage Override`；甜点预设版默认开启超频、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号，严禁与 XD3 / DD41 混刷**：本固件仅适用 **昂迅 X99-XD4 V2.0（单路 DDR4，`$FID = X9XD4001`，`2025-01-04`，16 MB SPI Flash）**。**严禁刷入 DDR3 版 `X99-XD3`（`X9XD3003`）或双路 `X99-DD41`**！本版已完成全部静态与容器/对齐/字库校验，**暂未在真实 X99-XD4 实机测试**，请务必先做好备份。
> 2. **按显卡选择 `[1]` 或 `[2]`**：
>    - 现代支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点预设版**（`XD4ZH_8M.bin`，默认关 CSM、开 Above 4G/原生 ReBAR）；
>    - 老显卡、无 GOP 亮机卡或 MBR 引导，请选 **`[2]` 兼容默认版**（`XD4ZH_DEF_8M.bin`，保留全部魔改功能与菜单解锁但四重默认恢复原厂设置）。
> 3. **强烈推荐仅刷 8 MB BIOS 区**：优先运行 **`一键刷写BIOS.bat`**（自动备份原片至 `本机本机备份/<run>-BIOS备份.bin`、8MB 硬拦截与 `SHA256` 回读校验）。编程器夹子刷写时必须整片写入 16 MB `.ROM`（严禁夹写 `_8M.bin`）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `D:\XD4\`）。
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

1. **驱动与偏移适配（`A134C001` v5.6 + `A134S3Pei` v5.6）**：
   - `IntelSetup` `0x17EC` 字节（`OC_FEATURE=0x163F`、`CORE_MV=0x1665`、`CLR_MV=0x16A0`、`SA_MV=0x16A5`、`OFF_PP0_CUR_EN=0x162D`、`OFF_PP0_CUR_LIM=0x13D3`），诊断变量 `Xd4A134Dig`；自动识别不锁倍频 XE CPU（`ocBins == 7`）放行 `0x1AD..0x1AF` 与 `OC_LOCK`；解除 `-110 mV` 人为负压上限并保留 OC Mailbox 11 位防溢出保护（`<= 1000 mV` / `[-1023, -1]`）；`FV[2]` 注入 32 位 XIP `A134S3Pei`（基址 `0xFFEB39F8`，同样支持 `ocBins == 7` 放行与无 `-110 mV` 限制负压）；`PpmInitialize` (`3FFCAE95`, `15,040 B` `sigA`) 应用 3 点补丁并保留外层 `0x13 DXE_DEPEX`。
2. **微码清理与品牌印记**：
   - 从 `FV[2]` 实微码 `17088572` 移除 `0x306F2` rev `0x3D`（`0x8400` B），保留 E5 v4 `0x0406F1`（rev `0xB000038`）与 `MPDT`，更新 `FIT`；`AMITSE` 顶底栏与开机热键（`<DEL> / <F11>`）原位更新；注入 `SnowModBrandDxe`（`SnowMod-XD4-v5.5`，保留原厂 Type 2 `INTEL / X99-XD4`）。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD4ZH_8M.bin`** | 8,388,608 | `1671e8ba70241f2e6976ace56a64f4e8` | `9505dca20bb19b78f7e4e7e46db067a8cbc5b11806db9fd47cc4ab8d3de024a8` |
| **`XD4ZH_DEF_8M.bin`** | 8,388,608 | `653be52ff4554ed053434fa442bcc0b3` | `e71fb60fa92c8f0c6489a3e160c0ae6bfabf48e91efe17478dab7c7e4bf5b5ed` |
| **`XD4ZH.ROM`** | 16,777,216 | `64a0312d6819ad3ed08efdd9d4b39b02` | `02a5ae42b09b1a744444febe3bd70b052710ac93360e427ce5e855e5a399a5ef` |
| **`XD4ZH_DEF.ROM`** | 16,777,216 | `b084a73d107db78b95567848227efeb4` | `54a22e55ed74eb5cb2bfd96e87bd8b0e611c69349606a8f5027424c338543931` |
| [`原厂底包/X9XD4001.bin`](原厂底包/X9XD4001.bin) | 16,777,216 | `b8c604d9970de3fe37c001e6965e1007` | `7fdc9b388386dd6f53573ecc545a7f195127e0da92828d207811306b0d563a95` |
| `fparts.txt` | 10,025 | `b316ac839117feb6f46c9573f73f1f24` | `27182b76b42a296d9f927c4c7361f55de43d9401911cc8b6c648a50b7033c99d` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
