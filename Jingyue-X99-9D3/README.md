# 精粤 JGINYUE X99-9D3 V1.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-J9D3-v5.6`）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `J9D3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `J9D3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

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
- **归档底包**：`原厂底包/X99D3003.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.6 动态全核睿频 + 三路负压（甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `J9D3ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `B9E7A5E6616064D0DB2A49FDC0B45918` | `D14C7C22394871E1CF8979FD79AF160A0FC0F610478CF17413ED986742D068FF` |
| `J9D3ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `E1D12AFF76F7F0A8BE3E5CB8CEEF7E0D` | `824420E40AA1DC0A974F9C74CCC217E7EF28DBA1AAA9F298FDEA51589DD66517` |
| `J9D3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `BD78DF922E34DCD6A65DE75904C6E21E` | `438E9EB883CBD9720CC006946F7039F67BB90F6F017347B47DBFB6C991B09A20` |
| `J9D3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `A4E0F5104831556852E874687940B0B4` | `185BCF3D0FDCB820E978792C881B2710385DBE41200C70D627B183C5F15A6433` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
