# 爱国者 aigo X99M D4 MAX V1.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-D4MAX10-v5.1`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为爱国者 aigo X99M D4 MAX V1.0（DDR4，$FID=X9MDM001，2024-06-05，C612，16MB SPI）；严禁与 DDR3 版 X99-D3MAX (X9MD3001) 或 X99L D3 (AGX99111) 混刷！

## 原厂底包基线
- **主板型号**：爱国者 aigo X99M D4 MAX V1.0
- **内存类型**：`DDR4`
- **`$FID` / BIOS 日期**：`X9MDM001` / `2024-06-05`
- **南桥 / `PCHSTRP0`**：C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：甜点版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`bak/X9MDM001.rom`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`；注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 启用、C2 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D4MAXZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `145381B49C588837397DCA618A6FFF88` | `4A39119A4419E0A38488AE2EE5D31DE807E50C162C025C3B2E19222965E85E3A` |
| `D4MAXZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `824D5CD41194EA5EE0DB7E0E82C9486F` | `7D1BFFF8261C2FC3CA388B7A3CEE4D4CE593A9C279A27F320407958BD6CA5A58` |
| `D4MAXZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `55C67B669C6D0592E28D07B97151656A` | `2028B583C5EA9D49D54A7CB08A304E72178BD459AE8300278596392BEFB9AA1D` |
| `D4MAXZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `75AA8AB0728FCFC370528F29BF4D592F` | `EFFC26BD96854806B4E4DA3B767EF4CBA4F3985CDB4C9DC2BBFC57B14832BE29` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
