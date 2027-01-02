# 昂迅 X99-P8D3 V2.2（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `P8D3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `P8D3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `P8D3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `P8D3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `P8D3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `P8D3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：昂迅 X99-P8D3 V2.2（单路 LGA2011-3，16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（仅确认点亮）<br>
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip)

基于昂迅 **X99-P8D3 V2.2** 原厂 16 MB 固件 [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin)（`12/30/2025`）深度定制，完整保留原厂 IFD/ME、Type 2 主板标识与硬件驱动，提供中英对照与批注菜单、E5 v3 全动态鸡血、三路独立负压、PCU CSR RAPL 同步及原生 ReBAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `919` 字形 `SimSun 16px` 点阵字库，经校验 0 缺字、0 空白点阵、0 术语黑名单命中。
- **E5 v3 全核鸡血 + IA/CLR/SA 三路负压 + 功耗墙解耦**：内置 `A134C001` v5.6 全动态引擎，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并同步 PCU CSR 与 `PpmInitialize` 解耦（默认兜底 `205W/230W`，上限 `300W/350W`）；插 E5 v4 自动保留调压并跳过倍频解锁。
- **原厂原生 Resizable BAR**：原厂 `PciBus` 已原生支持 ReBAR 并完成重定位适配，默认启用 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`，无需运行 `ReBarState.exe` 与 `ReBarDxe`。
- **开箱即用稳定性调优**：甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。，封装 C 状态默认设为 `C2` 并关闭 `C3/C6` 防止低负载掉压冻屏，同时解锁隐藏超频菜单（原厂已开放内存时序）；另附兼容默认版镜像兼容无 GOP 老显卡。
- **Win10/11 微码安全旁路**：配套 `微码开关工具.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与测试状态**：请务必确认主板为 **昂迅 ANGXUN X99-P8D3 V2.2（单路 LGA2011-3，16 MB SPI Flash）** 后再刷写。本版本已完成全部容器校验、点阵校验与反汇编审计。QQ 群友反馈 X99-P8D3 刷后正常点亮，未注明 PCB 版本、所刷镜像或硬件配置。全核睿频、ReBAR 和稳定性仍待验证。刷前请核对 `XP8D3005` 并备份原 BIOS。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示二选一——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点预设版**（`P8D3ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 兼容默认版**（`P8D3ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`一键刷写BIOS.bat`**（自动硬件预检、备份原片至 `本机本机备份/<run>-BIOS备份.bin`、写入后执行 `fc /b` 回读校验），不动原厂 IFD/ME 与网卡 MAC，风险更低。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-P8D3` 文件夹放到**纯英文短路径**下（例如 `D:\P8D3\`）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后重启并清一次 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频总开关、原生 Resizable BAR（`Above 4G`）、纯 UEFI、`C2` 封装限制均已甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步烤机（有效范围 `5–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 避免缓存降压过深报 WHEA（有效范围 `5–110 mV`，`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选 `[-]`**！填 `[+]` 无效（驱动只处理负压，正压会被直接忽略）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第 3 步：按需开启 按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认全核睿频、三路负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`P8D3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`P8D3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`P8D3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 兼容默认版**（`P8D3ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点预设版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
- **Q：怎么回退到刷机前或官方原厂底包？**
使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
  - **回退到官方原厂底包**：将 [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) 复制到套件根目录并执行 `fptw64.exe -f XP8D3005.bin`。
  - **还原 Win10/11 原版 Intel 微码**：再次运行 **`微码开关工具.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅 **X99-P8D3 V2.2** 原厂 16 MB 固件 [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin)（`$FID = XP8D3005`，BIOS 版本 `5.11` / 日期 `12/30/2025`，SMBIOS Type 2 保留原厂 `INTEL / X99-P8D3`）深度定制，已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计。

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**：
   - `P8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`INTEL / X99-P8D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-XP8D3-005`）与 Type 2 Version。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**：
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **919 字形**（103 半角 + 816 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5.6 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**：
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5.6 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压，带 `RUN_BUSY` 轮询与 `DL == 0` 校验）；
   - `MSR 0x610` 采用 `IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位`（禁设 `bit 63` Lock），并同步 RMW 写入 Uncore PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），同时对 `PpmInitialize (3FFCAE95)` 实施 3 处字节补丁解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 阶段 `0x0A0040EC[31]` 无条件锁死（注：零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片内部 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**：
   - 解除 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；本板原厂已直接开放 `Memory Timings & Voltage Override (0x0081)`，保持原生可达（`$SPF` 仅同步 16 项默认值，无需指针平移）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**：
   - 从 `17088572` 微码区移除 `0x000306F2`，保留 `0x000306F1`、`0x000406F0` 与 **Broadwell-EP E5 v4 `0x000406F1 rev 0x0B000038`**（2019-06-18），同步维护 `FIT` 与 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**：
   - 原厂 `PciBus (3C1DE39F)` 已原生支持 PCIe ExtCap `0x15` 并重定位至本板 `Setup (0x7E)` / `IntelSetup (0x17CB)`，无需移植或 `ReBarDxe`；已四重默认开启 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**：
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。
8. **兼容默认版（`P8D3ZH_DEF_8M.bin` / `P8D3ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/三路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`原厂底包/` 文件夹说明**：本目录 [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Angxun-X99-P8D3/
├─ P8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ P8D3ZH_DEF_8M.bin                    # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ P8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ P8D3ZH_DEF.ROM                       # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat            # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ 原厂底包/
   └─ XP8D3005.bin                      # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`P8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `66c6275014b49ef5ec58f61c919e8ee5` | `1c320e9fae3f87b0e8452c557b592294332fd83a696204eeaef8f688548ec190` |
| **`P8D3ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `23b12b13f0904fb18572713109f66dc8` | `1043f45541f701f2ce3637e2c136718d6e3c2ad294f07ee94041ca1a57061f19` |
| **`P8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `afcf512aa1c9f5dd524b4ee4df658ee6` | `235bfc3abee63441a58349140063f2413bbe14e7e083b77586cd6b7cd1e626f3` |
| **`P8D3ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `5a226a467415b80b05e1f31d213e0831` | `1ee0d635d07452008d2a519a750e3246ba4bec571980afd7c76de7d9072e313d` |
| [`原厂底包/XP8D3005.bin`](原厂底包/XP8D3005.bin) | `16,777,216` | 原厂 16MB 底包 | `f666507631f119714137c350bc4424aa` | `7c9a455b1d6bfa08dc1916165cc41c512c2bf8dc9ad144f584f3bdf751fe978f` |

</details>
