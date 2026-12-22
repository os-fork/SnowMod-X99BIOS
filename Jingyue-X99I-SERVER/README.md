# 精粤 JGINYUE X99I-SERVER — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99IS-v5.4`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为精粤 X99I-SERVER（单路，$FID=X990A006，2022-04-26，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与精粤 X99M/8D3/8D4/TITANIUM 系列混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99I-SERVER
- **内存类型**：`DDR3/DDR4`
- **`$FID` / BIOS 日期**：`X990A006` / `2022-04-26`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x87`
- **ReBAR 方案**：同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并重定位（`Setup=0x87`, `+7/+8`, 绑定 `Above 4G` 偏移 `0x50`）
- **S3 睡眠**：甜点版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`bak/X990A006.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3C` 微码，保留 `0x406F1:0xB00002A`、`0x306F1:0x14`、`0x406F0:0x14`；注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 启用、C2 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并重定位（`Setup=0x87`, `+7/+8`, 绑定 `Above 4G` 偏移 `0x50`），清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99ISZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `46450B9AA05624B048D1E9F4295527A8` | `3D5EB0E2879AA914108BFC447DE64B05327A609DA8F2E38C40F4F044306000E7` |
| `X99ISZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `C0506CB25E3FC43C15F3F3B606F9D9C6` | `6FD7D92ADC8A0CDE493DE708BA92E05A2DD9DCBA049895E6F4A47B982183C78A` |
| `X99ISZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `AC84FC7E1779E475683960630165D546` | `C84A3FD1B4B7DC54CDE46A4E4C29A882667F8E9DA044722318769AEE06D3FF21` |
| `X99ISZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `938966A42064361332044B80791D9F0F` | `A8A2416622C5D2B20F3EF909B8F877B0BF6FC281F4B67F3658128217FBD5D945` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
