# PASN GAMER I9T V1.3 GUI（`$FID = X99104`，SnowMod-X99BIOS v5.6 定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `I9TGUIZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `I9TGUIZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `I9TGUIZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `I9TGUIZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `I9TGUIZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `I9TGUIZH_8M.bin` | 关 CSM、开 4G、OpROM 纯 UEFI、鸡血与功耗墙甜点预设（`-30/-20 mV`、`56s`、`C0/C1`、`OC Lock=Disable`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：PASN GAMER I9T V1.3 GUI 单路（LGA2011-3 DDR4，MSI Click BIOS II GUI 基底，非 C612 8 系南桥 `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`，`NCT6792D`，`$FID = X99104`，`2018-10-11`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3-GUI/PASN-X99-I9T-V1.3-GUI-flash-kit.zip) ｜ [English](README_EN.md)

基于原厂底包 [`原厂底包/PASNX99I9T_V1.3_GUI.rom`](原厂底包/PASNX99I9T_V1.3_GUI.rom)（`PASNX99I9T V1.3_GUI.rom`，`$FID = X99104`，`2018-10-11`，SMBIOS Type 2 `PASN / GAMER I9T / 1.3`，MD5 `FE8A8CB1790D37C477C2A2D9D9793E37`）深度定制，完整保留原厂前 8 MB IFD/ME（`ME 9.1.40.1000`）、原厂静态 SMBIOS/DMI (`DAF4BF89`)、原厂 `PciBus`、原厂 `OemLogo`/`MyOemLogo1`/JPEG `Logo.bmp` 与 `NCT6792D` 支持；集成 **`A134C001 v5.6`** 单路全动态鸡血、`A134S3Pei v5.6` S3 唤醒保活、`PpmInitialize` 3 点防覆写补丁、**`ReBarDxe` + `ReBarState.exe`**、隐藏菜单与 `Form 0x0081` 内存时序解锁、纯净 NVRAM 重建与四重默认同步、`SimSun 16px` 双语界面与 `SnowModBrandDxe` 品牌印记。

---

## ✨ 刷完能带来什么？

- **单路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦（SnowMod v5.6）**：
  - 精准移除 `FV[3]` 微码区 `0x000306F2 (rev=0x3B)`，将 `0x0406F0 (0x14)` 前移对齐，保留 `0x0306F1 (0x14)` / `0x0406F0 (0x14)` / `0x0406F1 (0x0B000025)`，`MPDT` 严格锁定在 `ffs_end - 0x10`（`0xF2D200`），同步清理 `FIT[5]`（`FIT @ 0xDF0000`，物理地址 `0xFFDF0000`，保留 `Type 0x02/0x07/0x08/0x0A`）；`FV[2]` 空微码 FFS 保持原样不动；
  - 注入 **`A134C001 v5.6`**（`IntelSetup = 0x17CB`，诊断变量 `I9tA134Dig`，含 `SmPerfSnap` / `SmOcSnap` 快照与不锁倍频 `ocBins == 7` 支持）及 32 位 XIP **`A134S3Pei v5.6`**（`FV[3] @ 0xF2D210`，`base=0xFFF2D268`）；
  - 对原厂 `PpmInitialize`（`15,168 B`）按唯一特征码应用 3 点防覆写补丁（`0x306F` / `0x3336` / `0x2007`）并重算 PE CheckSum；已反汇编确认原厂 `MsiOc*` 驱动与 `A134C001` 无写冲突。
- **Resizable BAR（`ReBarDxe` + `ReBarState.exe`）**：
  - 反汇编确认原厂 `PciBus`（`67,232 B`）`PCI_COMMON_SETUP_DATA` 仅 5 字节（`Setup[0x25C]` = `Above 4G`、`Setup[0x25D]` = `SR-IOV`），无原生 ReBAR 且 `Setup` 为 MSI 专属 `0x3B6`（950 B）布局，因此**逐字节保留原厂 `PciBus`** 并注入 **`ReBarDxe` (`A8EE1777`)**，附带 **`ReBarState.exe`**。
- **隐藏菜单与 `Form 0x0081` 内存时序解锁 + 纯净 NVRAM & 四重默认同步**：
  - 解锁 `0x03F0`（`OverClocking Feature`，`UINT64(1) -> 0`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）、`0x0381`（`XE Ratio Limit`）与 **`0x03A3`（`PP0_CURT_CFG_CTRL_MSR` 电流墙）**；
  - 在 `Platform` `Form 0x0004` 插入 **`Form 0x0081`（`Memory Timings & Voltage Override`）** 入口（`QID=0x3852`），`$SPF` 同步平移 `2,104` 条指针、`IfrInfo 206968 -> 206983`、`PageParentID 0x71 -> 0xE1` 并补入 64B `CONTROL_INFO`；
  - 清理原厂 `FV[0]` 残留的前机主 `MsiOc*` / `Setup` / `IntelSetup` 脏链表并擦除 `FV[1]`，完成 **4 重默认存储同步**（甜点预设版默认：`Above 4G @ 0x25C = 1`、`CSM @ 0x286 = 0`、`Storage/Video/Other PCI OpROM @ 0x28C..0x28E = 1 (UEFI)`、`Boot mode select @ 0x32F = 1 (UEFI)`、`Overclocking Lock @ 0x13DC = 1 (Disable)`、`Core -30 mV / CLR -20 mV / SA 0 mV`、`PL1 Ovrd=1 / Auto 1.2x/1.4x TDP / Tau=56s`、`Package C-State=C0/C1`、`C3/C6=0`、`MemTest=0`、`Command Timing=Auto`；原厂 `ACPI Sleep State @ 0x29` 已为 `S3 (2)`）；`_DEF` 伴随版仅重建纯净 NVRAM，四重默认保持原厂。
- **双语专业汉化与 `SnowMod-X99BIOS` 品牌印记**：
  - 嵌入 `SimSun 16px` 点阵字库（**`966` 字形**，`103` 窄 + `863` 宽），**0 缺字**、术语黑名单 **0** 命中、`UEFIExtract` **0 告警**；修复并校验全部 `FFS_ATTRIB_CHECKSUM` 模块数据校验和；
  - `AMITSE` 顶底栏更新（严格限定 `.rsrc` 之前）+ `SnowModBrandDxe`（`SnowMod-I9TGUI-v5.6`，保留 Type 2 原厂 `PASN / GAMER I9T`）；完整保留原厂 MSI Click BIOS II `OemLogo` / `MyOemLogo1` / JPEG `Logo.bmp`。

---

## ⚠️ 刷前必看（5 条红线）

> [!CAUTION]
> 1. **同主板双界面固件说明（切换后必清 CMOS）**：本版为 **PASN X99-I9T V1.3 同主板的 GUI 图形化界面版本**（`$FID = X99104`，`2018-10-11`，MSI Click BIOS II GUI，DDR4，`NCT6792D`，桌面 8 系桥 `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`，16 MB SPI Flash）；同主板另提供普通传统文字界面版本 [`PASN-X99-I9T-V1.3`](../PASN-X99-I9T-V1.3/)（`$FID = X9I9T006`，`2018-01-26`），两者可按偏好选用。**普通版与 GUI 版互相切换后务必断电清 CMOS**（`Setup` 结构不同：`0x3B6` vs `0x12F`），严禁与其他品牌/型号 X99 主板混刷！
> 2. **选对版本**：现代 GPT/UEFI + GOP 显卡选 **`I9TGUIZH_8M.bin`**（甜点预设版）；**MBR 系统盘、老显卡、矿卡或不确定兼容性务必选 `I9TGUIZH_DEF_8M.bin`**（保持原厂 CSM 开启、Above 4G 关闭、`0 mV`）。
> 3. **开启 Resizable BAR 步骤**：本板使用 `ReBarDxe`，甜点预设版刷完清 CMOS 后，请在纯 UEFI + GPT 的 Windows 下以管理员身份运行目录内 **`ReBarState.exe`**，输入 **`32`** 回车并重启即可。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。
> 5. **⚡ v5.6 供电与散热安全警告**：甜点预设版默认开启 `PL1 Ovrd = Enabled`、`PL1/PL2 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 mV / CLR -20 mV / SA 0 mV`、`C0/C1`；**`_DEF` 伴随版保留原厂 `IntelSetup` 默认值**（`0 mV`；但本板原厂 `OFF_PL1_EN (0x13B7) = 1`、`PL1_VAL = 0`、`Tau = 0`，因此 `v5.6` 驱动仍会按 `1.2x/1.4x TDP` 处理，且不主动改写 `Tau`，实际 `Tau` 取决于硬件/固件默认而非固定 `1s`）。供电散热较弱或 MOS 管老化的主板建议手动关闭 `PL1 Ovrd` 或限制功耗墙。

---

## ❓ 常见问题速查

| 现象 | 原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完甜点预设版每次重启都自动进 BIOS | 原系统盘为 **MBR 分区（Legacy 引导）** | 改刷 `I9TGUIZH_DEF_8M.bin`；或临时禁用 `Above 4G`、启用 `CSM`（保持 `视频 = UEFI` 防乱码）并将 `存储` 改为 `传统模式` |
| `R9 390` 等老卡进系统变 `640×480` / 基本显示适配器 | 老卡不支持 `Above 4G` / ReBAR | 改刷 `I9TGUIZH_DEF_8M.bin`，或在 BIOS 中关闭 `Above 4G Decoding` 并重装显卡驱动 |
| 刷完甜点预设版黑屏无画面 | 无 UEFI GOP 显卡或显示器 DP 握手异常 | 断电清 CMOS；无 GOP 老卡请使用编程器刷写 `I9TGUIZH_DEF.ROM` 或写回原机备份 |
| 进系统正常但进 BIOS 中文变乱码 | 在 `CSM = 启用` + `视频 = Legacy` 下开启了 `Above 4G` | 断电清 CMOS 恢复；如需开启 4G，先改 `视频 = UEFI` → 保存重启 → 关 `CSM` → 再开 `Above 4G` |

---

## 🚀 三步刷写与上手

1. **一键刷入**：解压到纯英文短路径（如 `C:\I9TGUI\`），管理员运行 **`一键刷写BIOS.bat`**，按文件名选择 `I9TGUIZH_8M.bin` 或 `I9TGUIZH_DEF_8M.bin`，确认型号后输入 `Y`；脚本先备份至 `本机备份/` 再写入并回读校验。（Windows 默认仅写后 8 MB BIOS 区，完整 16 MB `.ROM` 仅供编程器恢复或 DOS `X_DOS.bat` 使用。）
2. **清 CMOS & 调降压**：刷完断电清 CMOS（或进 BIOS 按 `F3` 加载优化默认、`F4` 保存重启）。在 **`Intel 平台设置 → 超频设置`** 中按需调整 `Core / CLR / SA` 负压（**`偏移符号` 必须保持 `[-]`**）。
3. **开启 ReBAR & 可选 Win10/11 微码开关**：
   - 如使用 E5 v3 且 CPU-Z/HWiNFO 显示全核鸡血未生效，再管理员运行 `微码开关工具.bat` 按 `Y` 旁路系统微码并重启（已生效无需运行；随时可按 `R` 无损还原；E5 v4 可跳过）。
   - 甜点预设版（纯 UEFI + GPT）管理员运行 `ReBarState.exe`，输入 `32` 回车后重启即可在 GPU-Z 中看到 `Resizable BAR = Enabled`。

---

## 文件与哈希清单

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`I9TGUIZH_8M.bin`** | `8,388,608` | 甜点预设版 8 MB 纯 BIOS 区（Windows `-bios` 首选） | `8B8F6D98C9E85710E921BF3B07CBD33A` | `1D17DD059B7DD5CEBA62A166832942180A7AE9DF640F921FB506A06B36380D03` |
| **`I9TGUIZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8 MB 纯 BIOS 区（老显卡 / MBR 兼容） | `0BE99B28770AAB7F58A743A3DD649143` | `3C400699CAF6C8B676BC2740B80C5FBD7D2BE55F164B39F5D88D227110E55593` |
| **`I9TGUIZH.ROM`** | `16,777,216` | 甜点预设版 16 MB 完整镜像（含原厂前 8 MB IFD/ME） | `2847FF6CCFE8542FE6F90B631FC781EC` | `7F7B2151FEC76421286CA1E260EF7789EC85E7A23C04C5C019DF48F12C0EF829` |
| **`I9TGUIZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16 MB 完整镜像（含原厂前 8 MB IFD/ME） | `E1EF5B4FBEDF2BE9819445674801D346` | `F6BF70F928266798B15F923C57AD115BEC588DF29FA49C5501E3085377C2CFAE` |
| [`原厂底包/PASNX99I9T_V1.3_GUI.rom`](原厂底包/PASNX99I9T_V1.3_GUI.rom) | `16,777,216` | 原厂 16 MB 底包（`$FID = X99104`，`2018-10-11`） | `FE8A8CB1790D37C477C2A2D9D9793E37` | `383AE89F931AD1125353223B74C9671F4E240F88703C42210B49B1E2B3BAFE49` |
