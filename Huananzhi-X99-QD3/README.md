# 华南金牌 HUANANZHI X99-QD3 V1.0（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `QD3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `QD3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `QD3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `QD3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `QD3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `QD3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 HUANANZHI X99-QD3 V1.0（单路 LGA2011-3 **DDR3**，非 C612 8 系芯片组 / `ME 9.1.30.1008`，`PCHSTRP0=0x0020D7A2`，`$FID = H81X9903`，`2023-06-16`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD3/X99-QD3-flash-kit.zip) ｜ [English](README_EN.md)

基于华南金牌官网 `X99-QD323-06-16.rar` 原厂底包 [`原厂底包/QD3V10.bin`](原厂底包/QD3V10.bin)（`$FID = H81X9903`，`2023-06-16`）深度定制，完整保留原厂前 8 MB IFD/ME、静态 SMBIOS/DMI (`DAF4BF89`) 与原厂 `PpmInitialize`；提供中英对照与批注菜单、`A134C001` **v5.6** 全动态鸡血与三路独立负压、`A134S3Pei` S3 唤醒保活、同源移植原生 `PciBus` Resizable BAR 及隐藏菜单解锁。

---

## ✨ 刷完能带来什么？

- **中英对照菜单与 `SimSun 16px` 字库**：基于原厂英文 `AMITSE`、`Setup`、`Platform` 等模块汉化，嵌入 **`908` 字形**点阵字库（`103` 窄 + `805` 宽），**0 缺字**、术语黑名单 **0** 命中；右栏帮助仅解释选项含义与真实硬件约束。
- **E5 v3 全核鸡血 + 三路独立负压（`SnowMod v5.6`）**：内置 `A134C001` v5.6（`IntelSetup = 0x17CB`，诊断变量 `Qd3A134Dig`，默认模式 0 等同全动态鸡血）与 `A134S3Pei` v5.6（`FV[2] @ 0x69BBB0`，`base=0xFFE9BC08`）。与同 `$FID` 且已实测的 `Huananzhi-X99-QD4-V1.0` 一致，**逐字节保留原厂 `PpmInitialize`（`15,040 B`）以防 `12x` 锁频**；E5 v4 保留 `0x0406F1 (0xB000038)` 微码与 `MPDT`。
- **同源移植原生 `PciBus` Resizable BAR（免工具）**：移植 `Huananzhi-X99-QD4-V1.0` 已验证的原生 ReBAR `PciBus`（`69,440 B`），反汇编确认两条策略读指令均指向 `Setup[0x1E]`（`Above 4G Decoding`），清 CMOS 后开启 `Above 4G` 即自动启用 ReBAR，**无需 `ReBarState.exe`**。
- **隐藏菜单解锁 + 原生 `Form 0x0081` + 洁净 NVRAM**：解锁 `OverClocking Feature`（含 `SuppressIf` + `GrayOutIf`）、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与 **`PP0_CURT_CFG_CTRL_MSR` (`Form 0x03A3`)**；`$SPF` 原生已含 `Form 0x0081` 入口指针并同步四重默认存储；清理旧 NVRAM 尾节点。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对内存类型与 `$FID`（DDR3 专用，严禁与 QD4 混刷）**：本固件仅限 **华南金牌 X99-QD3 V1.0（DDR3，`$FID = H81X9903`，`2023-06-16`，16 MB SPI）**。**华南 X99-QD4 V1.0 / V3.0（DDR4）共享同一 `$FID = H81X9903`，严禁跨内存类型混刷（混刷必不开机）！**
> 2. **选对版本**：MBR 系统盘或无 GOP 老显卡/矿卡**必选 `QD3ZH_DEF_8M.bin`**。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\X99QD3\`），管理员运行 `一键刷写BIOS.bat`，仅刷后 8 MB 不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。

---

## 🔧 底层技术细节与校验清单

- **原厂基底**：`原厂底包/QD3V10.bin`（`16,777,216 B`，`$FID = H81X9903`，`ME 9.1.30.1008`，`PCHSTRP0 = 0x0020D7A2`）
- **微码 / FIT / MPDT**：精准移除 `0x000306F2 (rev 0x3D)`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x14)`、`0x0406F1 (0xB000038)`；`MPDT` 固定于 `ffs_end - 0x10`，`FIT @ 0xFFD90000` 同步完成。
- **品牌印记**：`AMITSE` 顶底栏 `SnowMod-X99BIOS` + `SnowModBrandDxe`（`SnowMod-QD3-v5.6`，`01/01/2027`，保留 Type 2 原厂 `HUANANZHI / X99-QD3`）+ `SnowModGopLogoDxe`（`5A90D302`）。
- **默认预设对比**：甜点预设版 `Above 4G = 1`、`CSM = 0`、`Storage/Video/Other PCI = UEFI`、`ACPI Sleep = S3 (2)`、`OC Feature = 1`、`OC Lock = 1 (Disable)`、`Pkg C-State = C0/C1 (0)`、`C3/C6/DMI ASPM/L1 Substates/MemTest = 0`、`PL1 Ovrd = 1 / Auto (1.2x/1.4x TDP) / Tau = 56s`、`Core = -30 mV`、`CLR = -20 mV`、`SA = 0 mV`；`_DEF` 版四重默认全量还原原厂。
- **驱动栈说明**：本板编译自仓库当前 `common/src`（`SnowMod v5.6`，默认模式 0 等同全动态鸡血，暂未实机测试）。

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/QD3V10.bin` | `16,777,216` B | `38962b73081be4abe22bd7d3601abc1e` | `4f288b5d79b101c055c6dc0315d88c0906784a16349798f5053f830ffbed7219` |
| `QD3ZH.ROM` | `16,777,216` B | `63666d742a7d643c062378b35c929f06` | `b0c60de77d576e3861ffb9113d2914347cfe15e22ffebe5bf921a88767b4adb3` |
| `QD3ZH_8M.bin` | `8,388,608` B | `a83e9634479435631277b36fb69cd69b` | `141e81235ccefff787f29171f1246c3effc32c16c78fa423153a596ffd3bbfd6` |
| `QD3ZH_DEF.ROM` | `16,777,216` B | `9940cca5e68604187a19a8419bc78bde` | `7ced1c83bfe93c9aa75f201ca4e3e86a25b098d2dbf5754e6664f7fb77743dcb` |
| `QD3ZH_DEF_8M.bin` | `8,388,608` B | `a6a80607746759904783ddc7e15c7b3e` | `32966514acdfa752ea5dc2cfe3f8b1ea6765aec6975e77d0342fe2e8cda42d57` |
