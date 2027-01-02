# 精粤 JGINYUE X99M GAMING D4/ARGB V3.1 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-MGD4A-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `MGD4AZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `MGD4AZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `MGD4AZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `MGD4AZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `MGD4AZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `MGD4AZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4-ARGB/Jingyue-X99M-GAMING-D4-ARGB-flash-kit.zip)

> [!WARNING]
> **✅ 社区已实测**：GitHub 玩家 [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) 实测打卡（`E5-2690 v3` + 2×8GB DDR4-2400（DIMM_B1 / D1）+ Intel Arc A770，Windows 11 26200 UEFI，使用版本：甜点预设版 / `_DEF` 兼容默认版）：正常点亮，满载实测全核 3.5GHz（% Processor Performance 134.6%），GPU-Z Resizable BAR 已启用；刷后副作用：RAPL 功耗读数异常（PKG 1.5W / DRAM 7.7W）、PawnIO 读 MSR 报 `0xC0000096`。另感谢 QQ 群友 **精粤X99 GAMING D4/ARGB E5 1650V3** 协助完成 **`E5-1650 v3` 不锁倍频超倍频**实机测试与验证！本固件已通过全部静态结构与校验检查（`x99_rom_inspect verify`、`x99_bios_localize verify`、`audit-ffs`、`UEFIExtract` 0 告警），刷前请先备份原机 BIOS。
>
> **适用范围红线**：请核对 PCB 丝印为精粤 X99M GAMING D4/ARGB V3.1（DDR4，$FID=X9MPA005，2026-01-13，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI）；严禁与 DDR3 版 X99M GAMING D3/ARGB (X9MPS007) 或旧版 X99M GAMING D4 混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99M GAMING D4/ARGB V3.1
- **`$FID` / BIOS 日期**：`X9MPA005` / `2026-01-13`
- **南桥 / ME**：C612 (SPS 3.1.3.72, PCHSTRP0=0x41209783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17EC` / `0x7E`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **归档底包**：`原厂底包/X9MPA005.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.6 动态全核睿频 + 三路负压（自动识别不锁倍频 XE / 16xx v3 直接接管 `MSR 0x150` 超倍频、固定电压 Override 与 `[+]`/`[-]` 偏移，`Core Max OC Ratio = 0` 时保留分核 `XE 倍频限制`；支持 `MSR 0x601 <= 2040` 电流上限钳位与 `SmOcSnap` 56B 快照；甜点预设版默认 `C0/C1`、`PL1 Tau = 56s`、Core `-30 mV` / CLR `-20 mV` / SA `0 mV`，偏移符号默认 `[-]`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` v5.6 S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（强制解除 `FormId: 0x1` 中 `OverClocking Feature` / `FormId: 0x3F0` 的 `SuppressIf` 隐藏限制，并开放 `Memory Timings` 等隐藏项）
- 甜点预设版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `MGD4AZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `FE3380A897BDF071A6128D9CB38ECCE9` | `521A2DAC03006FD3B80F73F7007A5D383E15254BA6B026C14D1F1A865A74F5F2` |
| `MGD4AZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `93AFBFDBD9CF2659DCF268EA4E96CF38` | `EA3EC110616425DA8FDC2F3CE7DCFC744A7668DF1A003BA70EF1ACF89B85B7CB` |
| `MGD4AZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `150E7FF16666C0AA36EA5935B292309C` | `40C9C468FE01DCA4CE3166195119F3A448F8448A30903F98D8144853999A5B2D` |
| `MGD4AZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `48C5D8DCF0BD24D367B586E4DCBCF4CF` | `4865811ED9E2C1106C2693C0E4F9B845E3EC8C6D376D2BBEDD2FD190AA225DCF` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
