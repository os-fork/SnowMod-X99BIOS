# 华南金牌 HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-TFV70-v5.4`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip)

> [!NOTE]
> **✅ 社区已实测**：本固件已由抡锤者论坛网友 [Pitt](https://lcz.me/topic/3799/16) 上机实测通过并协助验证开机 Logo 修复（静态结构、字库与 `UEFIExtract` 0 告警校验均已通过）；刷前仍请先备份原机 BIOS。

> [!WARNING]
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
- 注入 `A134C001` v5.4 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TFV70ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `5AF378DC047F3302942D34278BB1B62E` | `5AD2B550882C7C2C84F3AC119D94ADC148534DD4CAAF4316538FF3A6324D422A` |
| `TFV70ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `C2CD9EC1E621069F689CC03EC3C92A2C` | `F9AA7FAC7537EB5A4E157F9C024E220CDBEB108167D550E0FEA70127CA7F4497` |
| `TFV70ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `ADD5B7108CB316F612BDEA05578A19AC` | `0ADF8A259E42FF8428F6EF45E503E3C7EF153B65829AAC4B88B8396082856E44` |
| `TFV70ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `AC6D99FC938A3A782C8392AA50166118` | `7B3CEFA43569F89B8E88FCC922383C9AB8AA0E9A68FD4D0B0007EBAC09CB52E6` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
