# 精粤 JGINYUE X99 GAMING8 D3 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-GM8D3-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `GM8D3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `GM8D3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `GM8D3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `GM8D3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `GM8D3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `GM8D3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建、FV/FFS 校验和、LZMA 流、`UEFIExtract`（0 告警）与汉化字库校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请核对 PCB 丝印为精粤 `JGINYUE X99 GAMING8 D3`（DDR3，桌面 8 系南桥 `ME 9.1.37.1002`，`PCHSTRP0=0x0020D783`，`$FID=KLX99107`，`2019-08-28`，`NCT5532D`，16MB SPI）；严禁与精粤 `GAMING9`/`X99M`/`TITANIUM`/`8D3`/`9D3` 或科脑 `KLX99109`/`KLX99115`/`KLX99117` 混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99 GAMING8 D3
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`KLX99107` / `2019-08-28`
- **南桥 / `PCHSTRP0` / ME**：桌面 8 系南桥（`PCHSTRP0=0x0020D783`，`ME 9.1.37.1002`）
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x4E`
- **ReBAR 方案**：同源移植 `Koenao-ZX-X99D3-V1.2`（`KLX99109`）原生 `PciBus` ReBAR，重定位缓冲长度 `Setup=0x4E` 并绑定 `Above 4G Decoding` 偏移 `0x17`
- **S3 睡眠**：原厂 `Setup` IFR `ACPI Sleep State` 仅提供 `Suspend Disabled`（无 S3 选项），保持原厂默认 `0`
- **归档底包**：`原厂底包/X99 GAMING8 D3.bin`（`16,777,216` B）— MD5 `1A39BDF94680541E7B0EA4B169DE9F9C` / SHA-256 `B6E2F44E04DBBCFABEAD61091B6028184B3D370172DB569DEC00CB4294C4A768`

## 主要特性
- 精准移除 `0x306F2:0x43` 微码（`FV[3]` `17088572`），保留 `0x306F0:0xFFFF0017`、`0x306F1:0x14`、`0x406F0:0x14`、`0x406F1:0xB000036`（完整保留 E5 v4 Broadwell-EP 支持，同步固定 `MPDT` 尾标于 `ffs_end - 0x10` 并清空 `FIT[5]`）
- 注入 `A134C001` v5.6（`Gm8d3A134Dg`，`IntelSetup=0x17CA`）动态全核睿频与调压，支持 `ocBins==7` 不锁倍频、`SmOcSnap` 56B 快照、`MSR 0x601` PP0 电流限制与 `<=1000 mV` 防溢出保护；配合 `PpmInitialize` 三点防覆写（`7` 字节修改）
- 同源移植 `KLX99109` 原生 `PciBus` ReBAR 并重定位至 `Setup=0x4E` / `Above 4G=0x17`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 解锁 `Platform` IFR 隐藏菜单（`Page Policy`、`Memory Training`、`XE Ratio Limit`、`OverClocking Feature`），扩容 `.rsrc` 并平移 `.reloc` 插入 `Form 0x0081`（内存时序与电压手动调节）及同步 `$SPF`（2,111 条 `ControlPtr`、`IfrInfo` `206992→207007`、`CONTROL_INFO`、`PageParentID`）；`GraphicsConsole` 与 `CsmVideo` Mode 0 对齐为 `800×600`
- 甜点预设版四重默认同步（`FV[0]/FV[1]` `StdDefaults` + `9221315B` + `$SPF` + `IFR`）：`Above 4G = Enabled (0x17=1)`、`CSM = Disabled (0x41=0)`、`Storage/Video/Other PCI OpROM = UEFI (0x47/0x48/0x49=1)`、`OverClocking Feature = Enabled (0x161E=1)`、`Overclocking Lock = Disabled (0x13DC=1，反向逻辑)`、`Package C State limit = C0/C1 (0x6C=0)`、`CPU C3/C6 report = Disabled`、`PL1 Ovrd = Enabled (0x13B7=1)`、`PL1 Tau = 56s (0x13B8=0x0038)`、`Core = 30 mV / [-]`、`CLR = 20 mV / [-]`、`SA = 0 mV / [-]`、`PCH DMI ASPM = Disabled`、`L1 Substates = Disabled`、`MemTest = Disabled`；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 三层品牌印记（`AMITSE` 顶底栏 `SnowMod-GM8D3-v5.6`、`SnowModBrandDxe` `5A90D301`、`SnowModGopLogoDxe` `5A90D302`）；双语专业汉化（`Setup` 534+119、`Platform` 3959+859、`AMITSE` 140）+ `SimSun 16px` 点阵字库（903 字模，`0` 缺字，`0` 机翻黑名单）

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：`v5.6` 甜点预设版默认开启 `PL1 Ovrd = 启用`（`1.2x/1.4x` 出厂 TDP）、`PL1 Tau = 56s`、`Core -30 mV / CLR -20 mV / SA 0 mV` 与 `C0/C1`；`*_DEF` 伴随版保持原厂保守默认（`0 mV`、`1.0x/1.2x TDP`、`Tau = 1s`）。供电散热较弱或无直吹风道的板卡建议将 `PL1 Tau` 调回 `1s` 或改刷 `_DEF` 版。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM8D3ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `55BC2D9219C913921FA01527B9D3F1CA` | `64C0E25F061DA09CE6FDB406877F533E38127BF39EA578390F07426A464DADFC` |
| `GM8D3ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `5C0061210AE8C7F352D9D5F696B4BCC9` | `979CB61945C7D5F7CD552674C1E7D68394F699543A476B0F44513627D42701A5` |
| `GM8D3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `FA90A667E828818EBC57CE8CA2D92286` | `38A5856065891F77C7392EE3160A2B47A8FC73E84798DB3A8A8642B5F97CF041` |
| `GM8D3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `7FDD6A9FEF180E20AF7C174EE0E7DEA3` | `84681479641B10C18D37C53E27D496596F466EB0290EFE3C2470574E4A004665` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `CSM → 视频` 设为 `UEFI` 并保存重启、禁用 `CSM Support`，否则中文界面会出现乱码。
