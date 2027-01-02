# 昂迅 X99-XD3（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `XD3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `XD3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `XD3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `XD3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `XD3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `XD3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 X99-XD3 V2.11 / V2.2（单路 DDR3，C612 南桥 SPS，`PCHSTRP0 = 0x41209783`，`$FID = X9XD3003`（V2.11，2026-05-07）/ `X9XD3004`（V2.2，2026-12-14，整片逐模块比对确认 IFD/ME/FIT/微码/硬件驱动完全一致），`NCT5532D`，16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（B 站网友 [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016) 12-22 21:35 反馈「昂讯xd3已成功」；23:59 后续追问了电压偏高与 AVX2 掉频问题）
> **严禁跨刷**：DDR4 版 `X99-XD4`（`X9XD4001` / `X9XD4006`）、桌面桥 `X99-DS3`（`X9DS3009`）、`X99-DS4`、`X99-QD3`、双路 `DD31` / `DD41` / `2D3`、`P3` / `P8D3` / `DM3` 或其他非 `X9XD3003` / `X9XD3004` 批次！
>
> [Discussion #63](https://github.com/snow930/SnowMod-X99BIOS/discussions/63) — jcss01 使用 E5-2673 v3、2×8 GB DDR3-1600 和 RX 580 2048SP，甜点预设版正常点亮，全核 3.1 GHz，ReBAR 已开启。
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip)

基于已汉化的 **X99-XD3** BIOS 底包 [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin)（`V2.11 / MB-202605072026`），按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留底包汉化、点阵字库与原厂 IFD/ME，将原厂开机 Logo 替换为自适应 `SnowModGopLogoDxe` v2 极简 `SnowMod` Logo，并新增 PowerCut 功耗墙欺骗、全动态鸡血、IA/CLR/SA 三路独立负压（`v5.6 RC9`）与原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；保留底包中文界面与内置 16px 点阵字库，全固件 0 缺字。
- **E5 v3 全核鸡血 + 三路独立负压 + S3 唤醒保活**：内置 **`A134C001 v5.6 (RC9)`** 全动态引擎与 **`A134S3Pei v5.6`**，核心（IA）、环形总线（CLR）与非核心（SA）支持独立负压（`5–1000 mV`，`1 mV` 步进），含不锁倍频 E5-16xx v3 / XE `OC_LOCK` 安全保护与 Haswell-EP SVID `CC=0x07` 单次自动热复位防死循环守卫；插 E5 v4 自动跳过倍频解锁与 SVID PowerCut 并保留动态调压。
- **官方原生 Resizable BAR**：底包 `PciBus` 已原生支持 ReBAR，固件内默认启用 `Above 4G` 与 `Resizable BAR` 并关闭 `CSM`，无需运行 `ReBarState.exe`，清 CMOS 后依然有效。
- **开箱即用稳定性调优**：甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1` 并关闭 `C3/C6` 防止低负载掉压冻屏（`_DEF` 保持 `0 mV`、`1.0x/1.2x TDP`、`Tau = 1s` 原厂保守默认）；解锁隐藏超频、内存时序与 `PP0` 电流墙菜单。另附兼容默认版镜像兼容无 GOP 老显卡与 MBR 系统盘。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件规格**：请务必确认主板为 **昂迅 X99-XD3 V2.11 / V2.2**（单路 DDR3，C612 南桥 SPS，`PCHSTRP0 = 0x41209783`，`$FID = X9XD3003` / `X9XD3004`，`NCT5532D`，16 MB SPI Flash）后再刷写；**严禁**与 DDR4 版 `X99-XD4`（`X9XD4001` / `X9XD4006`）、桌面桥 `X99-DS3`（`X9DS3009`）、`X99-DS4`、`X99-QD3`、双路 `DD31` / `DD41` / `2D3`、`P3` / `P8D3` / `DM3` 或其他非 `X9XD3003` / `X9XD3004` 批次混刷！
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示选择版本——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点预设版**（`XD3ZH_8M.bin`，默认关 CSM、开原生 ReBAR，现已统一升级至 **`SnowMod v5.6 RC9`** 并采用 **`FV_MAIN` 零挪动原地 `PAD (0xF0)` 重建**，含 `A134C001 v5.6 RC9` + `A134S3Pei v5.6` + `SnowModGopLogoDxe` v2，支持 IA/CLR/SA 三路 `5–1000 mV` 负压、`PL1/PL2 = Auto` 按出厂熔丝 TDP `1.2x/1.4x` 运行）；若使用老显卡、矿卡、无 GOP 显卡、MBR 系统盘或不确定兼容性，请先选 **`[2]` 兼容默认版**（`XD3ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM、关闭 4G/ReBAR、`0 mV`）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`一键刷写BIOS.bat`**（自动备份原片至 `本机备份/<run>-BIOS备份.bin`），不动主板原厂 IFD/ME 与网卡 MAC，风险更低、也方便随时回退。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-XD3` 文件夹放到**纯英文短路径**下（例如 `D:\XD3\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或重启进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启。
2. 此时甜点预设版已默认启用 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`，关闭 `CSM`，设定 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP` 与 `封装 C0/C1 限制 / C3 关闭 / C6 关闭`（`_DEF` 兼容默认版保持 `0 mV`、`1.0x/1.2x TDP`、`Tau = 1s`、开 CSM 与关 4G/ReBAR 的原厂保守默认）。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；设为 `禁用` 可一键跳过全部修改 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `30` ~ `65` / **`[-]`** | 甜点预设版默认 `-30 mV`，建议从 `30–65 mV` 起步烤机测试（有效范围 `5–1000 mV`，`1 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 大内存高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `20` ~ `45` / **`[-]`** | 甜点预设版默认 `-20 mV`，大内存下避免降压过深报 WHEA（有效范围 `5–1000 mV`，`1 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 与原厂一致的低延迟封装 C-State；配合 C3/C6 关闭，防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选择 `[-]`**！锁倍频 CPU（E5-26xx v3 等）仅处理负压，选 `[+]` 会被直接跳过（不锁倍频 XE / E5-16xx v3 两方向均生效，请注意加压风险）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认全核睿频、IA/CLR 负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`XD3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`XD3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`XD3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |
| 进不去 BIOS（黑屏/卡住）或每次重启需清 CMOS 才能进系统 | 旧版（零挪动重建前，如 `v5.5`）存在 `FV_MAIN` 模块移位、旧版 GOP EDID 匹配或 `OC_LOCK` 处理差异；也可能是负压过激或 CSM/GOP 冲突 | 升级到最新零挪动 **`v5.6 RC9`** 构建（`XD3ZH_8M.bin`）并断电清一次 CMOS；若仍复现，先改刷 **`XD3ZH_DEF_8M.bin`** 排查 GOP/CSM/负压影响 |

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 兼容默认版**（`XD3ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点预设版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
  - **NVIDIA Turing 架构显卡（GTX 16xx / RTX 20xx / CMP 30HX / CMP 40HX）特别说明**：Turing 显卡原厂 VBIOS 未暴露 PCIe Extended Capability `0x15`（Resizable BAR），即便主板端 `Above 4G`、`Re-Size BAR Support` 已开启且关闭 `CSM`，GPU-Z 仍会显示 `Resizable BAR enabled in BIOS: No` 与 `BAR1: 64 MB`。此类显卡需自行注入 [`terminatorul/NvStrapsReBar`](https://github.com/terminatorul/NvStrapsReBar) 才可开启：
    1. 用 **UEFITool 0.28.0（非 NE 版）** 打开 `XD3ZH_8M.bin`，定位 `PciBus`（GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`）所在的 `FV_MAIN` 卷（末尾预留约 `1.34 MB` 空闲空间），右键该卷最后一个模块（`A134C001`）→ `Insert after...` 插入 **`NvStrapsReBar.ffs`**（约 13.3 KB）并另存为新镜像（如 `XD3ZH_8M_NvStraps.bin`）。
    2. 刷写前先确认已备份原厂 BIOS；刷写后如需回退，使用 `一键刷写BIOS.bat` 的 `R` 恢复已校验的本机 BIOS 备份。
    3. 进 Windows 后以管理员身份运行 `NvStrapsReBar.exe`（依次输入 `E` → `S` → `Q`；若重启后未生效可再试 `P` 手动设置 PCI 侧 BAR 大小），并用 [NVIDIA Profile Inspector](https://github.com/Orbmu2k/nvidiaProfileInspector) 导入 Turing ReBAR 配置（`rBAR - Feature = 1`、`rBAR - Options = 1`、`rBAR - Size Limit = 0`；CMP 30HX 也可使用 [`ngthaihoc/CMP30HXmodtoGEN2`](https://github.com/ngthaihoc/CMP30HXmodtoGEN2) 的 `Setup_ReBar_CMP30HX.bat` 自动完成该步与配置文件持久化）。
    4. 重启后通过 GPU-Z `Advanced → PCIe Resizable BAR` 或 `nvidia-smi -q -d memory` 核验 **`BAR1`** 是否已放大（如 6 GB 显存通常为 `8192 MiB`；`BAR0` 保持 `16 MB` 属正常）。
    5. **注意事项**：修改任意 BIOS 设置后 `NvStrapsReBar` 会自动失效需在系统内重设；更换/加装显卡前请先关闭 `NvStrapsReBar`；若因 BAR 尺寸不兼容导致无法点亮，清 CMOS（或在 BIOS 将年份回调一年）即可自动失效恢复。
- **Q：怎么回退到刷机前或原汉化底包？**
  - **回退到刷机前备份**：使用 `一键刷写BIOS.bat` 的 `R` 恢复已校验的本机 BIOS 备份。
  - **回退到原汉化底包**：将 [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) 复制到套件根目录并执行 `fptw64.exe -f X9XD3003_ZH_16M.bin`。
  - **还原 Win10/11 原版 Intel 微码**：再次运行 **`微码开关工具.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于已汉化的 **X99-XD3** BIOS 底包 `X9XD3003_ZH_16M.bin`（`$FID = X9XD3003`，SMBIOS `INTEL / X99-XD3 / V2.11 / MB-202605072026`），按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留底包汉化界面、点阵字库、原厂 IFD/ME 及 SMBIOS/DMI 信息（原厂开机 Logo 替换为自适应 `SnowModGopLogoDxe` v2 极简 `SnowMod` Logo）。

1. **原厂基底 + 完整保留汉化与 DMI/IFD/ME**：
   - `XD3ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME，`PCHSTRP0 = 0x41209783`，C612 SPS）与底包 `X9XD3003_ZH_16M.bin` 逐字节一致；
   - `V2.2`（`$FID = X9XD3004`，`2026-12-14`）已与 `X9XD3003_ZH_16M.bin` 完成整片逐模块核验：前 8 MB IFD/ME（`b5c3cc2c...2e5e46fe`）、FIT/微码表、`NCT5532D` Super-I/O 及全部硬件驱动逐字节一致（仅 `$FID`/SMBIOS/时间戳、英文 HII 资源及 2023 Secure Boot 证书差异）；`X9XD3004` 已登记至 `compatibleFids`，V2.2 主板刷写时不再弹出 FID 不匹配提醒；
   - 后 8 MB BIOS 区保留底包 `DAF4BF89` SMBIOS 静态数据（`INTEL / X99-XD3 / V2.11 / MB-202605072026`）、原厂原生 ReBAR `PciBus`、全部原厂 UEFI 驱动与汉化点阵字库（**全固件 0 缺字**）；
   - **`FV_MAIN` 零挪动原地 `PAD (0xF0)` 重建（`2027-01-02`）**：修复历史构建中 209 个未改动原厂模块移位隐患（另移除 1 个原厂 Logo 槽位）；7 个被改/移除的原厂槽位（`PpmInitialize`、`Setup`、`Platform`、`9221315B`、`AMITSE`、原厂 `Logo`、`$SPF`）原地填入精确等长 `PAD (0xF0)`，新模块与 `SnowModBrandDxe` / `SnowModGopLogoDxe` / `A134C001` 依次追加至原厂 `FV[1]` 末尾空闲区（16 MB ROM 偏移 `0xBD44F8`，8 MB 镜像内 `0x3D44F8` 起），全部 236 个未改动原厂模块实现 **`0` 移位、`0` 间隙**，重建后末尾仍余 `1.34 MB` 空闲空间。
2. **`A134C001 v5.6 (RC9)` + `A134S3Pei v5.6` 全动态鸡血与三路负压引擎**：
   - 适配 X99-XD3 专属 `IntelSetup`（`DataSize = 0x17EC`、`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`、`SA = 0x16A5/0x16A7`、`SVID = 0x16AE/0x16AF`），注入 `FV_MAIN`（`A134C001-0001-4C34-9A00-000000000001`，`19,968 B`），`FV[2]` 注入 `A134S3Pei v5.6`（`A134C001-0002-...`）；
   - **三路独立负压**：动态读取 IA/CLR/SA 偏移写入 `MSR 0x150`（锁倍频仅 `[-]` `5–1000 mV` 防溢出钳位；不锁倍频 E5-16xx v3 / XE 双向 `1–1000 mV` 且不置 `0x1AF[63]` / `0x194[20]`）；
   - **`OC_LOCK` 安全与诊断快照**：移除旧版强清 `OC_LOCK` 分支（遇已置位时记录 `DIAG_OC_SKIPPED = 0x10000` 安全退出）；导出纯内存 `BS|RT` 快照 **`SmPerfSnap`**（`224 B`）+ **`SmPwrSnap v2`**（`168 B`）与 `SmOcSnap`（`56 B`）；
   - **SVID PowerCut 单次自动热复位守卫（限 `0x306F2`）**：断电冷启首启禁用 SVID 遇到 `CC=0x07` 时通过 1B NV 守卫 `SmSvidRst`（写后回读核验）自动执行一次 Warm Reset，第 2 启立即清零并置位 `DIAG_SVID_RST = 0x00040000`；`A134S3Pei.c` 保持零复位；
   - **功耗墙与电流墙**：`PL1/PL2` IFR 优先 + 出厂熔丝 TDP Auto（甜点预设版开启 `OverClocking Feature = 1` 与 `OFF_PL1_EN = 1`，按 `1.2x/1.4x TDP` 与 `Tau = 56s` 运行；`_DEF` 版将 `OverClocking Feature` 恢复为 `Disabled (0)`，即 `IntelSetup[0x163F] = 0`，使 `A134C001` 提前退出，保持 CPU 原厂 `1.0x/1.2x TDP`、`0 mV` 与 `Tau = 1s`），16 位 `PL1 Tau` 档位映射，RMW 写 `MSR 0x610` 与 BSP 侧 PCU CSR `0x0A0040E8/EC`（绝不置 `Lock`）；支持 `MSR 0x601` PP0 电流限制直控（安全钳位 `<= 2040` / `255 A`）。
3. **精准微码清理 + `PpmInitialize` 3 点防覆写补丁**：
   - 从 `FV[2]` 微码区（`17088572`）与 FIT 表（`0xFFD90000`）中**仅移除 `0x000306F2` rev `0x0000003D`**，保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）与 **`0x000406F1` rev `0x0B000038`（E5 v4 正式版）**；`MPDT` 严格锁定在 `ffs_end - 0x10`；
   - `PpmInitialize`（`3FFCAE95`）应用 7 B 三点防覆写补丁（`sigA`）并重算 PE CheckSum。
4. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 底包 `PciBus`（`3C1DE39F`）原生内置 PCIe Extended Capability `0x15` ReBAR 引擎（联动 `Setup[0x0048] Above 4G Decoding` 与 `Setup[0x0049] Re-Size BAR Support`）；甜点预设版默认开启 `Above 4G` / `ReBAR` 并关闭 `CSM`（`_DEF` 保持原厂默认）。
5. **四重默认存储全同步**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - 甜点预设版：`OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`）、`Core = -30 mV` / `CLR = -20 mV` / `SA = 0 mV`（三路符号 `[-]`）、`PL1 Ovrd = Enabled` / `PL1 = PL2 = 0 (Auto)` / `PL1 Tau = 56s`（`0x0038`）、`Package C State limit = C0/C1 (0)` / `C3 = C6 = Disabled`、`Above 4G = ReBAR = Enabled` / `CSM = Disabled` / `Storage & Video OpROM = UEFI`、`PCH DMI ASPM = Disabled`；
   - 兼容默认版（`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`）：保留全部魔改功能与已解锁菜单，四重默认存储全量恢复为原厂保守默认（并将 `OverClocking Feature` 设为 `Disabled (0x163F = 0)` 使 `A134C001` 提前退出；保持开 `CSM`、关 `4G/ReBAR`、`0 mV`、`1.0x/1.2x TDP`、`Tau = 1s`）。
6. **解锁隐藏菜单（`Platform` IFR）**：
   - 解除 `OverClocking Feature`（`0x03F0`）、`Page Policy / Memory Training`（`0x007D`）、`XE Ratio Limit`（`0x0381`）以及 `PP0_CURT_CFG_CTRL_MSR`（`Form 0x03A3` 电流墙菜单）的隐藏限制。
7. **三层品牌印记与自适应开机 Logo（`SnowMod-XD3-v5.6`）**：
   - `AMITSE` 顶底栏印记、`SnowModBrandDxe`（`5A90D301`）SMBIOS Type 0/1/2 Str 3/11 更新，以及 **`SnowModGopLogoDxe` v2**（`5A90D302`，优先读取物理 GOP 同句柄 `EDID_ACTIVE`，安全钳位避免无信号黑屏，按屏幕高度比例渲染 `492×400` 统一极简 `SnowMod` Logo）。
8. **Windows 10/11 微软签名级微码安全旁路 (`微码开关工具.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-XD3/
├─ XD3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ XD3ZH_DEF_8M.bin                  # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ XD3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ XD3ZH_DEF.ROM                     # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat         # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 本说明文档
└─ 原厂底包/
   └─ X9XD3003_ZH_16M.bin            # 原始已汉化底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD3ZH_8M.bin`** | 8,388,608 | `54f7e529c329718a01f8a46276c66190` | `d0bea56633e5582f9f04e18d1fef7727a2b31dafe39147ed8bfa40258369d2b5` |
| **`XD3ZH_DEF_8M.bin`** | 8,388,608 | `e7da2fec907d19d9d53bfc9e3b2bd388` | `b99bb79d7cb9f1a8c7392c0973d999f2c46eaeadbf393b6336ec401a6f703a8e` |
| **`XD3ZH.ROM`** | 16,777,216 | `da07645f1a01fad6df6ef8371ce226e2` | `4862e62a2b4bf97a138ba616cbc8c8c3b8f8130b9fa560b61a19f18a96908f6f` |
| **`XD3ZH_DEF.ROM`** | 16,777,216 | `8dfa874b06f4ff4fc3122e637fc1274c` | `bac45aa79c24719a6e04a02a18fed429d507ec3b5cc4b0fda415035f1c0dae06` |
| [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) | 16,777,216 | `3eae0638019b24f40311fcc36a4629c3` | `db1ed70886abff3ef781e964ddb2d4af69406cedefc78393a744fccbfbf3a0d5` |

</details>
