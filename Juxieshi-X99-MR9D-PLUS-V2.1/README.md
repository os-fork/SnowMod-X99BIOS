# 巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897) — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-MR9DP21-v5.6`）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `MR9DPZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `MR9DPZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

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
- **归档底包**：`原厂底包/X9D48002.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3D` 微码，保留 `0x306F1:0x80000013`、`0x406F0:0x14`、`0x406F1:0xB000038`；注入 `A134C001` v5.6 动态全核睿频 + 三路负压（甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 启用、C0/C1 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR（绑定 `Above 4G` 偏移 `0x48`），清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `微码开关工具.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MR9DPZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `F34255595905D7967465341935DDDC5E` | `D1630A4B13F6578980B69CC0D563D28A401881E5F085F9C1BBA41F03CAF289C9` |
| `MR9DPZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `521617D3BC9A6040D57854EC4A52A0D0` | `F88A686B27D85DBC20D7FB4071946E74CA49ECD439710ACB6EFD2E1CAD0B8DFE` |
| `MR9DPZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `E13FB1BCE2604A484A8349A348A1FA85` | `036009D5A4995EF9899BCED446A801BCCA61278304E3E1FD72C1A955506AD134` |
| `MR9DPZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `5B9217650388115161D5F3BEB973526F` | `0729370583F2BCCCEF0101C4AB01556F57BD2F6FC2EB21721087A9834D93C276` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
