# 科脑 KOENAO ZX-D3M V1.2 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-D3M12-v5.5`）

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为科脑 ZX-D3M V1.2（DDR3，$FID=99D3M005，2023-10-25，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与英捷 ZX-X99D3M V2.1 (9D3MR202) 或科脑其它 ZX-X99D3 型号混刷！

## 原厂底包基线
- **主板型号**：科脑 KOENAO ZX-D3M V1.2
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`99D3M005` / `2023-10-25`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**：`原厂默认`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x56`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：原厂 IFR 未暴露 S3 选项，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：`bak/99D3M005.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x43` 微码，保留 `0x406F0:0x14`、`0x406F1:0xB000036`、`0x306F0:0xFFFF0017`、`0x306F1:0x14`；注入 `A134C001` v5.5 动态全核睿频 + 三路负压（甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 保持 `Disabled (0)`、C0/C1 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D3M12ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `EE249CB2E16A2A52AFE5F1462170025A` | `E995DAC9084FEFA2CD7EFAB3BD8B6A49974F77F175E13AC37575A783CFB5ADFD` |
| `D3M12ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `7790576EB3B6216EC8FCC9D7E7FC83B8` | `F96C838ACFD013DC23B36A3D7FA5164F20FB00F06F6D5C5341FA4FB2F2C59F69` |
| `D3M12ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `B3F7A2ABE9A67A31A46D723CC3EDF761` | `353625DE3224DF40D35A4E2C821F0C6C5388AA05B471E20AD1098EE14EB6E460` |
| `D3M12ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `85FEEC37AA6102FD9E215D6C266FD80E` | `F6146D1E0A8E59C2DC8B250176AB6AEB4F91108EABE91F5463231BC76ED9BE38` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
