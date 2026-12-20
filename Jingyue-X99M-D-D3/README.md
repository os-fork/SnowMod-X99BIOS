# 精粤 JGINYUE X99M-D D3 V1.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99MD3-v5.1`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为精粤 X99M-D D3 V1.0（DDR3，$FID=X99VG002，2023-10-27，8系桥 PCHSTRP0=0x0020D7A2，16MB SPI）；严禁与 X99M-H D3、X99M-PLUS D3 或 X99M GAMING D3 混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99M-D D3 V1.0
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`X99VG002` / `2023-10-27`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D7A2)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x7D`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：原厂 IFR 未暴露 S3 选项，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：`bak/X99VG002.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`；注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 保持 `Disabled (0)`、C2 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99MDZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `2F4E941537A69BD57A3FE921AFAB83DD` | `165A016EB0F828578444B00A800196EDABED21A34BCF0D183F8558D4D7540D0B` |
| `X99MDZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `277DA3C20239A59BD3783B559E463202` | `3710D66E59C9DB166F0F6269E9E0219825FD67A553CEE7938D037F301E2D2562` |
| `X99MDZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `A695EDE020E49405CB6D59BAB8277B56` | `68A03E076D280591CBF1B7621A2FA816565D52C958AF744967B5C24E466B1825` |
| `X99MDZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `19DC6826F496F0E751E40C5A198DC9C2` | `40B9407B170FF40F69A787C48D49CFA2EFB9BF47DCEA63423C2F9598293E4F63` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
