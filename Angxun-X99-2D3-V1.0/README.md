# 昂迅 ANGXUN X99-2D3 V1.0（双路 · 早期修订版）— SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-2D3V10-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `2D3V10ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `2D3V10ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `2D3V10ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `2D3V10ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `2D3V10ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `2D3V10ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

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
- **双路伴随驱动**：`X99MpAll` v5.6 (`425CA10D`)，DXE 期在 `ExitPmAuth` 前同步 Socket 1+
- **归档底包**：`原厂底包/X92D3002.bin`（16 MB，`MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `9C9727C79D382D8987B9CDC1C6998A2D` | `85564AEBF506195702523A26039D0FD2216D883E7DAA31A79CF522F1B8FFCDCD` |
| `2D3V10ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `7C0D2F4A7071A8300806D1C3F6FB0BE4` | `D383564EC11E029E26F229402DECB5112A02E29873ED683C42225F9086FC523D` |
| `2D3V10ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `D12AB49CD095FDA0762A172F7C1CAD16` | `3C393903CC22A0FC670331CE09A2BE23A96F1C87E2BD5E27185D60BFAA9A219C` |
| `2D3V10ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `53FAC29CCCFC298680A39F2117332A74` | `0199B34713798AF3C32A9E96CF5D6AB18E02BB2B2EFD1E53FE792ECDE5485026` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
