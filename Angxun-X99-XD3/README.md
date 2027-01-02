# 昂迅 X99-XD3（定制版 BIOS）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `XD3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `XD3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 X99-XD3 V2.11（16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（B 站网友 [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016) 12-22 21:35 反馈「昂讯xd3已成功」；23:59 后续追问了电压偏高与 AVX2 掉频问题）
>
> [Discussion #63](https://github.com/snow930/SnowMod-X99BIOS/discussions/63) — jcss01 使用 E5-2673 v3、2×8 GB DDR3-1600 和 RX 580 2048SP，甜点版正常点亮，全核 3.1 GHz，ReBAR 已开启。
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip)

基于已汉化的 **X99-XD3** BIOS 底包 [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin)（`V2.11 / MB-202605072026`），按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留底包汉化、点阵字库、开机 LOGO 与原厂 IFD/ME，并新增 PowerCut 功耗墙欺骗、全动态鸡血、IA/CLR 独立负压与原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；保留底包中文界面与内置 16px 点阵字库，全固件 0 缺字。
- **E5 v3 全核鸡血 + PowerCut 功耗墙欺骗 + IA/CLR 独立负压**：内置 `A134C001` 全动态引擎与三重门控 `PowerCut` 功耗墙解锁（18 核 FPU 满载更稳），核心（IA）与环形总线（CLR）可独立设定负压（`20–110 mV`）；插 E5 v4 自动跳过倍频解锁与 PowerCut 并保留动态调压。
- **官方原生 Resizable BAR**：底包 `PciBus` 已原生支持 ReBAR，固件内默认启用 `Above 4G` 与 `Resizable BAR` 并关闭 `CSM`，无需运行 `ReBarState.exe`，清 CMOS 后依然有效。
- **开箱即用稳定性调优**：甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。，封装 C 状态恢复与原厂一致的 `C0/C1` 并关闭 `C3/C6` 防止低负载掉压冻屏，同时解锁隐藏超频与内存菜单；另附原版默认版镜像兼容无 GOP 老显卡。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件规格**：请务必确认主板为 **昂迅 X99-XD3（16 MB SPI Flash）** 后再刷写，切勿跨不同版型盲刷。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示选择版本——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`XD3ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR，已统一升级至 **`SnowMod v5.5`**，支持 IA/CLR/SA 三路 `5–110 mV` 负压、`PL1/PL2 = Auto` 按出厂熔丝 TDP 运行与 S3 唤醒保活）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 原版默认版**（`XD3ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`一键刷写BIOS.bat`**（自动备份原片至 `本机本机备份/<run>-BIOS备份.bin`），不动主板原厂 IFD/ME 与网卡 MAC，风险更低、也方便随时回退。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-XD3` 文件夹放到**纯英文短路径**下（例如 `D:\XD3\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或重启进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启。
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C0/C1 限制 / C3 关闭 / C6 关闭` 均已甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；设为 `禁用` 可一键跳过全部修改 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做烤机稳定性测试（有效范围 `20–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 大内存高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 配合大内存建议避免缓存降压过深报 WHEA（有效范围 `20–110 mV`，`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 与原厂一致的低延迟封装 C-State；配合 C3/C6 关闭，防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选择 `[-]`**！本固件仅处理负压，选 `[+]` 会被直接忽略（不会加压，也不会生效）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认全核睿频、IA/CLR 负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`XD3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`XD3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`XD3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 原版默认版**（`XD3ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
  - **NVIDIA Turing 架构显卡（GTX 16xx / RTX 20xx / CMP 30HX / CMP 40HX）特别说明**：Turing 显卡原厂 VBIOS 未暴露 PCIe Extended Capability `0x15`（Resizable BAR），即便主板端 `Above 4G`、`Re-Size BAR Support` 已开启且关闭 `CSM`，GPU-Z 仍会显示 `Resizable BAR enabled in BIOS: No` 与 `BAR1: 64 MB`。此类显卡需自行注入 [`terminatorul/NvStrapsReBar`](https://github.com/terminatorul/NvStrapsReBar) 才可开启：
    1. 用 **UEFITool 0.28.0（非 NE 版）** 打开 `XD3ZH_8M.bin`，定位 `PciBus`（GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`）所在的 `FV_MAIN` 卷（末尾预留约 `1.71 MB` 空闲空间），右键该卷最后一个模块（`SnowModBrandDxe`）→ `Insert after...` 插入 **`NvStrapsReBar.ffs`**（约 13.3 KB）并另存为新镜像（如 `XD3ZH_8M_NvStraps.bin`）。
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
    3. 进 Windows 后以管理员身份运行 `NvStrapsReBar.exe`（依次输入 `E` → `S` → `Q`；若重启后未生效可再试 `P` 手动设置 PCI 侧 BAR 大小），并用 [NVIDIA Profile Inspector](https://github.com/Orbmu2k/nvidiaProfileInspector) 导入 Turing ReBAR 配置（`rBAR - Feature = 1`、`rBAR - Options = 1`、`rBAR - Size Limit = 0`；CMP 30HX 也可使用 [`ngthaihoc/CMP30HXmodtoGEN2`](https://github.com/ngthaihoc/CMP30HXmodtoGEN2) 的 `Setup_ReBar_CMP30HX.bat` 自动完成该步与配置文件持久化）。
    4. 重启后通过 GPU-Z `Advanced → PCIe Resizable BAR` 或 `nvidia-smi -q -d memory` 核验 **`BAR1`** 是否已放大（如 6 GB 显存通常为 `8192 MiB`；`BAR0` 保持 `16 MB` 属正常）。
    5. **注意事项**：修改任意 BIOS 设置后 `NvStrapsReBar` 会自动失效需在系统内重设；更换/加装显卡前请先关闭 `NvStrapsReBar`；若因 BAR 尺寸不兼容导致无法点亮，清 CMOS（或在 BIOS 将年份回调一年）即可自动失效恢复。
- **Q：怎么回退到刷机前或原汉化底包？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  - **回退到原汉化底包**：将 [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) 复制到套件根目录并执行 `fptw64.exe -f X9XD3003_ZH_16M.bin`。
  - **还原 Win10/11 原版 Intel 微码**：再次运行 **`微码开关工具.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于已汉化的 **X99-XD3** BIOS 底包 `X9XD3003_ZH_16M.bin`（`$FID = X9XD3003`，SMBIOS `INTEL / X99-XD3 / V2.11 / MB-202605072026`），按 [X99-TF V3.0 魔改版](../Huananzhi-X99-TF-V3.0/README.md) 体系深度定制，完整保留底包汉化界面、点阵字库、开机 LOGO、原厂 IFD/ME 及 SMBIOS/DMI 信息。

1. **原厂基底 + 完整保留汉化与 DMI/IFD/ME**：
   - `XD3ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与底包 `X9XD3003_ZH_16M.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留底包 `AMITSE`（内置 `103` 窄 + `814` 宽 16px 点阵字库）、`DAF4BF89` SMBIOS 静态数据（`INTEL / X99-XD3 / V2.11 / MB-202605072026`）、`Logo.bmp` 与全部原厂 UEFI 驱动；
   - 在 `Setup`（3 项）与 `Platform`（13 项）右栏帮助信息中补充 `[本固件]` 实际生效说明，经校验全部字符 100% 命中 `AMITSE` 内置字库（**全固件 0 缺字**）。
2. **`A134C001` 全动态菜单联动鸡血与 IA/CLR 独立负压引擎**：
   - 精准重定位适配 X99-XD3 专属 `IntelSetup` 结构体（`DataSize = 0x17EC`、`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`），注入至 `FV_MAIN`（GUID `A134C001-0001-4C34-9A00-000000000001`）；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x163F`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR 独立负压**：动态读取核心与环形总线偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2（仅处理负偏移 `20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **PowerCut 功耗墙欺骗（`MSR 0x150` 超频邮箱，`EDX = 0x80000013 / EAX = 0x8000073F`）**：在三重门控内（`IntelSetup[0x163F] OverClocking Feature == 1` 且 `CPUID(1).EAX == 0x000306F2` 且 `(MSR 0x8B >> 32) == 0`）先轮询 `MSR 0x150[63] RUN_BUSY` 归零，再写入 Haswell-EP PowerCut 解锁命令并回读校验 `DL == 0`；该写入严格位于 `MSR 0x194[20] OC_LOCK` 置位**之前**（`0x403180` 桩 → `0x403149` 锁定位），确保 18 核 FPU 满载不被机械功耗墙压制；`E5 v4` / 已加载微码 / 关闭超频总开关时整段自动跳过，绝不误伤；
   - **全核与 Ring 倍频联动 + 智能功耗墙放宽 (`MSR 0x610`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动；`MSR 0x610[63] Lock == 0` 时以 `Read-Modify-Write` 仅改写 `PL1[14:0]/EN1[15]` 与 `PL2[46:32]/EN2[47]`，未锁定时自动将默认 TDP 平滑放宽至 `PL1 = 220W / PL2 = 250W`（`1/8 W` 编码 `0x6E0 / 0x7D0`，`PL2 >= PL1`），保留更高的手动设置、`Tau/Clamp` 位与 `PROCHOT`，**绝不置位 `bit 63 Lock`**。
3. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码区（`17088572`）与 FIT 表（`0xFFD90000`）中**仅彻底移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）与 **`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）**。
4. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 经反汇编核验，底包 `PciBus`（`3C1DE39F`）原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0048] Above 4G Decoding` 与 `Setup[0x0049] Resizable BAR 支持`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
5. **四处开箱即用默认值全同步**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C0/C1 state`（`0x006C = 0`，已改回原厂默认，避免负压深度 C-State 掉压冻屏）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0048 = 1`）、`Re-Size BAR Support = Enabled`（`0x0049 = 1`）、`CSM Support = Disabled`（`0x0075 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）
6. **原版默认版（`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/双路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。
7. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频功能总开关`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制（`OverclockingSupport == 0 → 0xFF`），确保至强处理器在 `Intel 平台设置` 下可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`，Form `0x007D`）** 与 **`XE 倍频限制`（`XE Ratio Limit`，Form `0x0381`）** 的隐藏限制。
8. **Windows 10/11 微软签名级微码安全旁路 (`微码开关工具.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。
9. **本版二进制修订（Rev `2026-12-04`，仅改 5 个 FFS，其余 307 个 FFS 逐字节未变）**：
   - `A134C001` PE32 原位增量修补：`.text@0x403000` 尾空闲区（`0x403180`，`VirtualSize 0x177 → 0x1E0 ≤ SizeOfRawData 0x200`）新增 83 B `PowerCut` 门控桩，`0x403144` 处 5 B 改为 `jmp 0x403180`（原 `mov ecx, 0x194` 移入桩尾），并重算 PE CheckSum（`0x69A6 → 0xFA50`）；`MSR 0x610` 兜底阈值保持原版 `205W/230W`（`0x6E0/0x7D0`）未改；
   - `IntelSetup[0x006C] Package C State limit` 四重默认存储统一改回 `C0/C1 state (0)`：`FV_NVRAM StdDefaults` 尾节点（`0x800304`）、`9221315B` 模板、`FE612B72 ($SPF)` 默认记录（`+0x18/+0x19`）、`Platform (ABBCE13D)` IFR 的 `EFI_IFR_ONE_OF_OPTION`（`C0/C1` 选项 `flags 0x00 → 0x30`、`C2` 选项 `flags 0x30 → 0x00`，与原厂 `bak` 完全一致）；
   - 三个 LZMA 容器（`9221315B` / `$SPF` / `Platform IFR`）仅重压改动字节并保留原 13 B LZMA 头（`props`/`dict`/`usize` 全不变），FFS 尺寸与 `FV_MAIN` 布局零位移；`AMITSE`、点阵字库、全部汉化字符串与 `SMBIOS (DAF4BF89)` 逐字节未动（`missing_glyphs == 0`）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-XD3/
├─ XD3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ XD3ZH_DEF_8M.bin                  # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ XD3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ XD3ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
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
| **`XD3ZH_8M.bin`** | 8,388,608 | `3ffda112e931693fba5b47ce64685cca` | `24b0047cdbd2e67b389b07cb336ab977cd90e0c208da6ee86edc32f219c8b59a` |
| **`XD3ZH_DEF_8M.bin`** | 8,388,608 | `7953a87a98091f873751548e35a31b3a` | `1d1186fa67be38d113728ac1d7b273be3e385afd2ccf9bf6c58d0e88a5b74126` |
| **`XD3ZH.ROM`** | 16,777,216 | `70ae3c4ddf147c7fd3443c8e13cb1a33` | `d2a4b4975eeb31d39ae5f4173581b6865fbff90452c7c218cbe1f48efe66978c` |
| **`XD3ZH_DEF.ROM`** | 16,777,216 | `7abb922bc357cc60e79dba4ff210470e` | `6f3fd28e22c1f7f90b6174cde09e6958544a069c94667240652a3fa93d419012` |
| [`原厂底包/X9XD3003_ZH_16M.bin`](原厂底包/X9XD3003_ZH_16M.bin) | 16,777,216 | `3eae0638019b24f40311fcc36a4629c3` | `db1ed70886abff3ef781e964ddb2d4af69406cedefc78393a744fccbfbf3a0d5` |

</details>
