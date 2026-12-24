# 精粤 JGINYUE X99 GAMING8 D3 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-GM8D3-v5.5`）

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
- **归档底包**：`bak/X99 GAMING8 D3.bin`（`16,777,216` B）— MD5 `1A39BDF94680541E7B0EA4B169DE9F9C` / SHA-256 `B6E2F44E04DBBCFABEAD61091B6028184B3D370172DB569DEC00CB4294C4A768`

## 主要特性
- 精准移除 `0x306F2:0x43` 微码（`FV[3]` `17088572`），保留 `0x306F0:0xFFFF0017`、`0x306F1:0x14`、`0x406F0:0x14`、`0x406F1:0xB000036`（完整保留 E5 v4 Broadwell-EP 支持，同步固定 `MPDT` 尾标于 `ffs_end - 0x10` 并清空 `FIT[5]`）
- 注入 `A134C001` v5.5（`Gm8d3A134Dg`，`IntelSetup=0x17CA`）动态全核睿频与调压，支持 `ocBins==7` 不锁倍频、`SmOcSnap` 56B 快照、`MSR 0x601` PP0 电流限制与 `<=1000 mV` 防溢出保护；配合 `PpmInitialize` 三点防覆写（`7` 字节修改）
- 同源移植 `KLX99109` 原生 `PciBus` ReBAR 并重定位至 `Setup=0x4E` / `Above 4G=0x17`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 解锁 `Platform` IFR 隐藏菜单（`Page Policy`、`Memory Training`、`XE Ratio Limit`、`OverClocking Feature`），扩容 `.rsrc` 并平移 `.reloc` 插入 `Form 0x0081`（内存时序与电压手动调节）及同步 `$SPF`（2,111 条 `ControlPtr`、`IfrInfo` `206992→207007`、`CONTROL_INFO`、`PageParentID`）；`GraphicsConsole` 与 `CsmVideo` Mode 0 对齐为 `800×600`
- 甜点版四重默认同步（`FV[0]/FV[1]` `StdDefaults` + `9221315B` + `$SPF` + `IFR`）：`Above 4G = Enabled (0x17=1)`、`CSM = Disabled (0x41=0)`、`Storage/Video/Other PCI OpROM = UEFI (0x47/0x48/0x49=1)`、`OverClocking Feature = Enabled (0x161E=1)`、`Overclocking Lock = Disabled (0x13DC=1，反向逻辑)`、`Package C State limit = C0/C1 (0x6C=0)`、`CPU C3/C6 report = Disabled`、`PL1 Ovrd = Enabled (0x13B7=1)`、`PL1 Tau = 56s (0x13B8=0x0038)`、`Core = 30 mV / [-]`、`CLR = 20 mV / [-]`、`SA = 0 mV / [-]`、`PCH DMI ASPM = Disabled`、`L1 Substates = Disabled`、`MemTest = Disabled`；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 三层品牌印记（`AMITSE` 顶底栏 `SnowMod-GM8D3-v5.5`、`SnowModBrandDxe` `5A90D301`、`SnowModGopLogoDxe` `5A90D302`）；双语专业汉化（`Setup` 534+119、`Platform` 3959+859、`AMITSE` 140）+ `SimSun 16px` 点阵字库（903 字模，`0` 缺字，`0` 机翻黑名单）

> [!CAUTION]
> **⚡ v5.5 供电与散热安全警告**：`v5.5` 甜点版默认开启 `PL1 Ovrd = 启用`（`1.2x/1.4x` 出厂 TDP）、`PL1 Tau = 56s`、`Core -30 mV / CLR -20 mV / SA 0 mV` 与 `C0/C1`；`*_DEF` 伴随版保持原厂保守默认（`0 mV`、`1.0x/1.2x TDP`、`Tau = 1s`）。供电散热较弱或无直吹风道的板卡建议将 `PL1 Tau` 调回 `1s` 或改刷 `_DEF` 版。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `GM8D3ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `BB1F614964E7ED8437546766501FE761` | `65D95C5249862F65A0CA7DE390645137377F05AF346D6519F6959A92FC49FCA8` |
| `GM8D3ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `BB6BC49B7ED3CCAF520B1A26A03E1611` | `C8845A038A625E41988A45A67B68DAD39482B1DED6BC2AF85DC4F795F117F40A` |
| `GM8D3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `DE6708728BFB4C9ABCA2285EF3BF211F` | `0CA2387A8300D39A3ACED4FEE895A078661A879B9066F7C33564835E3FC4DA7D` |
| `GM8D3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `86782ACB52FDF513E32E26B8711970C7` | `409203BA23C86A145A3667D5C51128BF04379BDD1985C672D512F8E2A8C87C2B` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `CSM → 视频` 设为 `UEFI` 并保存重启、禁用 `CSM Support`，否则中文界面会出现乱码。
