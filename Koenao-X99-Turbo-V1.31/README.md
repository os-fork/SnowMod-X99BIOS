# 科脑 X99-Turbo V1.31（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `TB131ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `TB131ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `TB131ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `TB131ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `TB131ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `TB131ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 X99-Turbo V1.31（单路 LGA2011-3，桌面 8 系拆机桥 `ME 9.1.30.1008` / `PCHSTRP0 = 0x0020D7A2`，16MB SPI 芯片，`$FID = X99H8816`，`2023-02-24`，`IT8772E`）｜**验证状态**：⚠️ 未实机测试（基于 [Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74) 社区实机备份底包定制）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TB131/Koenao-X99-Turbo-V1.31-flash-kit.zip) ｜ [English Version](README_EN.md)

基于 [Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74) 网友 **ow989** 提供的实机备份底包 `REC_16M_X9H8A00X_20230224.bin`（`$FID = X99H8816`，`2023-02-24`，SMBIOS `OEM / X99-Turbo `）深度定制，完整保留原厂前 8MB IFD/ME (`9.1.30.1008`)、原厂硬件驱动与板卡标识；移除底包自带的旧版固定负压 `Ser8989_DXETurboHack`，重建纯净 `FV[0]` 单条 `StdDefaults` 并清空脏备份 `FV[1]`，升级为 **`SnowMod-X99BIOS v5.5`**（可调全核鸡血 + IA/CLR/SA 独立负压 + `A134S3Pei v5.5` + 同源移植原生 `PciBus` ReBAR 与 `Above 4G` 联动 + `640×480 → 800×600` 分辨率修复 + `SimSun 16px` 双语对照菜单）。

---

## ✨ 刷完能带来什么？

* **中英对照与批注菜单 + `SimSun 16px` 点阵字库**：左栏精简专业中文，右栏首行保留 `[Original English Name]` 英文原名对照并补充 `[本固件]` 实效批注（完整补齐 `IT8772E` 智能风扇、硬盘安全、S5 定时唤醒与 AMITSE 快捷键说明）；内置 `895` 字形 `SimSun 16px` 点阵字库，0 缺字、0 机翻黑名单命中、格式符 100% 保留。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立调压 + 不锁倍频 XE 超频接管 (`SnowMod v5.5`)**：彻底移除旧版写死负压的 `Ser8989_DXETurboHack`，注入 `A134C001 v5.5`（搭配 `PpmInitialize` 3 点防覆写补丁）与 32 位 XIP `A134S3Pei v5.5`；支持 `ocBins == 7`（E5-16xx v3 / XE）直接接管 `MSR 0x150`、`MSR 0x601 <= 2040`（255A）电流上限钳位及 `SmOcSnap` 56B 运行态快照。甜点预设版默认 `C0/C1`、`PL1 Ovrd = Enabled / Auto (1.2x/1.4x TDP) / PL1 Tau = 56s`、Core `-30 mV` / CLR `-20 mV` / SA `0 mV`；插 E5 v4 也可直插点亮。
* **同源移植原生 `PciBus` ReBAR（联动 `Above 4G`）**：从同 `$FID` 族系 `TG-X99G581` 移植原生 `PciBus` (`3C1DE39F`) 并经 `capstone` 反汇编逐指令重定位至本板 `Setup` 缓冲长度 **`0x5E`**（`mov ecx, 0x5e`），将 `Above 4G` 与 `Re-Size BAR` 均联动绑定至 `Setup[0x26]`（`SR-IOV` → `0x27`，`BME DMA` → `0x28`，`[rdi]` 块全部 28 项 `-0x0E` 平移），甜点预设版清 CMOS 后开箱即用，**无需 `ReBarState.exe`**。
* **修复科脑系 `640×480` Mode 0 与脏 NVRAM**：同步将 `GraphicsConsole` (`0x1FCC`) 与 `CsmVideo` (`0xADC`) Mode 0 从 `640×480` 修正为标准 `800×600`；以原厂 `9221315B` 纯净 `StdDefaults` 重建 `FV[0]` 并擦除 `FV[1]` 全 `0xFF`，彻底消除前机主残留 NVAR 脏数据与 `UEFIExtract` 告警。
* **解锁隐藏菜单 + 四重默认存储全同步**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（原厂已开放 `内存时序与电压手动调节` `Form 0x0081`），并同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform IFR`。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **严禁与同 `$FID = X99H8816` 兄弟板混刷**：本固件**仅限科脑 X99-Turbo V1.31（`$FID = X99H8816`，`2023-02-24`，8 系拆机桥 `ME 9.1.30.1008`，`PCHSTRP0 = 0x0020D7A2`，`IT8772E`，16MB SPI）**。虽然与精粤 `X99M-H D3`、`X99 TITANIUM D3/D4 V1.21` 及 `TG-X99G581` 共享 `$FID = X99H8816`，但硬件与 SIO（`IT8772E`）不同，**严禁跨板混刷**！如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **选对版本**：**MBR 系统盘与不支持 ReBAR 的老卡必选 `TB131ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（如 `C:\TB131\`），运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：切勿在 `CSM → 视频 = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`；如需开启，请按顺序：**先将 `视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G`**。若已乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\TB131\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 丝印（`X99-Turbo V1.31`）与引导模式。
3. 按文件名选择固件（GPT+UEFI 新卡选 `TB131ZH_8M.bin`，MBR/老卡选 `TB131ZH_DEF_8M.bin`），核对确认后输入 `Y`。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 甜点预设版默认 `C0/C1`、`PL1 Tau = 56s`、Core `-30 mV` / CLR `-20 mV` / SA `0 mV`（`_DEF` 版保持 `0 mV`）。进入 **`Intel 平台设置 → 超频设置`** 可按需微调。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认 `PL1 / PL2 = Auto`（`1.2x / 1.4x` 出厂熔丝 TDP）且 `PL1 Tau = 56s`（`_DEF` 保留 `1s`）。供电散热较弱或无直吹风道的主板，**严禁长时间单烤 FPU / AVX2 或关闭 SVID 通信**！调节电流限制 (TDC) 时切勿填 `2048`（上限 `2040` / 255A）。

### 第三步：按需开启 Win10/11 微码安全旁路与验证

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频是否已生效；仅当未生效时再运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路（切勿手动删除 `System32\mcupdate_GenuineIntel.dll`）。
2. 本版已内置原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | 先关 `大于 4G 地址解码` → 开 `CSM 兼容支持` → `存储` 改 `传统模式 (Legacy)`（`视频` 保持 `UEFI`）→ 保存重启；或直接改刷 **`TB131ZH_DEF_8M.bin`** |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`TB131ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**回退原厂底包**：运行 `一键刷写BIOS.bat` 按 `R` 恢复本机备份，或用编程器整片写回 [`原厂底包/REC_16M_X9H8A00X_20230224.bin`](原厂底包/REC_16M_X9H8A00X_20230224.bin)。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底与纯净 NVRAM 重建**：保留前 8MB IFD/ME (`9.1.30.1008`, `PCHSTRP0 = 0x0020D7A2`) 与原厂镜像逐字节一致；以原厂 `9221315B` 纯净 `StdDefaults` 重建 `FV[0]@0x800000`（`FFS State = 0xF8` + 尾 GUID `6fd29945...`），并将脏备份 `FV[1]@0x840000` 全部擦除为 `0xFF`，`UEFIExtract_win64.exe` 0 告警。
2. **移除 `Ser8989_DXETurboHack` + `A134C001 v5.5` + `A134S3Pei v5.5` + `PpmInitialize` 3 点补丁**：原地以等长 `PAD (0xF0)` 替换 `Ser8989_DXETurboHack` (`e7df4cfa` @ `0xB5F8A0`)；编译注入 `A134C001 v5.5`（`IntelSetup = 0x17A4`，`DIAG = Tb131A134Dg`，`OFF_PP0_CUR_EN = 0x15E6`，`OFF_PP0_CUR_LIM = 0x1385`）与 `FV[3]` 末尾 32 位 XIP `A134S3Pei v5.5`（`@0x699670`, `ImageBase = 0xFFE996C8`）；`PpmInitialize` (`3FFCAE95`, `sigB`, `15,008 B`) 应用 3 点防覆写补丁并保留外层 `112 B DXE_DEPEX`。
3. **微码 / `FIT` / `MPDT`**：底包已无 `0x306F2`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 `0x0406F1 (0x0B00002E)`，`MPDT` 位于 `ffs_end - 0x10` (`0xE99664`)，`FIT @ 0xD90000` 指针合法。
4. **同源移植原生 `PciBus` ReBAR**：基于 `TG-X99G581` `PciBus` (`3C1DE39F`) 重定位 `Setup` 缓冲长度 `0x6C → 0x5E` (`@0xE5D3`)，联动 `[rbx+3]` 与 `[rbx+4]` 至 `Setup[0x26]`（`Above 4G`），`[rbx+5]` → `0x27`，`[rbx+6]` → `0x28`，`[rdi]` 块 28 项偏移统一 `-0x0E`。
5. **显示 Mode 0 修复与品牌印记**：`GraphicsConsole` (`0x1FCC`) 与 `CsmVideo` (`0xADC`) Mode 0 均由 `640×480` 修正为 `800×600`；更新 `AMITSE` 顶底栏并注入 `SnowModBrandDxe v5.6`（`SnowMod-TB131-v5.6` / `01/01/2027`，完整保留 Type 2 原厂厂商/型号）。
6. **四重默认存储全同步与 `_DEF`**：同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 Layout B Setup 5/5 精确匹配及 `ndef DefaultId=0`）与 `Setup/Platform IFR`（注：`Setup[0x0A]` 本板 IFR 仅含 `0 = Suspend Disabled`，保持原厂 `0`）；`_DEF` 伴随版保留全部魔改功能与汉化字库，仅将默认设置恢复为干净原厂默认。
7. **双语汉化与 `SimSun 16px` 字库**：`Setup` (`526` 左/`119` 帮)、`Platform` (`4306` 左/`824` 帮)、`AMITSE` (`161` 词条)，`895` 字形（103 半角 + 792 宽字形），0 缺字、0 黑名单、格式符 100% 保留。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99-Turbo-V1.31/
├─ TB131ZH_8M.bin                        # 8MB BIOS 区镜像（甜点预设版，Windows -bios 首选）
├─ TB131ZH_DEF_8M.bin                    # 兼容默认版 8MB BIOS 区（MBR / 老显卡兼容）
├─ TB131ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ TB131ZH_DEF.ROM                       # 兼容默认版 16MB 完整镜像（编程器救砖/整片写）
├─ 一键刷写BIOS.bat                      # SnowMod v6.5
├─ board.json                            # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat        # DOS：16MB 整片刷写脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # 中英文说明文档
└─ 原厂底包/
   └─ REC_16M_X9H8A00X_20230224.bin      # 原厂/社区备份 16MB 底包（X99H8816，2023-02-24）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TB131ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（甜点预设版，Windows `-bios` 首选） | `dd74d01d3fbd38e5e789250b0d46fe1a` | `3eb5a328630ab96eacc1d27b28afd1d6421d7b67cf38691a7f1776b33cf2461b` |
| **`TB131ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（MBR / 老显卡兼容） | `2ef42f359d78c051a53d2eb2d8b6729d` | `1915444a1c639c91832645f90c7e6e5f8eda0a045a4109ea30c31d8e863e1aa3` |
| **`TB131ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB 与原厂逐字节一致） | `db8c4b43dd57d77356831b2a29099bcc` | `43eb9c204e82ef6e88c2852a7d70d6a11baaad565da4ab61c49fd7e44ef2dc3c` |
| **`TB131ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（干净原厂默认设置） | `89b11f195a80aaf30ddcf8aaaf3f3e3a` | `e4b9f58790ad1e5cded83344ab9db30e7ccb127522e1e11b507583446d3d8c83` |
| [`原厂底包/REC_16M_X9H8A00X_20230224.bin`](原厂底包/REC_16M_X9H8A00X_20230224.bin) | `16,777,216` | 社区备份 16MB 底包（`X99H8816`，`2023-02-24`） | `3706d71a15686b4ed11af948d8def5da` | `49f76396bee11ed44dd217aeab808ea1b43b5c7f0440267e93a398600a8d3a93` |

</details>
