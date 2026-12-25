# 华南金牌 HUANANZHI X99-CH8 V3.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99CH8-v5.5`）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `CH8ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `CH8ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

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
- 注入 `A134C001` v5.5 动态全核睿频 + 三路负压（甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` 开启、`CSM` 关闭、`Storage/Video/Other PCI OpROM = UEFI`、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `AMITSE` 硬编码顶/底栏原位覆写 + `SnowModBrandDxe` (`5A90D301`) + `SnowModGopLogoDxe` (`5A90D302`) 自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（904 字形，**0 缺字**）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `CH8ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `470CD1890BBB078183324595DCF58F69` | `02432A49B6165217C5238EA4F6735E247FD5626199FE997676BDBE61B67172D8` |
| `CH8ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `78E1E64B22EE4EF3DF9424BEC447A157` | `13F14977C108E4DE51CB59B353C6CA54337BBA94216992BAAA9AD1284DB9B8AD` |
| `CH8ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `A92DF3A9BD9A571F18F62FA61C2FB594` | `4F5B9317502CA614F16B51A21D15B21F8B86FF56A926E2DF4BB2A51A3328F657` |
| `CH8ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `FA9F9B71136FCD80FA7434EF55DE7BDA` | `2F84D120FCEFCFA2D75F4EFEEB606B00093EAFB70E93879F5940AF5008C05CD4` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
