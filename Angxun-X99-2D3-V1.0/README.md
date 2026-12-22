# 昂迅 ANGXUN X99-2D3 V1.0（双路 · 早期修订版）— SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-2D3V10-v5.4`）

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
- **双路伴随驱动**：`X99MpAll` v5.4 (`425CA10D`)，DXE 期在 `ExitPmAuth` 前同步 Socket 1+
- **归档底包**：`bak/X92D3002.bin`（16 MB，`MD5=8542F9ABE86B5A0EC306FFDE0F2CE8B1`）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `2D3V10ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `82E69B581FEF0D7022F61AF26437B068` | `73F10999A8B6ECB41C28DA73E9E66AD441C30A2395059272494305DC0A375547` |
| `2D3V10ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `A7507759E7E76F99AE696E71364B9FA1` | `8807FDE30F7D64654763E1F3D8FEFAA68A4C2B1B0AD63CE32B72A2F8BF08C448` |
| `2D3V10ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `5D656256F13153F9F1B5A04401EF2274` | `923A29D60561DBF094DE43892994674C02B6E396265D4A7EB5A0CA35153B104D` |
| `2D3V10ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `94D66B984E8FF9988787514115E7890D` | `6DC618E6F1D2A376E0C73AC81E3730051D42FFFC5D5A86F568CB9B5F9E56A0B5` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
