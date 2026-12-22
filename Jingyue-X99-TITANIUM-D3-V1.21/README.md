# 精粤 JGINYUE X99 TITANIUM D3 V1.21 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-TID3-v5.1`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D3-V1.21/Jingyue-X99-TITANIUM-D3-V1.21-flash-kit.zip)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为精粤 X99 TITANIUM D3 V1.21（DDR3，$FID=X99H8816，2023-10-16，8系桥 / ME 9.1.30.1008，16MB SPI）；严禁与同 FID 的 TITANIUM D4 V1.21 或 X99M-H D3 混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99 TITANIUM D3 V1.21
- **`$FID` / BIOS 日期**：`X99H8816` / `2023-10-16`
- **南桥 / ME**：8系拆机桥 (ME 9.1.30.1008, PCHSTRP0=0x20D7A2)
- **Super-I/O**：`未知/原厂默认`
- **`IntelSetup` / `Setup`**：`0x17A4` / `0x6C`
- **ReBAR 方案**：同源移植原生 `PciBus` Resizable BAR（原地 `PAD` 替换旧模块，`FV[2]` 尾部注入）
- **归档底包**：`bak/JGINYUE_X99TD3.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TID3ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `3155B84C7511E930B95B4F21AC38EDFF` | `970BBEA7A9F5541C76788A4EFC39758780821D374FA5BD1F67704329AACF2CD4` |
| `TID3ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `ADF51954D7B9901B67B7500C35349781` | `FC3396E41F6D719FBB2D91F57E9C65E33A3D8E2E9F3F6ADF08ABC214EE0FAE33` |
| `TID3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `3B9AE84B0F0E0E9AC0BBA33AD60C819E` | `59EF2F12216581DD92C23BB1B8BA756709F19ED2B51CDF7CC79804365A1822A9` |
| `TID3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `4D097CF23534F422A9BF8C385735732B` | `3CDEA133F61C197E193F4F03442EA208756DFFB5846B96FB2D29DCB0B7C2124F` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
