# 科脑 KOENAO ZX-X99D3 V2.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `ZXD3V2ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `ZXD3V2ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `ZXD3V2ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `ZXD3V2ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `ZXD3V2ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `ZXD3V2ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 KOENAO `ZX-X99D3 V2.0`（`$FID = JX9D3205`，2026-09-17 商家公包，SIO `NCT6796D`，16 MB SPI Flash）
> **验证状态**：✅ 社区已实测（B 站玩家 [大西瓜没你甜](https://www.bilibili.com/video/BV1mQCqz5ExC) 刷入 8M 甜点预设版 `JX9D3205` 正常使用；注：个别批次有反馈未见内存时序调节或进 BIOS 乱码，请务必先核对 `$FID = JX9D3205` 并留存备份）
>
> [Discussion #23](https://github.com/snow930/SnowMod-X99BIOS/discussions/23) — nihaoya29 的截图确认 ZX-X99D3 V2.0（`JX9D3205`）刷入 SnowMod-X99BIOS 后已进入 Windows 10 22H2。配置为 E5-2696 v3、4×8 GB DDR3-1600 和 Intel Arc A770 16 GB，GPU-Z 显示 ReBAR 已启用。
> **快速入口**：[📦 下载一键刷写套件 (Koenao-ZX-X99D3-V2.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip) · [📄 原厂 16MB 底包备份](原厂底包/JX9D3205.bin)

基于科脑 `ZX-X99D3 V2.0` 原厂 16 MB 公包 [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin) 深度定制。**不用手动外挂 EFI 驱动**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5.6 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1 rev 0x0B000036` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `912` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 SnowMod 品牌印记与 `568×151 4bpp` 图形 Logo。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x36]` / `Setup[0x37]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）隐藏限制，并在 `内存设置` 中补全 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 偏移同步。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点预设版默认关闭 CSM、OpROM 统一为 UEFI、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`；另提供 **`ZXD3V2ZH_DEF`** 原版默认伴随版，兼容无 GOP 老显卡。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对型号与实测说明**：本固件已获 **✅ 社区已实测**（B 站玩家 [大西瓜没你甜](https://www.bilibili.com/video/BV1mQCqz5ExC) 刷入 8M 甜点预设版 `JX9D3205` 正常使用；另个别批次有反馈进 BIOS 乱码或未见内存时序调节）。刷前请务必核对主板型号与底包版本为 **科脑 `ZX-X99D3 V2.0`（`$FID = JX9D3205` / `NCT6796D`）** 并保留原厂备份。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点预设版（`ZXD3V2ZH_8M.bin` / `ZXD3V2ZH.ROM`，现代显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 兼容默认版（`ZXD3V2ZH_DEF_8M.bin` / `ZXD3V2ZH_DEF.ROM`，老显卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **优先仅刷 8 MB BIOS 区**：解压到纯英文短路径后，右键以管理员身份运行 **`一键刷写BIOS.bat`**（自动校验 `8388608` 字节、备份原片并在刷后回读校验，不动 IFD/ME）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\ZXD3V2\`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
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
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，大内存/四通道建议保守或留 `0` |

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

1. **原厂硬件基座 & SnowMod 三层品牌印记**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂 [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin) 逐字节一致；完整保留 `NCT6796DPeiInit`、`GenericSio`、`SioDxeInit`、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；开机 Logo (`7BB28B99`) 重渲染为匹配原厂的 `568×151 4bpp` 纯黑底灰度 BMP；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-ZXD3V2-V10`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
2. **`A134C001` v5.6 + `PpmInitialize` 三点防覆写**
   - 针对本板 `IntelSetup`（总长 `0x17CA`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A6`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5.6（`VariableWrite AND CpuCsrAccess` DEPEX）。
   - `PpmInitialize` (`3FFCAE95`) 精确命中并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死。
3. **原生 ReBAR + IFR 解锁与 `$SPF` 偏移平移 + 四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（ExtCap `0x15 @ 0xD6C2`，读取 `Setup[0x36]/[0x37]`），保持零改动。
   - 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，并在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF` 打开 **`0x0081`（内存时序与电压手动调节）**，同步将 `$SPF` (`FE612B72`) 中 2,111 个 Platform IFR 指针与长度表 (`0x7E3B0`) 平移 `+15` 字节。
   - 同步 `FV[0] StdDefaults` + `9221315B`（精确跳过 6 字节副 `Setup`）+ `$SPF`（含 `ReBAR` `ndef=2`、`CSM/Storage/Video` `ndef=1` 显式表项）+ `Setup/Platform` IFR（含反向 `Overclocking Lock = 1` 与 `OpROM = UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x43`，保留 `0x0406F0`、`0x0406F1 rev 0x0B000036`（E5 v4）、`0x0306F0`、`0x0306F1` 与 `MPDT`，清除 `FIT[5]`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-ZX-X99D3-V2.0/
├─ ZXD3V2ZH_8M.bin                      # 甜点预设版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ ZXD3V2ZH_DEF_8M.bin                  # 兼容默认版 8MB 纯 BIOS 区（老显卡兼容）
├─ ZXD3V2ZH.ROM                         # 甜点预设版 16MB 完整镜像
├─ ZXD3V2ZH_DEF.ROM                     # 兼容默认版 16MB 完整镜像
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat # DOS 刷写脚本
├─ 微码开关工具.bat            # Win10/11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ 原厂底包/
   └─ JX9D3205.bin                      # 原厂 16MB 公包底包（$FID = JX9D3205）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3V2ZH.ROM`** | `16,777,216` | 甜点预设版 16MB 完整镜像 | `44fd6a3f4d956a5d8da042bff8ef1e6f` | `bb33c52c69edfc0a9d2cd49abbc6980689f99bece7269f3357ff2935343ed82e` |
| **`ZXD3V2ZH_8M.bin`** | `8,388,608` | 甜点预设版 8MB 纯 BIOS Region | `911a93da1e4562230cffaafc7c034ac5` | `6a9915ba85ce80a493890f1bbb10e1f34326fd78066153e62b371a1808219e77` |
| **`ZXD3V2ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（老显卡兼容） | `538fc86289f25a9a4cd2fa8128b0e128` | `f09e56c7d18438451d458295d86d6d0462ce3b41b139ceed0a9ea937dcd08a8a` |
| **`ZXD3V2ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（老显卡兼容） | `365cdbf2eb3f7ce77b78374f36e13b4e` | `747e4d8da73e2c93daf41e5c0baed744b33b1960e7ffb1c82766e30ee5a09b46` |
| [`原厂底包/JX9D3205.bin`](原厂底包/JX9D3205.bin) | `16,777,216` | 原厂 16MB 公包底包（`JX9D3205`） | `efbd3cdd51324baf3659ffd4da4c3d91` | `7978d1d778d4dc53a414bab68598b0c024d394ce933f3edaf6e1b81355bcaab5` |

</details>
