# 精粤 X99M-G D3/ARGB V2.2 — SnowMod-X99BIOS v5.6

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `MG3V2ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `MG3V2ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `MG3V2ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `MG3V2ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `MG3V2ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `MG3V2ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> ⚠️ **未实机测试**｜基于精粤官方压缩包 `X99M-G D3 ARGB v2.2.rar` 内“原版BIOS”制作（未采用包内旧版鸡血 BIOS），已通过 `x99_rom_inspect.py`、`x99_bios_localize.py`、`audit_dxe_driver.py` 与 `UEFIExtract_win64.exe` 全量机审。欢迎前往 [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions) 反馈稳定性与传感器/ReBAR 表现。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 精粤 (JGINYUE) X99M-G D3/ARGB V2.2（DDR3，单路；原厂 SMBIOS 标注 V2.1） |
| `$FID` | `X9MG3006`（独立 FID） |
| 原厂 BIOS 日期 | `10/31/2025`（官方压缩包内“原版BIOS”） |
| Super I/O | `NCT5532D`（含 `NCT5532D_SMF`） |
| 原厂镜像 | `原厂底包/X9MG3006.bin`（16 MB，`MD5=15f611cb6f1275bbacfe3360c303d45d`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂，与 `Jingyue-X99M-G-D4-ARGB-V2.3` / `Jingyue-X99M-D-D3` 同源 |

## 2. 魔改特性（SnowMod-X99BIOS v5.6）

- **微码与鸡血调压**：移除 `0x000306F2` 微码（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 锁定原位与 `FIT` 指针）；注入 `A134C001` v5.5 动态全核睿频与 IA/CLR/SA 负压驱动 + `PpmInitialize` 三点防覆写（`sigB`）+ `A134S3Pei` v5.5 S3 恢复（`FV[2]`）。
- **原生 Resizable BAR**：保留原厂原生 `PciBus` Resizable BAR 支持（`Above 4G` 偏移 `0x47`，`Re-Size BAR` 偏移 `0x48`），甜点预设版默认开启。
- **菜单解锁与四重默认同步**：解锁 `OverClocking Feature` (`Form 0x03F0`) 与 `XE Ratio Limit` (`Form 0x0381`)，`Memory Timings & Voltage Override` (`Form 0x0081`) 原厂已开放；甜点预设版四重同步开启 `Above 4G`、`Re-Size BAR`、`OverClocking Feature`、关闭 `CSM`、OpROM 设 `UEFI`、`Package C State = C0/C1`、`CPU C6 report = Disabled`、`PCH DMI ASPM = Disabled`、`PL1 Ovrd = Enabled`、`PL1 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、三路负压前缀 `[-]`（`Core = 30 mV`、`CLR = 20 mV`、`SA = 0 mV`）；同时提供全量恢复原厂默认值的 `_DEF` 伴随版。
- **品牌印记与专业汉化**：`AMITSE` 顶底栏 + `SnowModBrandDxe` (`5A90D301`) + 自适应 `SnowModGopLogoDxe` (`5A90D302`)；`SimSun 16px` 双语汉化（895 字形，0 缺字，含 `Above 4G` 防乱码警示）。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MG3V2ZH.ROM` | 16,777,216 B | `0cac8fd5d02eb03dc6c0f484a973eae5` | `f36e1c4269d2063f836826a2e124f3bb0a9dedcf1814ba41ab645ea5a18e6de2` |
| `MG3V2ZH_8M.bin` | 8,388,608 B | `ce8738b353b3e9378b9b97b04d989086` | `c5a58e82cf32454046e86fced2eafeea2d76f2ef47cc14e99aa9d6ce73a250d0` |
| `MG3V2ZH_DEF.ROM` | 16,777,216 B | `aaf3f18fac441d717cf8f0fa38842ac2` | `932008bd3784f8e29083f09de14c9e88892950599f023edd6817371e148380a1` |
| `MG3V2ZH_DEF_8M.bin` | 8,388,608 B | `5fbe2d3d329f5c5c8797e9b24ddceb49` | `424f6ee0c324e697d4bd8605a3f57d2e89e4d2ebb1dc70e7fb83e9f00bdd27a9` |

## 4. 刷写说明

- **防混刷提示**：请核对 PCB 丝印为 **精粤 X99M-G D3/ARGB V2.X/V2.2**（DDR3，`$FID=X9MG3006`），严禁与 DDR4 版 `X99M-G D4/ARGB V2.3` (`X99MG007`)、`X99M GAMING D3/ARGB` (`X9MPS007`) 或其他版本混刷！
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat`（带备份）或 `X_DOS_NOBACKUP.bat`。
- **编程器**：使用编程器整片写入 16 MB `MG3V2ZH.ROM`（或 `MG3V2ZH_DEF.ROM`），刷后断电清 CMOS。
