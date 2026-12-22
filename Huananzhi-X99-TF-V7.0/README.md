# 华南金牌 HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-TFV70-v5.1`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为华南金牌 X99-TF V7.0（$FID=HN368206，2026-09-11，8系桥 / ME 9.1.40.1000，16MB SPI）；严禁与同 FID 的 X99-T8 V7.0 或旧版 TF V1.0/V3.0/V6.0 混刷！

## 原厂底包基线
- **主板型号**：华南金牌 HUANANZHI X99-TF V7.0
- **`$FID` / BIOS 日期**：`HN368206` / `2026-09-11`
- **南桥 / ME**：8系拆机桥 (ME 9.1.40.1000, PCHSTRP0=0x20D483)
- **Super-I/O**：`NCT6796D`
- **`IntelSetup` / `Setup`**：`0x17A4` / `0x70`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **归档底包**：`bak/99tfv70.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TFV70ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `B4C3A118B6A3FD91F1FF2D8B15592F08` | `4A9AE63CD1238D128AE7951CBEF355D816A2D5E24C1272BCE34E0448556A009A` |
| `TFV70ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `A7BD82FA1F55272119221EF0A5768791` | `5FF7E225FCD919208471EA05FF3F5AEB9523A621586B4E91A6566F7B55E1C351` |
| `TFV70ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `4F9E8AE81B719A88F7FE33883124E9F0` | `E52FD690862FB94A3AA4AA46B08E1F8247A961F0C622D277BB1B4B48B4C4BDF0` |
| `TFV70ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `0FD579D9AB68987EEAD0BEAB51089FAA` | `2A3AE98329D6A6E7502958CC61BEB4F152E86800ABF8509119BD5AA8657E8362` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
