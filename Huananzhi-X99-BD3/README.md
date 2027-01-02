# 华南金牌 X99-BD3 V1.35（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `BD3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `BD3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `BD3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `BD3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `BD3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `BD3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：HUANANZHI X99-BD3 V1.35（单路 LGA2011-3，16 MB SPI Flash）  
> **验证状态**：✅ 社区已实测（GitHub 玩家 [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) 实测打卡：2666v3 + DDR3 1600 16GB×4 + GTX 1080，Win10 专业版 UEFI，甜点预设版点亮，全核 3.5 GHz，IA -70 mV / CLR -20 mV / SA 0 mV；GPU-Z Resizable BAR 未开启，GTX 1080 属显卡自身不支持）  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-BD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip)

基于华南金牌 **X99-BD3 V1.35** 原厂 16 MB 固件 [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin)（`$FID = X9BD3011`，2023-11-18）深度定制。集成了 **SnowMod v5** 动态 E5 v3 鸡血与 IA/CLR/SA 三路负压、功耗墙 PCU CSR 同步、隐藏超频菜单解锁、原厂原生 Resizable BAR 开箱启用以及中英对照与批注菜单。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血 + E5 v4 直插兼容**：精准清理 `0x306F2` 微码并保留 E5 v4 微码与 `MPDT`，支持菜单自由限频，动态放宽功耗墙并解除 `PpmInitialize` 覆写锁死，插 E5 v4 自动跳过倍频解锁。
- **三路独立负压调节（SnowMod v5）**：支持核心（IA）、环形总线（CLR）与非核心/系统代理（SA）三路独立负压降压（`5–110 mV`，`5 mV` 步进），甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）且**`偏移符号` 已默认设为 `[-]`**；同时解锁隐藏超频菜单（原厂已开放内存时序调节）。
- **原厂原生 Resizable BAR 开箱启用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎，默认开启 `Above 4G` 与 `Re-Size BAR`、关闭 CSM，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字，并保留原厂 SMBIOS 机型识别。
- **Win10/11 微码安全旁路**：附带 `微码开关工具.bat`，微软官方签名替换方案规避 Win10/11 删微码蓝屏修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与社区实测提醒**：本固件仅限 **HUANANZHI X99-BD3 V1.35**（单路 LGA2011-3，16 MB SPI Flash）使用。当前已获 **✅ 社区已实测**，虽已完成全部底层校验与反汇编审计，仍请核对主板型号并做好原片备份。
> 2. **刷写时请在 `[1]` 甜点预设版 与 `[2]` 兼容默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点预设版**（`BD3ZH_8M.bin` / `BD3ZH.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C0/C1 封装限制（关 C3/C6）、纯 UEFI（关 CSM）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 兼容默认版**（`BD3ZH_DEF_8M.bin` / `BD3ZH_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐仅刷 8MB）**：将 `Huananzhi-X99-BD3` 放到**纯英文短路径**（例如 `D:\BD3\`），右键 [`一键刷写BIOS.bat`](一键刷写BIOS.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点预设版）或 `[2]`（兼容默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 为 `本机本机备份/<run>-BIOS备份.bin` 后写入 `BD3ZH_8M.bin`（或 `_DEF_8M.bin`）并执行 `fc /b` 回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节参数

1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 Resizable BAR（`Above 4G` + `Re-Size BAR`）、纯 UEFI 与 C0/C1 封装限制均已甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。如需调压降温和限频，请进入 **`Intel 平台设置 → 超频设置`** 参考下表：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必确认符号：`偏移符号` 必须为 `[-]`（负压降压）！**  
> 本版 SnowMod v5 支持 `5–110 mV`（`5 mV` 步进），禁止 `[+]` 正压超压；若 `偏移符号` 选为 `[+]` 将被直接跳过不生效。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Win10/11 微码安全旁路

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，重启系统后用 GPU-Z 与 HWiNFO 验证即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`BD3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`BD3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`BD3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点预设版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧亮机卡，请在刷写脚本中选择 `[2]` 兼容默认版（`BD3ZH_DEF_8M.bin`），或更换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `Above 4G` 和 `Re-Size BAR` 是否均已启用、且 `CSM` 为关闭（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 模式启动，以及显卡硬件和驱动是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动生成的 8MB 备份：
  ```bat
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  ```
- **回退到官方原厂底包**：将本目录下的原厂 16MB 镜像 [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin) 复制到当前目录并执行：
  ```bat
  fptw64.exe -f X9BD3011.bin
  ```
- **还原 Windows 原版微码**：运行 [`微码开关工具.bat`](微码开关工具.bat) 并按 `R` 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌 **X99-BD3 V1.35** 原厂 16 MB 固件 [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin)（`$FID = X9BD3011`，BIOS 版本 `5.11` / 日期 `11/18/2023`，SMBIOS Type 2 保留原厂 `HUANANZHI / X99-BD3`）深度定制（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计）：

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `BD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`HUANANZHI / X99-BD3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-X99BD3-135`）与 Type 2 Version（`V1.35 / SnowMod-135`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **915 字形**（103 半角 + 812 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5.6 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5.6 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压）；
   - `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（禁设 `bit 63` Lock），并同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），同时对 `PpmInitialize (3FFCAE95)` 打 3 处补丁解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的芯片长时功耗仍受 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解除 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；本板原厂已开放 `Memory Timings & Voltage Override (0x0081)`，保持原生可达（`$SPF` 仅同步 18 项默认值，无需指针平移）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 移除 `0x000306F2`，保留 `0x000306F1 (0x80000013)`、`0x000406F0 (0x00000014)` 与 **E5 v4 `0x000406F1 rev 0x0B000038`**（2019-06-18），同步维护 `FIT` 与 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 保留原厂已具备 ExtCap `0x15` 的原生 `PciBus (3C1DE39F)`（零改动），已默认开启 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`原厂底包/` 文件夹说明**：本目录 [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Huananzhi-X99-BD3/
├─ BD3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ BD3ZH_DEF_8M.bin                    # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ BD3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ BD3ZH_DEF.ROM                       # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat      # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat           # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ 原厂底包/
   └─ X9BD3011.bin                     # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`BD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `71496f87d8272ab213390a6b2e0a9f5d` | `0dd5fe11a7c8a1d4d6c162da0d0041d8a46f90d2c40f26acae8e8f60f2086e03` |
| **`BD3ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `78f05d5e59b486aadcd0a8071dc99245` | `60687eced2f11eb3b15548278cda883c2dc0e404cf741d0c5b6805cef5496598` |
| **`BD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `2e88186223f57ea2004bf0a8aed5973e` | `9fc72f166a6b4569d232b292155f7aa2351ed4e1f2938d9e5d6f25d3e7de412f` |
| **`BD3ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `1704279d7b5eda8e5e32f926519a1667` | `35ce3074e19c28dc5eedb79656b8fc607769fdd2100260058bd14a16375b95a9` |
| [`原厂底包/X9BD3011.bin`](原厂底包/X9BD3011.bin) | `16,777,216` | 原厂 16MB 底包 | `87167ba6dc10efe86b1a1849b73b8109` | `8b652b6a9a7bc23b8cfbd6473472b52a1a107554aea4216c45a30aba1f7731c9` |

</details>
