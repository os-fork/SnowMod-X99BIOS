# 精粤 JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-MGD4A-v5.1`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip)

> [!WARNING]
> **✅ 社区已实测**：GitHub 玩家 [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) 实测打卡（`E5-2690 v3` + 2×8GB DDR4-2400（DIMM_B1 / D1）+ Intel Arc A770，Windows 11 26200 UEFI，使用版本：甜点默认版 / `_DEF` 原版默认版）：正常点亮，满载实测全核 3.5GHz（% Processor Performance 134.6%），GPU-Z Resizable BAR 已启用；刷后副作用：RAPL 功耗读数异常（PKG 1.5W / DRAM 7.7W）、PawnIO 读 MSR 报 `0xC0000096`。本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为精粤 X99M GAMING D4/ARGB V3.1（DDR4，$FID=X9MPA005，2026-01-13，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI）；严禁与 DDR3 版 X99M GAMING D3/ARGB (X9MPS007) 或旧版 X99M GAMING D4 混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99M GAMING D4/ARGB V3.1
- **`$FID` / BIOS 日期**：`X9MPA005` / `2026-01-13`
- **南桥 / ME**：C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **归档底包**：`bak/X9MPA005.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MGD4AZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `4144ABF24B605561CD77A8A379C878FB` | `3548E9C84025BAB4DA4962159A360DA7EDE2960FD8210B846BC172EF847A5464` |
| `MGD4AZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `F1787C5929F95751507C2407CE58927A` | `58CFDB76787014B7ED3512D915CBC58B4B633844CD60C6463685811070D8074A` |
| `MGD4AZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `5BAC4D0B40582CF1A7C41CE195ED535C` | `15068ED7440680B5187573707C11277139DFE4DC09402B1D6485F26DFB85425E` |
| `MGD4AZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `DA2C4E562B121C38EEC3959972D7E61D` | `3E001E3E9424078F7F9F6C86D98CB7B4CBC07D802214859BBEC19DA7F87811DB` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
