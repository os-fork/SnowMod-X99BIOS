# 华擎 ASRock X99 Extreme3（BIOS 3.70，SnowMod-X99BIOS v5.6 编程器专用定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `ASRX99E3_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `ASRX99E3.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `ASRX99E3_DEF.ROM` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `ASRX99E3.ROM` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华擎 ASRock X99 Extreme3（单路 LGA2011-3，DDR4，`$FID = A1219`，官方 BIOS `3.70`，16 MB SPI Flash，**非标准 14 MB BIOS 布局**）｜ **验证状态**：⚠️ **未实机测试（Untested on real hardware）** —— **仅限 SPI 编程器整片 16 MB 刷写！**
> **快速入口**：[Discussion #72](https://github.com/snow930/SnowMod-X99BIOS/discussions/72) ｜ [English](README_EN.md)

基于官方 [`原厂底包/X99EX33.70`](原厂底包/X99EX33.70)（MD5 `0f3b89327a2aa257dc4149e8cde5284a`，16 MB）按 [Discussion #72](https://github.com/snow930/SnowMod-X99BIOS/discussions/72) 诉求深度定制。因华擎 X99 Extreme3 采用**非标准 14 MB BIOS IFD 布局**（`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + **`BIOS 14 MB`**），且大厂原厂带 Secure Flash 签名保护，本板**不提供 `_8M.bin` 与 Windows `fptw64` 一键刷写脚本，严禁使用华擎 Instant Flash 强刷**；请使用 **CH341A / RT809F 等 SPI 编程器**整片写入 16 MB `.ROM`。

---

## ✨ 本定制版包含什么？

- **E5 v3 全核鸡血 + IA/CLR/SA 三路负压（`SnowMod v5.6`）**：
  - 从 `FV[2]` 微码区（`0xEED748`）精准移除 `0x000306F2`（rev `0x3C`），保留 E5 v4 `0x0406F1`（`0xB00002A`）、`0x0406F0`、`0x0306F1`，`MPDT` 严格固定原位并同步 `FIT @ 0xDF0000`；
  - 注入 **`A134C001 v5.6`**（`IntelSetup = 0x17C7`，诊断变量 `Asr3A134Dig`），支持全核睿频解锁、三路 `[-]` 负压、熔丝 TDP `1.2x/1.4x` Auto 与 `PL1 Tau = 56s`（因 `FV[2]` 0 字节空闲，未注入 `A134S3Pei`）；
  - 对华擎 `PpmInitialize`（`16,096 B`）应用专属 **3 点防覆写补丁**（`0x2330` / `0x336B` / `0x363A`）并重算 PE `CheckSum`。
- **Resizable BAR 支持（`ReBarDxe` + `ReBarState.exe`）**：
  - 保留华擎原厂 `PciBus`（`68,032 B`）逐字节原样，注入 `ReBarDxe`（`a8ee1777`）并附带 `ReBarState.exe`；甜点预设版默认已开启 `Above 4G Decoding`、禁用 `CSM` 且 OpROM 全设 `UEFI`，进系统后运行一次 `ReBarState.exe` 输入 `32` 重启即可生效。
- **保留华擎原厂 UI 与 Logo**：原厂已自带完整中文/英文/日文界面与华擎调校菜单，本版不做汉化、不替换开机 Logo，仅注入 `SnowModBrandDxe v5.6`（`5A90D301`，品牌标签 `SnowMod-ASRX99E3-v5.6`）。
- **双版本提供**：
  - **`ASRX99E3.ROM`（甜点预设版）**：默认开启 `Above 4G`、关闭 `CSM`、OpROM `UEFI`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`、`Package C State = C0/C1`、`C3/C6/DMI ASPM/L1 Substates/MemTest = Disabled`、`PL1/PL2 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 / CLR -20 / SA 0 mV`、偏移符号 `[-]`。
  - **`ASRX99E3_DEF.ROM`（原版默认伴随版）**：保留全部魔改功能（鸡血/调压/`ReBarDxe`/品牌），但默认设置全量保持华擎原厂（`CSM` 开启、`Above 4G` 关闭、`0 mV`、`Tau = 1s`），老显卡/无 GOP 显卡或排查亮机时优先选此版。

---

## ⚠️ 刷前必看与步骤

> [!CAUTION]
> 1. **仅限 SPI 编程器整片 16 MB 刷写**：刷前务必保存好原机 CH341A 完整备份！**严禁使用华擎 Instant Flash 或常规 8 MB Windows 刷写脚本**。
> 2. **清 CMOS**：编程器写入完成装回后，务必**断电清一次 CMOS**（或开机进 BIOS 按 `F9` 加载默认再按 `F10` 保存重启）。
> 3. **开启 Resizable BAR**：在纯 UEFI + GPT 系统下，以管理员身份运行目录内 `ReBarState.exe`，输入 **`32`** 回车后重启即可（GPU-Z 验证 `Resizable BAR = Enabled`）。
> 4. **Win10/11 E5 v3 鸡血旁路（按需）**：若 CPU-Z/HWiNFO 显示全核睿频未生效，以管理员身份运行 `微码开关工具.bat` 按 **`Y`** 重启（按 **`R`** 随时还原）。
> 5. **供电与散热提示**：甜点预设版默认 `PL1/PL2 = Auto (1.2x/1.4x TDP)`、`Tau = 56s`；如散热较弱请进 BIOS 调回 `Tau = 1s` 或改用 `ASRX99E3_DEF.ROM`。

---

## 文件与哈希清单

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99EX33.70` | `16,777,216` B | `0f3b89327a2aa257dc4149e8cde5284a` | `c6c786aeddd83b7008211c89fec270d365aeb63bdc94081e79f6409dcd0bdc96` |
| `ASRX99E3.ROM` | `16,777,216` B | `5dd27a35f94e3bc8bafcb7f7f0fbe18e` | `c57b1019b545710ecea0c8c2ca4a8cdacfe409b6f3cbe3c4669a76b37af1d6b7` |
| `ASRX99E3_DEF.ROM` | `16,777,216` B | `09b11f2d8fa543f25b3d692551fab699` | `816c750b021f1de57ded13991c98d60dd79e3bda290224ed325942800c6b3bb8` |
