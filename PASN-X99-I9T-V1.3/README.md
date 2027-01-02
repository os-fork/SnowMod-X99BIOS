# PASN X99-I9T V1.3 单路（SnowMod-X99BIOS v5.6 定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `I9TV13ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `I9TV13ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `I9TV13ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `I9TV13ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `I9TV13ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `I9TV13ZH_8M.bin` | 关 CSM、开 4G、OpROM 纯 UEFI、鸡血与功耗墙甜点预设（`-30/-20 mV`、`56s`、`C0/C1`、`OC Lock=Disable`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：PASN I9T V1.3 单路（LGA2011-3，桌面 8 系南桥 `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`，PEI 驱动 `NCT6792D` / 原厂监控页标签 `NCT5532D`，`$FID = X9I9T006`，`2018-01-26`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/PASN-I9T-V1.3/PASN-X99-I9T-V1.3-flash-kit.zip) ｜ [English](README_EN.md)

基于原厂底包 [`原厂底包/PASN_I9T_V1.3.rom`](原厂底包/PASN_I9T_V1.3.rom)（`PASN I9T V1.3.rom`，`$FID = X9I9T006`，`2018-01-26`，SMBIOS Type 2 `Default string / I9T`，MD5 `3e169baad76c48bc0b0d9e2dc83a6035`）深度定制，完整保留原厂前 8 MB IFD/ME（`ME 9.1.40.1000`）、原厂 SMBIOS 硬件标识与 `NCT6792D` 支持；集成 **`A134C001 v5.6`** 单路全动态鸡血、`A134S3Pei v5.6` S3 唤醒保活、`PpmInitialize` 3 点防覆写补丁、**`ReBarDxe` + `ReBarState.exe`**、隐藏菜单与 `Form 0x0081` 内存时序解锁、四重默认同步、`SimSun 16px` 双语界面与 `SnowModBrandDxe` / `SnowModGopLogoDxe` 品牌印记。

---

## ✨ 刷完能带来什么？

- **单路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦（SnowMod v5.6）**：
  - 精准移除 `FV[3]` 微码区 `0x000306F2 (rev=0x3B)`，保留 `0x0406F1 (0x0B000025)` / `0x0406F0 (0x14)` / `0x0306F1 (0x14)`，`MPDT` 严格锁定在 `ffs_end - 0x10` 并同步 `FIT @ 0xFFD90000`；
  - 注入 **`A134C001 v5.6`**（`IntelSetup = 0x17CB`，诊断变量 `PasnI9tA134Dig`，含 `SmPerfSnap` / `SmOcSnap` 快照与不锁倍频 `ocBins == 7` 支持）及 32 位 XIP **`A134S3Pei v5.6`**（`FV[2] @ 0x6AF640`，`base=0xFFEAF698`）；
  - 对原厂 `PpmInitialize`（`15,168 B`）按唯一特征码应用 3 点防覆写补丁（`0x3067` / `0x332E` / `0x1FFF`）并重算 PE CheckSum；单路主板不含 `*MpAll`。
- **Resizable BAR（`ReBarDxe` + `ReBarState.exe`）**：
  - 反汇编确认原厂 `PciBus`（`68,608 B`）的 `Setup` 缓冲为 `0x12F` 字节并读取 `0x80–0x98`（`disp32` 编码）策略字段，与同代 `disp8` 原生 ReBAR `PciBus` 不兼容，因此**逐字节保留原厂 `PciBus`** 并注入已验证的 **`ReBarDxe` (`A8EE1777`)**，附带 **`ReBarState.exe`**。
- **隐藏菜单与 `Form 0x0081` 内存时序解锁 + 四重默认同步**：
  - 解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）、`0x0381`（`XE Ratio Limit`）与 **`0x03A3`（`PP0_CURT_CFG_CTRL_MSR` 电流墙）**；
  - 针对原厂 `Platform.efi` `.rsrc` 仅余 8 B 的限制，安全扩容 `.rsrc` `+0x20` 字节（同步平移 `.reloc`、`DataDirectory[5]`、`SizeOfImage`）并在 `Form 0x0004` 插入 **`Form 0x0081`（`Memory Timings & Voltage Override`）** 入口（`QID=0x2852`，`$SPF` 平移 `2,111` 条指针、`IfrInfo 206930 -> 206945`、`PageParentID 0x37 -> 0xA7`）；
  - 清理底包脏 NVAR（`FV[0]` 尾部与备份 `FV[1]`），完成 **4 重默认存储同步**（甜点预设版默认：`Above 4G @ 0x77 = 1`、`CSM @ 0xA1 = 0`、`Boot option filter @ 0xA5 = 2 (UEFI only)`、`Storage/Video/Other PCI @ 0xA7..0xA9 = 1 (UEFI)`、`Overclocking Lock @ 0x13DC = 1 (Disable)`、`Core -30 mV / CLR -20 mV / SA 0 mV`、`PL1 Ovrd=1 / Auto 1.2x/1.4x TDP / Tau=56s`、`Package C-State=C0/C1`、`C3/C6=0`、`PCH DMI ASPM=0`、`L1 Substates=0`、`MemTest=0`、`Command Timing=Auto`；原厂 `ACPI Sleep State @ 0x2A` 已为 `S3 (2)`）。
- **双语专业汉化与 `SnowMod-X99BIOS` 三层品牌印记**：
  - 嵌入 `SimSun 16px` 点阵字库（**`917` 字形**，`103` 窄 + `814` 宽），**0 缺字**、术语黑名单 **0** 命中、含 `Above 4G` 防乱码警示（注：原厂 `Setup` 监控页标题硬编码为 `NCT5532D HW Monitor`，而 PEI 初始化驱动为 `NCT6792DPeiInit`，原样据实翻译）；
  - `AMITSE` 顶底栏更新、`SnowModBrandDxe`（`SnowMod-I9TV13-v5.6`，保留原厂 Type 2 `Default string / I9T`）与 `SnowModGopLogoDxe`（`5A90D302-99B1-4C53-A100-536E6F77474F`，等长 `PAD` 替换原厂 `7BB28B99` Logo）。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **同主板双界面固件说明（切换后必清 CMOS）**：本版为 **PASN X99-I9T V1.3 同主板的普通传统文字界面版本**（`$FID = X9I9T006`，`2018-01-26`，桌面 8 系桥 `ME 9.1.40.1000` / `PCHSTRP0=0x0020D783`，`NCT6792D`，16 MB SPI Flash）；同主板另提供 GUI 图形化界面版本 [`PASN-X99-I9T-V1.3-GUI`](../PASN-X99-I9T-V1.3-GUI/)（`$FID = X99104`，`2018-10-11`，MSI Click BIOS II GUI），两者可按偏好选用。**普通版与 GUI 版互相切换后务必断电清 CMOS**，严禁与其他品牌/型号 X99 主板混刷！原厂 SMBIOS 为通用 `Default string / I9T`，请优先用 `一键刷写BIOS.bat` 备份原机固件；如刷后卡码/黑屏请用编程器整片写回 16 MB 原机备份。
> 2. **选对版本**：现代 GPT/UEFI + GOP 显卡选 **`I9TV13ZH_8M.bin`**（甜点预设版）；**MBR 系统盘、老显卡、矿卡或不确定兼容性务必选 `I9TV13ZH_DEF_8M.bin`**（保持原厂 CSM 开启、Above 4G 关闭、`0 mV`）。
> 3. **开启 Resizable BAR 步骤**：本板使用 `ReBarDxe`，甜点预设版刷完清 CMOS 后，请在纯 UEFI + GPT 的 Windows 下以管理员身份运行目录内 **`ReBarState.exe`**，输入 **`32`** 回车并重启即可。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。
> 5. **⚡ v5.6 供电与散热安全警告**：甜点预设版默认开启 `PL1 Ovrd = Enabled`、`PL1/PL2 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 mV / CLR -20 mV / SA 0 mV`、`C0/C1`；**`_DEF` 伴随版保留原厂 `IntelSetup` 默认值**（`0 mV`、`Tau = 1s`；本板原厂 `OFF_PL1_EN (0x13B7) = 1`、`PL1_VAL = 0`，因此 `v5.6` 驱动仍会按 `1.2x/1.4x TDP` 处理）。供电散热较弱或 MOS 管老化的主板建议手动关闭 `PL1 Ovrd` 或限制功耗墙，切勿盲目拉高功耗墙长期烤机。

---

## 🚀 三步刷写与上手

1. **一键刷入**：解压到纯英文短路径（如 `C:\I9TV13\`），管理员运行 **`一键刷写BIOS.bat`**，按文件名选择 `I9TV13ZH_8M.bin` 或 `I9TV13ZH_DEF_8M.bin`，确认型号后输入 `Y`；脚本先备份至 `本机备份/` 再写入并回读校验。（Windows 默认仅写后 8 MB BIOS 区，完整 16 MB `.ROM` 仅供编程器恢复或 DOS `X_DOS.bat` 使用。）
2. **清 CMOS & 调降压**：刷完断电清 CMOS（或进 BIOS 按 `F3` 加载优化默认、`F4` 保存重启）。在 **`Intel 平台设置 → 超频设置`** 中按需调整 `Core / CLR / SA` 负压（**`偏移符号` 必须保持 `[-]`**）。
3. **开启 ReBAR & 可选 Win10/11 微码开关**：
   - 如使用 E5 v3 且 CPU-Z/HWiNFO 显示全核鸡血未生效，再管理员运行 `微码开关工具.bat` 按 `Y` 旁路系统微码并重启（已生效无需运行；随时可按 `R` 无损还原；E5 v4 可跳过）。
   - 甜点预设版（纯 UEFI + GPT）管理员运行 `ReBarState.exe`，输入 `32` 回车后重启即可在 GPU-Z 中看到 `Resizable BAR = Enabled`。

---

## 文件与哈希清单

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`I9TV13ZH_8M.bin`** | `8,388,608` | 甜点预设版 8 MB 纯 BIOS 区（Windows `-bios` 首选） | `CED14090D2A712C562AFC11DC7B10BED` | `000818FF8B1B0304F2429F291F0F5D3DBB570314722E7E10BA0A9AF75AE40498` |
| **`I9TV13ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8 MB 纯 BIOS 区（老显卡 / MBR 兼容） | `E57F8554571F4B4C0EA096DFB4DE73E8` | `1164F29549F1D951C0DF704639CB93FDD510FB6D3111A3DEEBA7C349A2486406` |
| **`I9TV13ZH.ROM`** | `16,777,216` | 甜点预设版 16 MB 完整镜像（含原厂前 8 MB IFD/ME） | `86E19AFFDA3EBA2E50880F32E904DF28` | `CCD8113535ACD73411D56AA76F732BBD8FABF8410732F9B3558F462CCDBEE822` |
| **`I9TV13ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16 MB 完整镜像（含原厂前 8 MB IFD/ME） | `F91A3DA80A4AAA922B1B4A0A1AD2A5D7` | `A1F7656FC75F6A27727048B6778CD1A367A182E0698656DBDFC5C9786B3C33F2` |
| [`原厂底包/PASN_I9T_V1.3.rom`](原厂底包/PASN_I9T_V1.3.rom) | `16,777,216` | 原厂 16 MB 底包（`$FID = X9I9T006`，`2018-01-26`） | `3E169BAAD76C48BC0B0D9E2DC83A6035` | `A44875A2503A48A926C2FA9C3BE4C7D84169BDCB5647841A2A226DE44A0B8C50` |
