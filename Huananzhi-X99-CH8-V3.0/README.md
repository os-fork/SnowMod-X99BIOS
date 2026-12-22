# 华南金牌 HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99CH8-v5.1`）

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CH8-V3.0/Huananzhi-X99-CH8-V3.0-flash-kit.zip)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为华南金牌 X99-CH8 V3.0（DDR4，`$FID=G3X99018`，2022-08-27，8系桥 / `ME 9.1.40.1000`，AST2300/2400 兼容，16MB SPI）；严禁与 `X99-TF`/`T8`/`F8`/`BD4` 等混刷！

## 原厂底包基线
- **主板型号**：华南金牌 HUANANZHI X99-CH8 V3.0（AST2300/2400 兼容）
- **`$FID` / BIOS 日期**：`G3X99018` / `2022-08-27`
- **南桥 / ME**：8系拆机桥 (`ME 9.1.40.1000`, `PCHSTRP0=0x20D483`)
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x53`
- **归档底包**：`bak/99CH8.bin`（16 MB，`MD5=883D45E515E0943243C78C9124ADD022`）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.1 动态全核睿频 + 三路负压（默认偏移 `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` 开启、`CSM` 关闭、`Storage/Video/Other PCI OpROM = UEFI`、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `AMITSE` 硬编码顶/底栏原位覆写 + `SnowModBrandDxe` (`5A90D301`) + `SnowModGopLogoDxe` (`5A90D302`) 自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（904 字形，**0 缺字**）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CH8ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `3886669F03287ED79E52A42F6810031D` | `8E614E644A0D63D470EC619233CC62633A0534855DD172CA68BA7C3023DFB992` |
| `CH8ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `EE2C7F3250125D55142A53F0385D27E2` | `6861AE0DD7F5DE551E4EEFF5E81E34E74E18BE1C01C1223FA5313E4C47262CC6` |
| `CH8ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `A27247497F2B86016AE21CDAE5FBF18A` | `CC2C522997A893B1B693614D7277484D1DBE9266DCCDD15C7B5C8E3439634042` |
| `CH8ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `C0AC6F87E23DB281A458489906DE2BA4` | `00C40E4BBBF4300B571ABE2A0ECC77CD0B360541DA6E1CFD107056A7EA4B093D` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
