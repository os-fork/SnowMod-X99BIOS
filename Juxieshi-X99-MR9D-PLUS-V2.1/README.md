# 巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897) — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-MR9DP21-v5.4`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897，$FID=X9D48002，2022-06-25，C612，16MB SPI)；严禁与 X99-K9 / X99-V9S / F-X9D 或其它声卡版本混刷！

## 原厂底包基线
- **主板型号**：巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897)
- **内存类型**：`DDR4`
- **`$FID` / BIOS 日期**：`X9D48002` / `2022-06-25`
- **南桥 / `PCHSTRP0`**：C612 (SPS 3.1.x, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x7D`
- **ReBAR 方案**：同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR（绑定 `Above 4G` 偏移 `0x48`）
- **S3 睡眠**：甜点版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`bak/X9D48002.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`；注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 启用、C2 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR（绑定 `Above 4G` 偏移 `0x48`），清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MR9DPZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `11C46FF802DD1ECC8254F5443DB81A22` | `E01BA3134D39372B035FE3C18D95754308750CC7144712AE33075201C74BE166` |
| `MR9DPZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `D240B4E7058110C4222D069E59AAC3CC` | `41325323DFC3BC6D707402A362DD248444BB6DB57E199813E2C9FC9F2CE10EDA` |
| `MR9DPZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `22285549742353E17CDEE7FB38716BF9` | `63021C687E4C6A38C1532BAB83B6ADEDEECC4E681E550D0AB1F65DAF750ECFDF` |
| `MR9DPZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `CEFC511B7522B8851974FD948313C673` | `F49EB204EC0F9EB93C7B174BF682F33C307A8EEB9BD513628F3BF2509CA856A0` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
