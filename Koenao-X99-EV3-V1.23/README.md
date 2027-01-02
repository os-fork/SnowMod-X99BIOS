# 科脑 / PlexHD X99-EV3 V1.23（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `EV3V123ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `EV3V123ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `EV3V123ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `EV3V123ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `EV3V123ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `EV3V123ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 / PlexHD / Atermiter `ZX-99EV3 V1.23`（基于实机备份的华南 `X99-TF` 通刷底包，`$FID: GHX99014` / `2019-10-28` / Intel ME `9.1.37.1002`，**非科脑原厂底包**；不同于后期 `V1.51 / A9EV3403`，请勿混刷）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级重定位静态校验，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip) · [📄 实机底包备份（X99-TF / GHX99014）](原厂底包/ZX-99EV3_V1.23.bin)

本定制版 BIOS 基于 `ZX-99EV3 V1.23` 实机备份底包 [`原厂底包/ZX-99EV3_V1.23.bin`](原厂底包/ZX-99EV3_V1.23.bin) 深度定制（**经校验该实机底包实际为早期华南金牌 `HUANANZHI X99-TF` 通刷固件：`$FID: GHX99014`、编译日期 `2019-10-28`、Intel ME `9.1.37.1002`、SMBIOS Type 2 `HUANANZHI / X99-TF`，并非科脑官方原厂 `ZX-99EV3` 底包**），提供**中英对照与批注菜单、E5 v3 动态全核睿频与核/环/SA 三路独立降压（`A134C001` v5 + `PpmInitialize` 三点防覆写补丁）、`ReBarDxe` 可调 Resizable BAR 以及隐藏超频菜单全解锁**，同时完整保留底包 IFD/ME、原厂 `PciBus`、温控与网卡/声卡驱动（`v5.2` 已修复移植 `PciBus` 卡 POST `02` 及 `IntelRCSetup` 选项卡缺失问题；`v5.3` 进一步解锁 `XE 倍频限制` 2–24 核、`CPU - 高级电源管理调优`（含 `PP0_CURT_CFG_CTRL_MSR`）、`CPU C/T 状态控制`、`CPU 温控管理`、`Uncore (SA 电压)`、`SVID/FIVR` 与 `TJ-Max 偏移`，并将甜点预设版默认 `电源技术` 设为 `自定义`）。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（`901` 个字形），零缺失字形。
- **E5 v3 动态全核鸡血 + 核/环/SA 三路独立降压 + `PpmInitialize` 防覆写**：注入 `A134C001` v5.6 DXE 驱动并应用 `PpmInitialize` 三点防覆写补丁，自动解锁全核最高睿频并同步 IFR PL1/PL2 与 PCU CSR 功耗墙（默认 `Auto` 出厂熔丝 TDP，支持在 `SOCKET RAPL` 中手动调整 PL1/PL2 与时间窗口），可在 BIOS 中直接设置 Core / Ring / SA 降压（`5–110 mV`）与倍频。
- **支持 `ReBarDxe` Resizable BAR（搭配 `ReBarState.exe`）**：为兼容早期 `ZX-99EV3 V1.23`（`GHX99014`）硬件基座、避免跨代移植 `PciBus` 触发卡 POST `02`，`v5.3` 延续 `v5.2` 兼容方案，保留原厂 `PciBus` 并注入 `ReBarDxe` 驱动（默认关闭 CSM 并启用 `Above 4G Decoding`），进系统后以管理员运行目录内 `ReBarState.exe` 输入 `32` 回车重启即可启用 Resizable BAR。
- **隐藏超频、电源管理与内存调节菜单全解锁**：解锁 `OverClocking Feature`（超频设置）、`Page Policy`（页面策略）、`Memory Training`（内存训练）与 `XE Ratio Limit`（`XE 倍频限制`，`v5.3` 解锁全部 `1–24 核`倍频限制）；`v5.3` 同步解锁 `CPU - 高级电源管理调优`（含 `配置 PP0_CURT_CFG_CTRL_MSR`；`电流限制 (TDC)` 上限 `2040` / `255 A`，推荐填 `2000` / `250 A`，切勿填 `2048`，会溢出 8 位 VR12.5 SVID 上限导致卡 POST `92`，`v5.6` 驱动亦内置 `<= 2040` 钳位保护）、`CPU C 状态控制` / `CPU T 状态控制`、`CPU 温控管理`、`Uncore (SA 电压)`、`SVID/FIVR` 与 `TJ-Max 偏移` 等隐藏菜单（原厂已在 `Memory Configuration` 内开放 `Memory Timings & Voltage Override` 时序电压菜单）。
- **精准微码清理 & 稳定性调优**：移除 `0x000306F2 rev 0x3D` 微码同时完整保留 `MPDT` 与 E5 v4 `0x000406F1 rev 0x0B00002E`，预设 C0/C1 封装限制、禁用 C6 / PCH DMI ASPM / PCIe Root Port 1~8 L1 Substates / MemTest，兼顾鸡血降压高负载稳定性。
- **开箱甜点默认（`v5.6`）**：甜点预设版默认 `电源技术 = 自定义`（`IntelSetup[0x135A] = 2`），在 `Platform` IFR、`FV[0]/FV[1] StdDefaults`（含活跃 `IntelSetup` 尾节点）、`9221315B` 与 `AMITSE $SPF` 四重默认存储同步；`_DEF` 兼容默认版保持原厂 `电源技术 = 节能`（`1`）。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 / PlexHD / Atermiter `ZX-99EV3 V1.23`（16 MB SPI Flash）**。本固件采用实机通刷的 **华南 `HUANANZHI X99-TF`（`$FID: GHX99014`，`2019-10-28`，ME `9.1.37.1002`）** 16 MB 底包基座（**并非科脑自研/官方原厂底包**），与 [`Koenao-X99-EV3/`](../Koenao-X99-EV3/README.md) 的 `V1.51 (A9EV3403)` 固件基座不同，**严禁混刷**！本固件目前 **⚠️ 暂未实机测试**，刷写前务必先备份当前可点亮的完整固件，保证供电稳定、勿在高负载下操作，并建议备好编程器以防万一。
> 2. **按显卡新旧选择 `[1]` 甜点预设版或 `[2]` 兼容默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点预设版**（默认关闭 CSM、开启 Above 4G 与鸡血/C-State/ASPM/L1 Substates 调优）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 兼容默认版（`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G 等原厂默认值以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、`ReBarDxe` 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`一键刷写BIOS.bat`**，仅覆盖 8 MB BIOS 区域，完全不动主板原厂 IFD 与 Intel ME 分区，安全性最高。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将整个 `Koenao-X99-EV3-V1.23` 文件夹解压到**纯英文短路径**（例如 `D:\Koenao-X99-EV3-V1.23`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**。按提示选择 `[1]` 或 `[2]` 后，脚本会自动备份当前 8 MB BIOS 区为 **`本机本机备份/<run>-BIOS备份.bin`**，写入固件（当 FPT 询问是否继续时按 **`Y`**）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS（或进 BIOS 按 **`F3`** 加载优化默认值 + **`F4`** 保存退出）。
2. 此时超频总开关、纯 UEFI、`大于 4G 地址解码`、C0/C1 封装限制均已甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 如需调整降压或倍频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 开启 E5 v3 动态全核鸡血与核/环调压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | 解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），建议从 `-50 mV` 起步测试 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档有助于稳定 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），避免缓存降压过深报错 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），运行前自动探测 `0x80000310` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **锁倍频 `E5-26xx v3` 调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。** `v5.6` 起不锁倍频 `E5-16xx v3 / XE`（`ocBins == 7`）已由 `A134C001 v5.6` 完整接管 `MSR 0x150`，支持固定电压（Override）与 `[+]`/`[-]` 偏移（详见 [E5_16XX_V3_OC_GUIDE.md](../docs/E5_16XX_V3_OC_GUIDE.md)）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Windows 10/11 微码安全旁路与启用 ReBAR
- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
- **启用 Resizable BAR**：确认 BIOS 中 **`大于 4G 地址解码` = `启用`** 且 **`CSM 兼容支持` = `禁用`** 后，在 Windows 下右键以管理员身份运行同目录的 **`ReBarState.exe`**，输入 **`32`** 回车写入设置并重启，随后在 GPU-Z 中查看 `Resizable BAR` 显示 `Enabled` 即可（若后续清过 CMOS，需重新运行一次 `ReBarState.exe`；若使用 `_DEF` 兼容默认版且显卡支持 UEFI GOP，请先在 BIOS 内将 `Video` 设为 `UEFI` 重启并禁用 `CSM`、开启 `Above 4G` 后再运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`EV3V123ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`EV3V123ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`EV3V123ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点预设版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 的亮机卡无法在纯 UEFI 模式下亮屏。
  - 可先清 CMOS 或借支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；或者重刷时直接选择 **`[2]` 兼容默认版（`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`）**。
- **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？GPU-Z 显示 `Disabled` 怎么办？**
  - **这是正常现象，并非漏加 ReBAR**：`ZX-99EV3 V1.23` 原厂菜单与 `$SPF` 中未预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中 **`大于 4G 地址解码` 下方直接就是 `SR-IOV 支持`**。
  - 为确保早期 `V1.23` 主板不卡 `02`，`v5.3` 延续 `v5.2` 兼容方案，保留了原厂 `PciBus` 并注入 **`ReBarDxe` 驱动**。只要确认 **`大于 4G 地址解码` = `启用`** 且 **`CSM 兼容支持` = `禁用`**，进 Windows 后右键以管理员身份运行套件目录内的 **`ReBarState.exe`** 输入 **`32`** 回车并重启，GPU-Z 即可显示 `Resizable BAR: Enabled`。若曾清过 CMOS 或需关闭 ReBAR，重新运行 `ReBarState.exe`（输入 `0` 可关闭）即可。
- **Q：怎么回退到刷机前或本次实机备份底包？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  - **回退到本次实机备份底包（`X99-TF / GHX99014`）**：将 [`原厂底包/ZX-99EV3_V1.23.bin`](原厂底包/ZX-99EV3_V1.23.bin) 复制到同级目录并执行 `fptw64.exe -f ZX-99EV3_V1.23.bin`（或配合 CH341A / XGecu 等编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`微码开关工具.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座完整保留 & 品牌印记**
   - 经静态解析确认，实机备份底包 `ZX-99EV3_V1.23.bin` 实际源自早期 **`HUANANZHI X99-TF` 通刷固件**（`$FID: GHX99014`，Build `2019-10-28`，Intel ME `9.1.37.1002`，SMBIOS `HUANANZHI / X99-TF`），并非科脑官方原厂 `ZX-99EV3` 底包。本固件完整保留底包 `0x000000..0x7FFFFF`（IFD + Intel ME）、`FV_NVRAM` 边界结构、板载 SMBIOS/DMI (`DAF4BF89 @ 0xA724B0`)、开机 Logo (`7BB28B99`) 及温控/网卡/声卡/USB/NVMe 驱动。
   - 在 `AMITSE.efi` (`B1DA0ADF`) 原位修补硬编码顶/底栏、对齐 `DataDirectory[2].Size` 并重算 PE CheckSum（`0x00063357`），同时注入 `SnowModBrandDxe`（`5A90D301`，版本 `SnowMod-EV3-V123-v5.5`）在 `ReadyToBoot` 同步 SMBIOS Type 0/1/2 Str 3/11（完整保留底包 Type 2 厂商 `HUANANZHI` 与型号 `X99-TF`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE` (`B1DA0ADF`, 135 条)、`Setup` (`899407D7`, 左栏 538 条 / 帮助 117 条) 与 `Platform` (`ABBCE13D`, 左栏 4,308 条 / 帮助 858 条)，保留 `[Original English Name]` 英文原名对照与 `[本固件]` 实效说明。
   - 在 `AMITSE` 中从零构建嵌入 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=103`, `wide=798`，共 `901` 个字形），经独立校验覆盖全固件全部字符，**0 缺失字形**、**0 机翻黑名单词**。
3. **动态全核睿频解锁（`A134C001` v5.6 + `PpmInitialize` 三点防覆写补丁）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CB`** 字节，对应 `OverClocking Feature @0x161E`、`PL1/PL2 @0x13B5/0x13BC`、`Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`SA Voltage Offset @0x1684`/`Prefix @0x1686`、`CLR Min Ratio @0x17A7`）注入精确匹配的 `A134C001-0001-4C34-9A00-000000000001` v5 DXE 驱动（`@0xB67718`）。
   - 对原厂 `PpmInitialize` (`3FFCAE95 @0x8C3C18`) 应用三点防覆写补丁（跳过 `MSR 0xCE[29]==1` 时对 `MSR 0x610` 与 PCU CSR `0x0A0040E8/EC` 的 `1.0x/1.2x` 覆写，并跳过 `ExitPmAuth` 阶段 `CAPID4[28]==0` 时对 `0x0A0040EC[31]` 的锁死），与 `A134C001` 配合解除 BIOS/PPM 侧功耗墙覆写。
4. **精准微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`17088572 @ 0xE791F8`) 与 `FIT @ 0xD70000` 移除 Haswell-EP `0x000306F2 rev 0x3D` 微码，前移对齐剩余 4 组微码并**完整保留末尾 `MPDT` 结构** (`0xE97210`) 及 `0x000406F1 rev 0x0B00002E`（Broadwell-EP E5 v4）、`0x000406F0`、`0x000306F0`、`0x000306F1` 微码；同时确认 `FV_MAIN` 内 `17088572 @ 0xA72888` 为空占位表（仅含 `0xFF` + `MPDT`）并保持原位不动。
5. **保留原厂 `PciBus` + 注入 `ReBarDxe`（`v5.2` 引入、`v5.3` 延续的兼容方案）**
   - 经诊断确认 `ZX-99EV3 V1.23` 早期硬件基座无法兼容跨代移植自 `X99-TF-V6.0` 的 `PciBus`（会导致上电极早期卡 POST `02`），故 `v5.2` 还原原厂 `PciBus` (`3C1DE39F @ 0xB40A58`, `32,764 B`) 并在 `FV_MAIN` 注入 `ReBarDxe` (`A8EE1777`, `2,802 B`)；
   - 默认启用 `Above 4G Decoding` 并默认禁用 `CSM Support`，配合 `ReBarState.exe`（设 `32`）即可稳定启用 Resizable BAR。
6. **隐藏超频与电源管理菜单全部解锁（`v5.2` 修复 `IntelRCSetup` 解析中断，`v5.3` 扩展解锁）**
   - 解锁 `OverClocking Feature` (`0x03F0`)、`Page Policy` (`0x007D`)、`Memory Training` (`0x007E`) 与 `XE Ratio Limit` (`0x0381`) 隐藏子菜单（修复 `v5.1` 中 `Platform` FormPkg 开头 `0x163..0x168` 被误覆写为 `0xFF` 及 `0x007D`/`0x0381` 表达式栈异常导致 `IntelRCSetup` 选项卡整体消失的 Bug，已用 `ifrextractor` 全量通过校验）；原厂已开放 `Memory Configuration → Memory Timings & Voltage Override` (`0x0081`)，无需插入额外 `EFI_IFR_REF` 或平移 `$SPF` 指针。
   - `v5.3` 原位解锁 `Platform` IFR 内 9 处 `SuppressIf` 常量条件（零 IFR 长度变化，`$SPF` 指针保持有效）：`XE 倍频限制` 2–24 核、`CPU - 高级电源管理调优`（`PowerCTL_MSR` / `PP0_CURT_CFG_CTRL_MSR` 等 6 个子菜单，其中 `电流限制 (TDC)` 上限 `2040` / `255 A`，推荐填 `2000` / `250 A`，切勿填 `2048`，会溢出 8 位 VR12.5 SVID 上限导致卡 POST `92`，`v5.5` 驱动亦内置 `<= 2040` 钳位保护）、`CPU C 状态控制` / `CPU T 状态控制`、`CPU C 状态` 开关、`增强停机状态 (C1E)`、`CPU 温控管理`、`CPU 电源管理调优`、`Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim` 以及 `Uncore (SA 电压)` / `SVID/FIVR`。
7. **四重默认存储全同步（含副 `Setup` 隔离与显式 `0x5B` 同步）**
   - 同步更新 `FV_NVRAM StdDefaults`（`FV[0]` + `FV[1]` 镜像，精确跳过 6 字节副 `Setup` 以零污染 `IntelSetup`，并同步活跃 `FV[1] IntelSetup` 尾节点）、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR（含 `CSM` / `Boot option filter` / `Storage` / `Video` 显式 `EFI_IFR_DEFAULT (0x5B)`）：
     - 甜点预设版：`Above 4G Decoding = Enabled`、`CSM Support = Disabled`、`Boot option filter = UEFI only`、`Storage / Video / Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`（反向逻辑 raw=`1`）、`CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3/C6 report = Disable`、`PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disable`、`Command Timing = Auto`、`电源技术 (Power Technology) = 自定义 (Custom, raw=2)`（`v5.3`，四重默认存储同步：Platform IFR `OneOfOption Value=2 Default`、`FV[0]/FV[1] StdDefaults` 与活跃 `IntelSetup` 尾节点、`9221315B`、`$SPF` 默认值 `DefaultId=0`）。
     - 兼容默认版（`EV3V123ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（开启 CSM、关闭 Above 4G/ReBAR、`电源技术 = 节能 (raw=1)` 等，`FV[0..1]` 的 `StdDefaults` 与原厂底包一致），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99-EV3-V1.23/
├─ EV3V123ZH_8M.bin                     # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ EV3V123ZH_DEF_8M.bin                 # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ EV3V123ZH.ROM                        # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ EV3V123ZH_DEF.ROM                    # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat            # Windows 10/11 微软签名微码旁路脚本
├─ ReBarState.exe                       # ReBarDxe 显存 BAR 大小配置工具（管理员运行输入 32）
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ 原厂底包/
   └─ ZX-99EV3_V1.23.bin                # 实机备份 16MB 底包（实际为 HUANANZHI X99-TF / GHX99014，2019-10-28）
```

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`原厂底包/ZX-99EV3_V1.23.bin`](原厂底包/ZX-99EV3_V1.23.bin) | `16,777,216` 字节 (`16MB`) | 实机备份 16MB 底包（实际为 `HUANANZHI X99-TF` / `$FID: GHX99014`，`2019-10-28`，非科脑原厂底包） | `b394548826538050b18e185216d9962c` | `0339f4ff092b4fb4d90615061c5cf9bd69cc2261bc7bb0a62c2f346312c46e9c` |
| `EV3V123ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（`v5.6`，前 8MB IFD/ME 与原厂逐字节一致） | `7cfb009764e512c342ba2985f1f2ea5e` | `46f9982d4d93e56797d4e4faabde8121f74119726ed0ad4705df21511f4668fe` |
| `EV3V123ZH_DEF.ROM` | `16,777,216` 字节 (`16MB`) | 兼容默认版 16MB 完整镜像（`v5.5`，前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `90738cd5c3875e6728893edad549daea` | `d67894a091689ae66e453052cf400aa4239ad813c1570a57a4c0f539fd3199ba` |
| `EV3V123ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`v5.6`，`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `87d0afc34bd037ab92b884ab1c03ddfc` | `dd0ee43b6ea09598b9b28cf94f382fcd0773ec39a4137db380ed2c5306e50e44` |
| `EV3V123ZH_DEF_8M.bin` | `8,388,608` 字节 (`8MB`) | 兼容默认版 8MB 纯 BIOS 区（`v5.5`，保持原厂默认设置，老显卡/无 GOP 兼容） | `6f37599f460e661c29779d6983177a86` | `a6156909036d3edbfe5ba9a42b303a89f8466c9ade91f356abc5d50a629ab345` |

</details>
