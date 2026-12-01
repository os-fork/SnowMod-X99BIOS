# 华南金牌 X99-TF V3R（V3.0全核鸡血解锁引擎、中英文双语界面、IA 与 CLR 独立负压调节、Resizable BAR + V6.0 原生 ReBAR + 稳定性优化）

> English version: [README_EN.md](README_EN.md) | 经典原版稳定分支：[Huananzhi-X99-TF-V3.0/](../Huananzhi-X99-TF-V3.0/README.md)  
> **目录约定**：本目录 `Huananzhi-X99-TF-V3.0-ReBAR-Native/` 即 **`V3R`**（V3 + ReBAR Native），镜像命名统一为 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`。

> [!IMPORTANT]
> **方案定位：只搬 V6 最有用的原生 ReBAR，其余相对本仓库 `V3.0` 魔改版一律不动**  
> 原本计划基于 V6.0 基座改一个兼容 TF 旧版 V3.0 主板的版本，实测后发现坑太多、改动面远超预期，投入产出比太低，**该路线已放弃**。  
> 本方案**仅移植 V6 最有用的原生 ReBAR**，硬件基底完整沿用长期实机验证的 `V3.0`，**追求开箱即用**：刷完执行 `Load Optimized Defaults` 即自动开启 ReBAR，**无需 `ReBarState.exe`**，之后**仅按需调节电压偏移即可**，其余保持默认。

> [!WARNING]
> **调压务必注意符号：`偏移符号` 必须为 `-`（负），填正数完全无效**  
> `核心电压偏移` / `环形总线电压偏移` 只处理**负偏移**（`-20 ~ -110 mV`，`5 mV` 步进）。符号选 `+` 不会报错，但引擎不处理正值，**等于完全没有降压**，很容易误判为“调压没生效”。

**`V3R`** 基于长期实机稳定验证的 [Huananzhi-X99-TF-V3.0/](../Huananzhi-X99-TF-V3.0/README.md) 定制而成：完整保留 V3.0 的全部稳定硬件驱动与监控链路，同时从官方 V6.0（`TFV60.bin`）**精确移植原生 Resizable BAR 引擎与 PCIe/内存稳定性默认项**，并移除了外挂 `ReBarDxe` 模块，彻底免去清 CMOS 后手动运行 `ReBarState.exe` 的麻烦。

> [!CAUTION]
> **刷写有风险：仅限 `HUANANZHI X99-TF V3.0`（及社区反馈同代兼容的 `V1` / `V2`，16MB SPI Flash）使用，严禁跨型号或刷入 `V6.0` 硬件批次**
> - **硬件批次核对**：本固件基于 `TFV30JX` 基底定制，作者已在 `X99-TF V3.0` 实机验证；按以往社区实践经验，同代早期的 `X99-TF V1` / `V2` 也可刷入 V3 BIOS（包含本 `V3R`），但**无论 V1 / V2 / V3 均不能刷 `V6.0` BIOS**。若主板为后期 `V6.0` 硬件或非 TF 型号，即使仅刷 8MB `-bios` 区，也可能因供电 PWM、时钟芯片或 IFD 分区布局不同导致网卡/温控失效甚至卡自检无法点亮。
> - **跨版本升级必清 CMOS**：若当前运行的是其他版本的魔改 BIOS（尤其是早期外挂 `ReBarDxe` 版），刷完后**必须**扣电池清 CMOS 或进 BIOS 按 `F9` 执行 `Load Optimized Defaults` 清除旧版 NVRAM 变量残留，否则原生 ReBAR 与电压偏移可能异常。
> - **优先刷写 8MB 区**：强烈建议优先使用 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat)（已内置主板型号预检、8MB 分区大小拦截与回读校验）；如需回退，运行 `..\Huananzhi-X99-TF-V3.0\FLASH_WINDOWS_BIOS_ONLY.bat` 即可无损刷回本仓库经典的 V3.0 汉化鸡血版（`TFZH_8M.bin`）。

---

## 实机效果图

以下 8 张均为 **HUANANZHI X99-TF V3.0 + `V3R` 固件** 实机拍摄：BIOS 照片已按显示器黑框内边缘自动定位并做透视校正裁剪（缩放至 1920 px 宽），GPU-Z 截图为原生尺寸以保留小字清晰度。

![主菜单实机效果图](screenshots/01-main-menu.jpg)
*主菜单实机参考图（初版实拍）：当前新版镜像已调整为 `项目版本` 显示 `V3.0-ReBAR-Native`、`固件版本` 显示 `V3R` 仓库建立日期 `2026-11-29`，并在菜单界面单独隐藏原厂 `构建日期和时间`（`06/06/2022 23:58:08`）以避免误解，右栏常驻 `[System Language]` 与 GitHub 项目地址*

| | |
| :---: | :---: |
| ![PCI 子系统设置](screenshots/02-pci-subsystem-rebar.jpg)<br>**高级 → PCI 子系统设置**：`大于 4G 地址解码` 默认启用，其下新增独立开关 `显存智取支持 (ReBAR)`，右栏为 `[Re-Size BAR Support]` 说明 | ![Intel 平台设置](screenshots/03-intel-platform-setup.jpg)<br>**Intel 平台设置**：处理器、内存、IIO、PCH 等子菜单入口，光标停在 `超频功能总开关`（右栏 `[OverClocking Feature]`） |
| ![核心电压偏移](screenshots/04-core-voltage-offset.jpg)<br>**处理器核心 (Core)**：`核心电压偏移` 项，右栏 `[Core Voltage Offset]` 标注 `-20 ~ -110 mV`、`5 mV` 步进 | ![环形总线电压偏移](screenshots/05-clr-voltage-offset.jpg)<br>**环形总线 (CLR/Ring)**：`环形总线电压偏移` 项，右栏 `[CLR Voltage Offset]` 说明经 OC Mailbox 下发至 `MSR 0x150` Plane 2 |
| ![核心电压偏移已设 65 mV](screenshots/06-core-voltage-offset-65mv.jpg)<br>**核心电压偏移实测值**：偏移量填 `65`、符号 `[-]`，即 IA 负压 `-65 mV`（大内存稳定甜点区间） | ![环形总线最大倍频](screenshots/07-clr-max-oc-ratio.jpg)<br>**环形总线最大倍频**：默认 `0` 自动取硬件上限 `30x`，右栏 `[CLR Max OC Ratio]` 说明可填 `12–38` 手动限频与 `MSR 0x620` 下发 |

### 系统内验证：Resizable BAR 已生效

<img src="screenshots/08-gpuz-rebar-enabled.png" alt="GPU-Z Resizable BAR 已验证启用" width="470">

*GPU-Z（TechPowerUp GPU-Z 2.71.0，AMD Radeon RX 7900 XT）`PCI-Express Resizable BAR` 显示 **Enabled**；下方 `Resizable BAR Requirements` 各项前置条件全部为 **Yes**：`GPU Hardware Support` / `Above 4G Decode enabled in BIOS` / `Resizable BAR enabled in BIOS` / `CSM disabled` / `Boot from GPT` / `64-Bit Operating System` / `Windows running in UEFI Mode` / `Graphics Driver Support`，`BAR0` 已扩展至 `32768 MB`。这正是本版 `Above 4G` + `CSM Off` + 原生 ReBAR 默认项共同作用的结果，且全程**未运行 `ReBarState.exe`**。

##  华南金牌 X99-TF-V3.0-ReBAR-Native  核心优势与架构特性

基于经长期实机验证的**本仓库 `V3.0` 汉化魔改版**（官方 `TFV30JX.bin` 之上已深度集成汉化 / 全核鸡血 / IA·CLR 独立调压 / ReBAR）深度定制，融合 V6.0 原生 Resizable BAR 与 PCIe/内存稳定性调优，兼顾**老主板原生硬件兼容性**与**新显卡现代特性免工具支持**：

1. **V3.0 稳定硬件底座全保留（零兼容性妥协）**
   - **只动 8MB BIOS 关键模块**：Flash Descriptor、ME（`0x000000..0x7FFFFF`）、DMI 机型信息、开机 LOGO 与微码卷 FV3（`0xDA0000..0x1000000`）均与官方原片逐字节一致（原生不含 `0x306F2` 微码，POST 阶段天然保持 `MSR 0x8B = 0`；同时保留较新的 E5 v4 `0x406F1 rev 0x0B000038` 微码）；
   - **2021 版 Realtek UEFI UNDI 网卡驱动（`8D59EBC8`）**：在开启 `Above 4G Decoding` + `Resizable BAR` + 纯 UEFI（`CSM Disabled`）环境下，插着网线冷启动/重启直进系统，彻底杜绝跨代旧版驱动卡 POST `9A` 的问题；
   - **完整 `NCT5532D` 监控与全栈 NVMe**：完整保留 `NCT5532DPeiInit` / `SioDxeInit` / `SBPEI` 传感器链路与 `Nvme` / `NvmeSmm` / `NvmeDynamicSetup` 模块组，BIOS、LibreHardwareMonitor、FanControl 均可准确读取主板温度与 PWM 风扇转速。
2. **移植 V6.0 原生 Resizable BAR 引擎（彻底告别外挂工具）**
   - **内核级 `PciBus` 原生驱动**：从官方 V6.0 提取原生 `PciBus`（`3C1DE39F`）模块并完成针对 V3.0 变量结构的二进制重定位，直接移除外挂 `ReBarDxe`；
   - **清 CMOS 免工具自动生效**：将 `ResizeBarSupport` 与菜单中的 `Above 4G Decoding`（默认 `Enabled`）深度绑定，**即使扣电池清 CMOS 或恢复出厂默认设置，也无需再进系统运行 `ReBarState.exe`**，开机即自动激活大显存智取。
3. **专业术语精修双语 UI + 全量 Help 精校（0 缺字）**
   - **左栏精简硬件级中文**：基于原厂英文逐项精译，严格区分 `环形总线 (CLR/Ring)` 与 `非核心/系统代理 (Uncore)`，统一将 `IntelRCSetup` 规范译为 `Intel 平台设置`，标准总线/协议缩写保持简洁不折行；
   - **右栏 Help 英文对照 + 实效批注**：全量精译帮助说明并在首行置顶 `[Original English Name]` 便于随时对照原厂术语，在超频、调压、功耗墙与 C-State 等关键项补充 `[本固件]` 实际生效边界提示；
   - **内置 `SimSun 16px` 1bpp 点阵字库**：完整收录 `958` 个窄/宽字形，覆盖全部设置项、帮助说明与快捷键提示，实机显示锐利清晰、全固件 **0 缺字**。
4. **`A134C001` 全动态菜单联动鸡血与调压引擎**
   - **总闸门可控**：绑定 `超频功能总开关`（`OverClocking Feature`，默认 `启用`），设为 `禁用` 时一键跳过全部倍频与电压写入；
   - **IA / CLR 独立负压调节**：独立读取核心与环形总线电压偏移，分别写入 `MSR 0x150` Plane 0 / Plane 2（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 标准自检 + 免重刷动态倍频**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 识别 Haswell-EP（`0x306F2`）并自动读取熔丝最高睿频（如 E5-2696 v3 满血 `38x` 核心 / `30x` 环形总线），菜单保持 `0` 即自动满血，也可随时在 BIOS 内手动限频（如核心 `36x`、CLR `28/29x`）而无需反复改固件重刷；
   - **智能放宽功耗墙（`MSR 0x610`）**：自动将默认 `145W` TDP 平滑放宽至兼顾性能释放与 VRM 温度的 `PL1 = 220W / PL2 = 250W`（同时尊重用户手动设定的更高 RAPL 值），并最终置位 `OC_LOCK` 防止系统运行期被意外改写。
5. **四路默认库同步 + V6.0 稳定性调优（开箱即用）**
   - 同步写入 `FV0 NVAR`、`9221315B`、`FE612B72`（`$SPF`）与 `ABBCE13D`/`Setup` IFR 四套默认存储，清 CMOS 后即自动加载全套甜点配置：
   - **超频与低负载稳压预设**：默认开启 `OverClocking Feature`、`Overclocking Lock = Disable`、`CPU C State = Enable`、`Package C State limit = C2 state`（防止大幅负压下轻重负载切换掉压冻屏）、`CPU C6 report = Disable`、`CSM Support = Disabled`、`Above 4G Decoding = Enabled`、`ACPI Sleep State (S3) = Disabled`；
   - **同步 V6.0 PCIe / 内存稳定性默认项**：默认关闭 `PCH DMI ASPM` 与 `PCIe Root Port 1~8 L1 Substates`（降低独显与 NVMe 节能状态切换延迟及掉卡风险），默认设置 `MemTest = Disable` 与 `Command Timing = Auto`（加快大容量多通道内存自检启动并提升兼容性）。
6. **配套 Win11 24H2 / 25H2 微软签名级微码旁路脚本**
   - 附带 `WIN11_MCUPDATE_TOGGLE.bat`，采用系统同目录微软 WHQL 内核签名的 `mcupdate_AuthenticAMD.dll` 原位覆盖 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），彻底规避 Win11 新版系统直接删改微码 DLL 导致的开机蓝屏修复循环。


---

> ✅ **实机验证状态**：已在 HUANANZHI X99-TF V3.0 实机刷入并验证通过——**开机自动开启 Resizable BAR**，无需运行 `ReBarState.exe`；V3.0 网卡、NVMe、NCT5532D 风扇/温度监控全部正常。

---

## 二、目录结构与校验值

```text
Huananzhi-X99-TF-V3.0-ReBAR-Native/
├─ TFZH_V3R.ROM                     # 16MB 完整镜像（V3.0 稳定基底 + 原生 ReBAR + 稳定性默认项）
├─ TFZH_V3R_8M.bin                  # 对应 8MB BIOS 区镜像（推荐仅刷此区）
├─ FLASH_WINDOWS_V3R_BIOS_ONLY.bat  # Windows 推荐：备份并仅刷写 8MB BIOS 区
├─ FLASH_WINDOWS_V3R_FULL.bat       # Windows 整片：备份并刷写 16MB 完整镜像
├─ WIN11_MCUPDATE_TOGGLE.bat        # Windows 11 24H2/25H2 微软签名微码安全旁路脚本
├─ fpt.exe / fptw64.exe / ...       # 官方 FPT 9.1 刷写工具链
├─ screenshots/                      # 实机 BIOS 界面效果图（8 张）
├─ README.md / README_EN.md         # 中英文说明文档
└─ （免工具）                        # 已移植原生 ReBAR，不再需要 ReBarState.exe
```

| 文件 | 大小 (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V3R.ROM`** | 16,777,216 | `532f6a6a1f7db55cc73b99120cfd9012` |
| **`TFZH_V3R_8M.bin`** | 8,388,608 | `80dd23e6fb558538ca9412802008c1b9` |

* `TFZH_V3R.ROM` SHA-256：`afbf006b50dc469d2b250aae30701f5412fa4cd953e0ff60815aef7aa72cfecf`
* `TFZH_V3R_8M.bin` SHA-256：`f2b7ebd9b3929c8109dfa037237d66a10f2c734a9629998c7d8c8bbfd60bce69`

---

## 三、刷写与使用步骤

1. **刷写 8MB BIOS 区（推荐）**：右键 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) → **以管理员身份运行**，自动备份当前 8MB BIOS 至 `BACKUP_BIOS_PRE_V3R.BIN` 后刷入 `TFZH_V3R_8M.bin`（FPT 提示时按 `Y`）。
2. **清 CMOS / 加载默认值**：刷完重启进 BIOS 执行 **Load Optimized Defaults**（或断电清 CMOS），使原生 ReBAR 及新增 PCIe/内存默认项生效，随后按需在 `Intel 平台设置 → 超频设置` 中重新设置 IA/CLR 负压与倍频（**`偏移符号` 必须为 `-`，填正数无效**；可参考 IA `-50 ~ -65 mV`、CLR `-35 ~ -45 mV`，`5 mV` 步进）。
3. **开启 Win11 微码安全旁路**：如尚未启用，双击运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y`；**无需再运行 `ReBarState.exe`**，重启进系统后用 GPU-Z、HWiNFO、FanControl 验证 ReBAR 与传感器状态即可。
4. **回退经典 V3.0**：运行 `..\Huananzhi-X99-TF-V3.0\FLASH_WINDOWS_BIOS_ONLY.bat` 即可无损刷回本仓库经典的 V3.0 汉化鸡血版（`TFZH_8M.bin`）。
