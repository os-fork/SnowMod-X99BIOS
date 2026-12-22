# 精粤 JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-J9D3-v5.1`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-9D3/Jingyue-X99-9D3-flash-kit.zip)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为精粤 X99-9D3 V1.0（DDR3，$FID=X99D3003，2025-04-15，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI）；严禁与 X99-8D3、X99M GAMING 或其它批次混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99-9D3 V1.0
- **`$FID` / BIOS 日期**：`X99D3003` / `2025-04-15`
- **南桥 / ME**：C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **归档底包**：`bak/X99D3003.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `J9D3ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `CCCCD1BCB7A593FAE1F0258E7C9301EE` | `1A41B2F9A8B1170F18C91401F313352073F17EE652824AC08D6D44B356D49E30` |
| `J9D3ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `408CB7CDA4FD024DE3E8D8BC5BA02036` | `B98F46309872EB7710CB1C82677EF87C59F80F4F1BE81AE7E67113606472BF43` |
| `J9D3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `EABCC474886ADC49285B68AC10142A05` | `78C0084610CD00CFB52BD796A170297482FFEED89511928F5925D5492AE6BC4E` |
| `J9D3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `AF1B23402DEC17E098D8469F793210A2` | `6A88B87FDF9DCCA05087AE67F6E0135EEBEB28F4E4537378A1B6F6957BC9B29A` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
