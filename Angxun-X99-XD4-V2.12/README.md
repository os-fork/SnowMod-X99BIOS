# 昂迅 ANGXUN X99-XD4 V2.12 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-XD4V212-v5.1`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为昂迅 X99-XD4 V2.12（DDR4，$FID=X9XD4006，2026-06-05，C612，16MB SPI）；严禁与旧版 X99-XD4 V2.0 (X9XD4001, 2025-01-04) 或 DDR3 版 X99-XD3 混刷！

## 原厂底包基线
- **主板型号**：昂迅 ANGXUN X99-XD4 V2.12
- **内存类型**：`DDR4`
- **`$FID` / BIOS 日期**：`X9XD4006` / `2026-06-05`
- **南桥 / `PCHSTRP0`**：C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：原厂 IFR 未暴露 S3 选项，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：`bak/X9XD4006.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`；注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 保持 `Disabled (0)`、C2 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `XD4V2ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `8DA83A7A443BFA7780230DB7777FB2A6` | `1CBB949D0A0A2B56E67A17886193E8EB582427AD5B5623D9ADE3844742F9A809` |
| `XD4V2ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `BEB701C7B1AA325EB98FF455280FDE62` | `F9122424F959C9434DB730E15930F943E03EF4DD61DD3BE006C36EF30BB408CD` |
| `XD4V2ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `A1C6BCE83890F74D11A26262408D39C7` | `8A670C69E155C5385A7DD01815ED870D289AD8D5F1D8590798A4A7E3063AE07A` |
| `XD4V2ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `B63D15FA3703DA0BA924915DB07FC2C1` | `44A43F35112C6DA74A22025969B7583DCD7EF05A4BA9669538F45E8A4593F8B1` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
