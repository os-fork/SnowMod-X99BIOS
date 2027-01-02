# 华南金牌 HUANANZHI X99-TF V7.0 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-TFV70-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `TFV70ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `TFV70ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `TFV70ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `TFV70ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `TFV70ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `TFV70ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V7.0/Huananzhi-X99-TF-V7.0-flash-kit.zip)

> [!NOTE]
> **✅ 社区已实测**：本固件已由抡锤者论坛网友 [Pitt](https://lcz.me/topic/3799/16) 上机实测通过并协助验证开机 Logo 修复（静态结构、字库与 `UEFIExtract` 0 告警校验均已通过）；刷前仍请先备份原机 BIOS。

> [!WARNING]
> **适用范围红线**：请核对 PCB 丝印为华南金牌 X99-TF V7.0（$FID=HN368206，2026-09-11，8系桥 / ME 9.1.40.1000，16MB SPI）；严禁与同 FID 的 X99-T8 V7.0 或旧版 TF V1.0/V3.0/V6.0 混刷！

## 原厂底包基线
- **主板型号**：华南金牌 HUANANZHI X99-TF V7.0
- **`$FID` / BIOS 日期**：`HN368206` / `2026-09-11`
- **南桥 / ME**：8系拆机桥 (ME 9.1.40.1000, PCHSTRP0=0x20D483)
- **Super-I/O**：`NCT6796D`
- **`IntelSetup` / `Setup`**：`0x17A4` / `0x70`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **归档底包**：`原厂底包/99tfv70.bin`（16 MB）

## 主要特性
- 精准移除 Haswell-EP `0x306F2` 微码（保留 `0x306F1` / `0x406F0` / E5 v4 `0x406F1` 与 `MPDT` 末尾锁定，同步更新 `FIT`）
- 注入 `A134C001` v5.6 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 唤醒恢复
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点预设版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、`S3` 开启、`C2` 节能、`MemTest` 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- `SnowModBrandDxe`（`5A90D301`）+ `SnowModGopLogoDxe`（`5A90D302`）自适应开机 Logo + 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `TFV70ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `33D7570DB38F4F128FF8CBBBE820203F` | `CDFFE547156CC433C828775AE18B4B06CD49823A9A7E5A85B12DE92DB00DCF33` |
| `TFV70ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `DF48CE65D9A3818B0586D115C082653A` | `81D4B98D5F77568F38309A758B658112D90F73F7911CF78C6B9BAD8A1BB1EBFF` |
| `TFV70ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `11D839FF16B96354DD0544A6A871B518` | `53E7E8CADBDAE0C471B64C9AD2E2A1A6BD54AEFDF05F245E6B979279E2298F91` |
| `TFV70ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `F41142215EB7690C35376163FA056A0A` | `E022B61119C20CDA9137AABDA3ECDC94F2D64D5D514F8B14B5C406D927621561` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
