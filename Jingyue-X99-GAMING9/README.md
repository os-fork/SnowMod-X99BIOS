# 精粤 JGINYUE X99 GAMING9 大板 (V2.0) — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-GM9-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `GM9ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `GM9ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `GM9ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `GM9ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `GM9ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `GM9ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为精粤 JGINYUE X99 GAMING9 大板 (V2.0)（$FID=X9GM9001，2023-02-10，Intel C612，PCHSTRP0=0x41209783，16MB SPI）；严禁与精粤 X99M/9D3/8D3/8D4/TITANIUM/X99I-SERVER 系列混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99 GAMING9 大板 (V2.0)
- **官网来源**：[精粤官网](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/64)，采用 `2024-06-22` 官方包内干净原厂还原镜像 `JGINYUE_X99M.bin`（非带旧固定负压模块的 `JX_BIOS.bin`；官网另两个 `2023-03-28` / `2022-11-02` 链接已 404）
- **内存类型**：`DDR3/DDR4` 混插（2*DDR4 + 4*DDR3，不支持同时混插，以官方说明为准）
- **`$FID` / BIOS 日期**：`X9GM9001` / `2023-02-10`
- **南桥 / `PCHSTRP0` / ME**：正统 Intel `C612`（`PCHSTRP0=0x41209783`，`SPS 3.1.3.72`）
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x7D`
- **ReBAR 方案**：原厂 `PciBus`（`0x7F79`）不含原生 ReBAR；同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并绑定 `Above 4G Decoding` 偏移 `0x48`
- **S3 睡眠**：甜点预设版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`原厂底包/JGINYUE_X99M.bin`（`16,777,216` B）— MD5 `60C349F284706A233C881C1EB0563DFB` / SHA-256 `1C356FFACBFCC7287B9B0FDF8804BEF8B4392B6F81AAE7D298FC8221761AB1A1`

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`（完整保留 E5 v4 Broadwell-EP 支持，同步修正 `MPDT` 尾标与 `FIT` 指针）；官网“鸡血 BIOS 不支持 E5 v4”仅针对官方旧版固定负压鸡血包，本魔改版保留完整 E5 v4 微码且 `A134C001` v5.5 自动识别 CPU
- 注入 `A134C001` v5.6（`Gm9A134Dig`）动态全核睿频与调压，配合 `PpmInitialize` 三点防覆写（`sigB`）及 `A134S3Pei`（S3 唤醒恢复）；默认偏移 `0 mV`、偏移符号 `[-]`
- 原厂 `PciBus`（`0x7F79`）不含原生 ReBAR（与 `Juxieshi-X99-MR9D-PLUS-V2.1` 原厂逐字节一致）；已同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并绑定 `Above 4G Decoding` 偏移 `0x48`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 解锁 `Platform` IFR 隐藏菜单（`OverClocking Feature` / `XE Ratio Limit` 等，2 处 suppress/grayout）
- 甜点预设版四重默认存储同步（`FV[0] StdDefaults` + `9221315B` + `$SPF` + `IFR`）：`Above 4G Decoding = Enabled (0x48=1)`（联动 ReBAR）、`CSM Support = Disabled (0x74=0)`、`Storage/Video/Other PCI OpROM = UEFI (0x7A/0x7B/0x7C=1)`、`ACPI Sleep State = S3 (0x2A=2)`、`OverClocking Feature = Enabled (0x161E=1)`、`Overclocking Lock = Disabled (0x13DC=1，反向逻辑)`、`Core/CLR/SA Offset Prefix = [-] (0x1646/0x1681/0x1686=1)`（偏移量 `0 mV`）、`Package C State limit = C2`、`CPU C3/C6 report = Disabled`、`PCH DMI ASPM = Disabled`、`MemTest = Disabled`；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 三层品牌印记（`AMITSE` 顶底栏 `SnowMod-GM9-v5.6`、`SnowModBrandDxe` `5A90D301`、`SnowModGopLogoDxe` `5A90D302`）；双语专业汉化 + `SimSun 16px` 点阵字库（915 字模，`0` 缺字，`0` 机翻黑名单）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM9ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `1FA5C30A429BF31FD03704F1EEDE7251` | `6E351BA084287A1BF046F55176030254E1DAF5B96E26442B0CA08A8E38DC00BF` |
| `GM9ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `96268801AFF0CF35FE765F69D90F7C1B` | `17362C52039CAE225ED3B8C1E08C9877BAD2AE0A303C8C74177F8AACA36B279C` |
| `GM9ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `3F4A3F3FFA4E8CE8AC62CE94C3ED9727` | `E4C3722FDCAFAAC384D17844FB4E288FD6CC0389C26ABA4077F0FCD52EA6236B` |
| `GM9ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `F6A3CF0532F8B85AA8CB59BFEE8870AE` | `F0DA0C7B7C4FE298F780D455EA4F7E499B73F3A4DBFA4C2D6AAF946ABAE2538E` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
