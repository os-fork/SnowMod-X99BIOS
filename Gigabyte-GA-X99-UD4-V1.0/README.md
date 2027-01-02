# 技嘉 Gigabyte GA-X99-UD4 (rev. 1.0)（BIOS F22，SnowMod-X99BIOS v5.5 编程器专用定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `GAX99UD4_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `GAX99UD4.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `GAX99UD4_DEF.ROM` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、原厂默认值 | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `GAX99UD4.ROM` | 关 CSM、开 4G/ReBAR、OpROM 纯 UEFI、鸡血与功耗墙甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：技嘉 Gigabyte GA-X99-UD4 (rev. 1.0)（单路 LGA2011-3，DDR4，`$FID = 8A07AG07`，官方 BIOS `F22`，16 MB SPI Flash，**非标准 14 MB BIOS 布局 + DualBIOS**）｜ **验证状态**：⚠️ **未实机测试（Untested on real hardware）** —— **仅限 SPI 编程器整片 16 MB 刷写！**
> **快速入口**：[English](README_EN.md)

基于技嘉官方 [`原厂底包/X99UD4.F22`](原厂底包/X99UD4.F22)（MD5 `e3f1118ad33f748cb1f00f16e986e834`，16 MB）深度定制。因 GA-X99-UD4 采用**非标准 14 MB BIOS IFD 布局**（`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + **`BIOS 14 MB`**，`FV[1]` 起始于 `0x280000`），且大厂原厂带签名保护，本板**不提供 `_8M.bin` 与 Windows `fptw64` 一键刷写脚本，严禁使用技嘉 Q-Flash / Efiflash 强刷**；请使用 **CH341A / RT809F 等 SPI 编程器**整片写入 16 MB `.ROM`。

---

## ✨ 本定制版包含什么？

- **E5 v3 全核鸡血 + 动态功耗墙（`SnowMod v5.5`）**：
  - 从 `FV[2]` 微码区（`0xD1D6C8`）精准移除 `0x000306F2`（rev `0x2D`），保留 E5 v4 `0x0406F1`（`0xB00001B`）、`0x0406F0`、`0x0306F1`，`MPDT` 严格固定原位（`0xD396E0`）并同步 `FIT @ 0xBF0000`；
  - 注入 **`A134C001 v5.5`**（`IntelSetup = 0x17CD`，诊断变量 `GbtUd4A134Dig`）：支持 E5 v3 全核睿频解锁、`PL1/PL2` 功耗墙（`1.2x/1.4x TDP` Auto、`PL1 Tau = 56s`）与 `PP0` 电流限制；不锁倍频 i7 / E5-16xx v3（`ocBins == 7`）自动跳过，完全保留技嘉原厂 M.I.T. 超频与调压能力；
  - 技嘉原厂 `PpmInitialize`（`10,208 B`）反汇编确认不含 `MSR 0xCE[29]` 功耗墙覆写与 `CAPID4[28]` 锁死，**逐字节原样保留**（`FV[2]` 0 字节空闲，未注入 `A134S3Pei`）。
- **Resizable BAR 支持（`ReBarDxe` + `ReBarState.exe`）**：
  - 保留技嘉原厂 `PciBus`（`68,928 B`）逐字节原样，注入 `ReBarDxe`（`a8ee1777`）并附带 `ReBarState.exe`；甜点预设版默认已开启 `Above 4G Decoding`、禁用 `CSM` 且 OpROM 全设 `UEFI Only`，进系统后运行一次 `ReBarState.exe` 输入 `32` 重启即可生效。
- **保留技嘉原厂 UI、Logo 与 M.I.T. 调压超频**：
  - 原厂自带中英文界面与技嘉 M.I.T. 电压/倍频调校菜单，本版不做汉化、不替换开机 Logo；解锁 `Platform` 隐藏的 `Page Policy (0x7D)` 与 `Memory Training (0x7E)` 菜单；仅注入 `SnowModBrandDxe v5.5`（`5A90D301`，品牌标签 `SnowMod-GAX99UD4-v5.5`）。
- **双版本提供**：
  - **`GAX99UD4.ROM`（甜点预设版）**：默认开启 `Above 4G`、关闭 `CSM`、Storage/Display/Other PCI OpROM `UEFI Only`、`Overclocking Lock = Disabled (raw=1)`、`Package C State = C0/C1`、`C3/C6/PCH DMI ASPM/L1 Substates/MemTest = Disabled`、`PL1/PL2 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`（三处默认存储 `FV[0] StdDefaults` / `9221315B` / IFR 全部同步）。
  - **`GAX99UD4_DEF.ROM`（原版默认伴随版）**：保留全部魔改功能（鸡血/`ReBarDxe`/菜单解锁/品牌），默认设置全量保持技嘉 `F22` 原厂（`CSM` 开启、`Above 4G` 关闭、`Tau = 1s`），老显卡/无 GOP 显卡或 MBR 系统盘必选。

---

## ⚠️ 刷前必看与步骤

> [!CAUTION]
> 1. **仅限 SPI 编程器整片 16 MB 刷写**：刷前务必保存好原机完整备份！**严禁使用技嘉 Q-Flash、Efiflash 或常规 8 MB Windows 刷写脚本**。
> 2. **DualBIOS（`M_BIOS` / `B_BIOS`）提醒**：GA-X99-UD4 配备双 BIOS 芯片。若仅编程器刷写 `M_BIOS`，异常断电/启动失败时 DualBIOS 可能从原厂 `B_BIOS` 自动回滚覆盖。建议先确认主芯片位置并保留完整原机备份。
> 3. **清 CMOS**：写入完成装回后，务必**断电清一次 CMOS**（或开机进 BIOS 加载优化默认再保存重启）。
> 4. **开启 Resizable BAR**：在纯 UEFI + GPT 系统下，以管理员身份运行目录内 `ReBarState.exe`，输入 **`32`** 回车后重启即可（GPU-Z 验证 `Resizable BAR = Enabled`）。
> 5. **Win10/11 E5 v3 鸡血旁路（按需）**：若 CPU-Z/HWiNFO 显示全核睿频未生效，请参考仓库 `tools/微码开关工具.bat` 旁路系统微码。
> 6. **负压调校说明**：技嘉 X99-UD4 的核心/Ring/SA 负压与倍频直接在原厂 BIOS 的 **M.I.T.** 菜单中调节即可，不依赖本版额外覆盖。

---

## 文件与哈希清单

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99UD4.F22` | `16,777,216` B | `e3f1118ad33f748cb1f00f16e986e834` | `d4df492298af3c4d84d0fe571fed680d9afcbf662692afdf1ebc00bda2ac4e15` |
| `GAX99UD4.ROM` | `16,777,216` B | `ca05ed60331379022b05bf9de362a8dc` | `8ca0da01f005957ee011fc233ad0592ad44a55778a0e6d5e0752b887c9c56dd5` |
| `GAX99UD4_DEF.ROM` | `16,777,216` B | `e0e83ad0231b2a09b40754624f5e4cd3` | `785aede9a80b18de43521e8cbad8f5218849569ba585a83fafc91b24590220c9` |
