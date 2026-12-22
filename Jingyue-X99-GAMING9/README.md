# 精粤 JGINYUE X99 GAMING9 大板 (V2.0) — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-GM9-v5.1`）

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
- **S3 睡眠**：甜点版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`bak/JGINYUE_X99M.bin`（`16,777,216` B）— MD5 `60C349F284706A233C881C1EB0563DFB` / SHA-256 `1C356FFACBFCC7287B9B0FDF8804BEF8B4392B6F81AAE7D298FC8221761AB1A1`

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`（完整保留 E5 v4 Broadwell-EP 支持，同步修正 `MPDT` 尾标与 `FIT` 指针）；官网“鸡血 BIOS 不支持 E5 v4”仅针对官方旧版固定负压鸡血包，本魔改版保留完整 E5 v4 微码且 `A134C001` v5.1 自动识别 CPU
- 注入 `A134C001` v5.1（`Gm9A134Dig`）动态全核睿频与调压，配合 `PpmInitialize` 三点防覆写（`sigB`）及 `A134S3Pei`（S3 唤醒恢复）；默认偏移 `0 mV`、偏移符号 `[-]`
- 原厂 `PciBus`（`0x7F79`）不含原生 ReBAR（与 `Juxieshi-X99-MR9D-PLUS-V2.1` 原厂逐字节一致）；已同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并绑定 `Above 4G Decoding` 偏移 `0x48`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 解锁 `Platform` IFR 隐藏菜单（`OverClocking Feature` / `XE Ratio Limit` 等，2 处 suppress/grayout）
- 甜点版四重默认存储同步（`FV[0] StdDefaults` + `9221315B` + `$SPF` + `IFR`）：`Above 4G Decoding = Enabled (0x48=1)`（联动 ReBAR）、`CSM Support = Disabled (0x74=0)`、`Storage/Video/Other PCI OpROM = UEFI (0x7A/0x7B/0x7C=1)`、`ACPI Sleep State = S3 (0x2A=2)`、`OverClocking Feature = Enabled (0x161E=1)`、`Overclocking Lock = Disabled (0x13DC=1，反向逻辑)`、`Core/CLR/SA Offset Prefix = [-] (0x1646/0x1681/0x1686=1)`（偏移量 `0 mV`）、`Package C State limit = C2`、`CPU C3/C6 report = Disabled`、`PCH DMI ASPM = Disabled`、`MemTest = Disabled`；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 三层品牌印记（`AMITSE` 顶底栏 `SnowMod-GM9-v5.1`、`SnowModBrandDxe` `5A90D301`、`SnowModGopLogoDxe` `5A90D302`）；双语专业汉化 + `SimSun 16px` 点阵字库（915 字模，`0` 缺字，`0` 机翻黑名单）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM9ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `AA23D2D1E01452D976714A50D65777AC` | `1E598E2DD9C2C924666BF37CFCD043489F397B5D29B14E00BCA506879A0D2534` |
| `GM9ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `A4E3D17C11DB6763995BCA32DCB3AC30` | `41FEB927D16639F710504FE8A922F952B75742C8D815049105D957F83A826C6A` |
| `GM9ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `B1824AEDBC4527F1717A8A5029245069` | `1E3CEC34A592A1C51F570BF0D55D9333E6E54C9AC45CDDE341AA06082779663F` |
| `GM9ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `E7AC68A08519A15534D91B3F8F15A977` | `CDAAF672067EBB77F471FB14222E9A9B6D89B793438BF4499ADC69D543888006` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
