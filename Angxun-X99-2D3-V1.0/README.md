# 昂迅 ANGXUN X99-2D3 V1.0（双路 · 早期修订版）— SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-2D3V10-v5.5`）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `2D3V10ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `2D3V10ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.0/Angxun-X99-2D3-V1.0-flash-kit.zip)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已通过全部静态结构与双路驱动审计（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs 425CA10D/5A90D301/5A90D302`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为双路 X99-2D3 V1.0（早期修订版，DDR3，`$FID=X92D3002`，2025-05-06，正统 C612 / `SPS 3.1.3.72`，16MB SPI）。与仓内 [`Angxun-X99-2D3`](../Angxun-X99-2D3/README.md)（V1.02 修订版，`$FID=X92D3006`，`2026-07-08` 干净官网包）同属双路 X99-2D3 系列，两版前 8MB IFD/ME 完全相同，仍建议优先按 PCB 丝印与原厂 `$FID` 对号刷写，切勿盲目混刷！

## 原厂底包基线
- **主板型号**：昂迅 X99-2D3 V1.0（双路 Socket 0/1，早期修订版）
- **`$FID` / BIOS 日期**：`X92D3002` / `2025-05-06`
- **南桥 / ME**：C612 (`SPS 3.1.3.72`, `PCHSTRP0=0x41209783`)
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`（双 NVRAM `FV[0]`/`FV[1]`）
- **双路伴随驱动**：`X99MpAll` v5.5 (`425CA10D`)，DXE 期在 `ExitPmAuth` 前同步 Socket 1+
- **归档底包**：`bak/X92D3002.bin`（16 MB，`MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `1B5C50FB17916AD0F3C2C7DE86D07541` | `91F8EA0B7C56CE5428DDE68F3E36193F79557FCDB84C363EE4987D21B396621F` |
| `2D3V10ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `129AB27087806E00A13E4D41FBF6E170` | `92C6300FAE5906494EA5162627299551F5AE601B31FD63443C49251616617B99` |
| `2D3V10ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `91F62D432695D32D5ABFA5CF0BD44B1B` | `E2873AA7AE552B655B3945F69617B94A070737DAE8E2C13F6CB5AF5CCB860FAF` |
| `2D3V10ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `15D8CD8BC8E8EC4B8747A283C1ED7E5E` | `338E4E73F82E3462C8E6B5A120E753C3D28F5657EECB8834F68ABE791506FEA1` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
