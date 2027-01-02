# 鹰捷 YINGJIE ZX-X99D3M V2.1（`9D3MR202` 定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `YJD3MZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `YJD3MZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `YJD3MZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `YJD3MZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `YJD3MZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `YJD3MZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：鹰捷 YINGJIE `ZX-X99D3M V2.1`（`$FID = 9D3MR202`，2026-01-29 原厂底包，8 系拆机桥 ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783` / DDR3 四通道，16 MB SPI Flash）
> **验证状态**：✅ 社区已实测（官网玩家实测 E5-2673 v3 + 4×16GB 内存 + RX 9070 XT 甜点预设版，IA `-60mV` / CLR `-20mV`，正常点亮并开启 ReBAR）
> **快速入口**：[📦 下载一键刷写套件 (Yingjie-ZX-X99D3M-V2.1-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip) · [📄 原厂 16MB 公包底包](原厂底包/9D3MR202.bin) · [🔗 需求来源 Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24)

基于 [Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24) 机型并升级采用官方纯净无 IO 公包 `ZX-X99D3M V2.1` [`原厂底包/9D3MR202.bin`](原厂底包/9D3MR202.bin)（`$FID = 9D3MR202`，2026-01-29，未初始化出厂 ME `9.1.37.1002`，与原备份 `IFD`/`FV_MAIN`/`FV_BB` 逐字节一致）深度定制。**保留原机四通道 DDR3 内存布线与 PCIe/显示通道初始化，免去跨刷科脑导致的通道丢失与 DP 无输出问题**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5.1）**：内置 `A134C001` v5.5 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁（附 `A134S3Pei` XIP 驱动），支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1 rev 0x0B000036` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `901` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x36]` / `Setup[0x37]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）隐藏限制，并在 `内存设置`（`0x0004`）中插入 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 2,111 处指针同步。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点预设版默认关闭 CSM、OpROM 统一为 UEFI、显示模式对齐 `800×600`、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`，并清理原厂实时备份内残留的 186 条脏 NVRAM；另提供 **`YJD3MZH_DEF`** 原版默认伴随版，兼容 **老显卡 / 无 GOP 显卡**。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严格核对硬件批次**：本固件已获 **✅ 社区已实测**（官网玩家实测 E5-2673 v3 + 4×16GB 内存 + RX 9070 XT 甜点预设版，IA `-60mV` / CLR `-20mV`，正常点亮并开启 ReBAR；已完成全部校验和、LZMA 流、点阵字库、四重默认存储与 `audit-ffs` / `UEFIExtract` 静态审计）。刷前请肉眼核对主板 PCB 丝印为 **鹰捷 `ZX-X99D3M V2.1`（`$FID = 9D3MR202`、2026-01-29、8 系芯片组 ME `9.1.37.1002`、DDR3 四通道、16 MB SPI Flash）**，**严禁与科脑 `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)` 等其他 `X99D3` 主板混刷**！
> 2. **已跨刷过其他板卡固件的回退说明**：如果您此前已跨刷了科脑 `XD3201` 等异厂固件，请确认使用本目录的 **`YJD3MZH_8M.bin`**（或直接用编程器整片写入 16 MB **`YJD3MZH.ROM`**），并在刷完后**断电清 CMOS**；若曾刷坏前 8 MB IFD/ME 或卡死无法进系统，禁止再运行 Windows 脚本，请直接使用编程器整片写入 16 MB **`YJD3MZH.ROM`**（无 GOP 老卡用 **`YJD3MZH_DEF.ROM`**）。
> 3. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点预设版（`YJD3MZH_8M.bin` / `YJD3MZH.ROM`，现代 UEFI 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 兼容默认版（`YJD3MZH_DEF_8M.bin` / `YJD3MZH_DEF.ROM`，老显卡 / 矿卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\YJD3M\`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 与新手调压推荐
1. 刷完重启请**断电清 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认 + **`F4`** 保存重启）。
2. 甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。；如需降压降温，进入 **`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关 |
| `核心最大超频倍频` | `0`（自动满血）或按需限频 | `0` 自动解锁全核最高睿频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 支持 `5–110 mV` 负压，建议从 `-40 mV` 起步烤机 |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压保守一些以防 WHEA 报错（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，DDR3 四通道建议保守或留 `0` |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 填 `[+]` 不会生效。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路
- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座 & SnowMod 品牌印记**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂纯净公包 [`原厂底包/9D3MR202.bin`](原厂底包/9D3MR202.bin) 逐字节一致（未初始化出厂 ME `9.1.37.1002`，与原备份仅 ME 运行区 74 KB 初始 `0xFF` 及 NVRAM 差异，8 MB BIOS 区哈希不变）；完整保留原机 `SioDxeInit`、`GenericSio`、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-YJD3M-v5.6`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
   - `GraphicsConsole` (`43E7ABDD`) 与 `CsmVideo` (`29CF55F8`) Mode 0 统一从 `640×480` 补丁对齐为 `800×600`。
2. **`A134C001` v5.6 + `PpmInitialize` 三点防覆写 + `A134S3Pei`**
   - 针对本板 `IntelSetup`（总长 `0x17CA`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A6`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5.6（`VariableWrite AND CpuCsrAccess` 小端序 DEPEX）。
   - `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) 精确命中并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死（重算 PE CheckSum）。
   - 在 `FV[3]` VTF 前 `PAD` 槽位注入 32 位 XIP `A134S3Pei`（`ImageBase=0xFFEDE7F8`，不移动微码与 VTF；因原厂 IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，`Setup[0x2A]` 保持 `0`）。
3. **原生 ReBAR + IFR 解锁与 `$SPF` 偏移平移 + 四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（读取 `Setup[0x36]` / `Setup[0x37]`），保持零改动。
   - 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，并在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF`（`QID=0x2852`）打开 **`0x0081`（内存时序与电压手动调节）**，同步将 `$SPF` (`FE612B72`) 中 2,111 个 Platform IFR 指针与长度表（`206978 -> 206993`）平移 `+15` 字节，补充 `CONTROL_INFO` 并修正 `Page 0x0081` 的 `PageParentID`。
   - 将原厂实时备份 `FV[0]` 中的 186 条旧 NVAR 链表重构为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`，同步 `9221315B`（跳过 6 字节副 `Setup`）+ `$SPF`（含 `ReBAR` / `CSM` / `Storage` / `Video` 等 14 项含 `ndef` 显式表项）+ `Setup/Platform` IFR（含显式 `0x5B` `EFI_IFR_DEFAULT`、反向 `Overclocking Lock = 1` 与 `OpROM = UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x43`，保留 `0x0406F0`、`0x0406F1 rev 0x0B000036`（E5 v4）、`0x0306F0`、`0x0306F1` 与 `MPDT`，同步更新 `FIT`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Yingjie-ZX-X99D3M-V2.1/
├─ YJD3MZH_8M.bin                      # 甜点预设版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ YJD3MZH_DEF_8M.bin                  # 兼容默认版 8MB 纯 BIOS 区（老显卡/矿卡兼容）
├─ YJD3MZH.ROM                         # 甜点预设版 16MB 完整镜像
├─ YJD3MZH_DEF.ROM                     # 兼容默认版 16MB 完整镜像
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat  # DOS 刷写脚本
├─ 微码开关工具.bat           # Win10/11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ 原厂底包/
   └─ 9D3MR202.bin                      # 原厂 16MB 纯净无IO公包底包（$FID = 9D3MR202，2026-01-29）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YJD3MZH.ROM`** | `16,777,216` | 甜点预设版 16MB 完整镜像 | `336522bec4e20e5a157eb7272990f8b1` | `a7a885030d848244d50952031d4bc7e993a732c829ad987186102a4b81adff34` |
| **`YJD3MZH_8M.bin`** | `8,388,608` | 甜点预设版 8MB 纯 BIOS Region | `e9fdb78f525f0968a245bb7085da7703` | `eed4c6e8b124d69cd9c377b80564529183af01fe91b28aea9cd159729c56a8cf` |
| **`YJD3MZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（老显卡兼容） | `0d553ff32b7171255ab679f5828515db` | `d64a900debc8e93c09fabda7f1d952b3c88198aa182ada0e53120662a03845aa` |
| **`YJD3MZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（老显卡兼容） | `0836521747269ea261c42dd005d40298` | `5dce99d92cfa0b0cea1f259a839298243ab4e99260a8ca5e3da6bfab40904aff` |
| [`原厂底包/9D3MR202.bin`](原厂底包/9D3MR202.bin) | `16,777,216` | 原厂 16MB 纯净无IO公包底包（`9D3MR202`） | `65530bb730ebb4acb9df340b949dff05` | `dd079da8b5b3b8b20784dad6221ce198c507af88147ebb774b565d722365d76b` |

</details>
