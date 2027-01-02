# 爱国者 aigo X99M D3 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-AGMD3-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `AGMD3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `AGMD3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `AGMD3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `AGMD3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `AGMD3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `AGMD3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建、`UEFIExtract`、LZMA 回环、四重默认与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为 **爱国者 aigo X99M D3**（DDR3，`$FID = A99M4301`，SMBIOS `aigo / X99M D3 / V1.0 / 11/21/2023`，非 C612 8 系桥 `ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`，16MB SPI）；严禁与 C612 南桥的 `X99-D3MAX (X9MD3001)`、`X99M D4 MAX (X9MDM001)` 或 `X99L D3 (AGX99111)` 混刷！

## 原厂底包基线
- **主板型号**：爱国者 aigo X99M D3（V1.0）
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`A99M4301` / `2023-11-21`
- **南桥 / `PCHSTRP0`**：非 C612 8 系桥（`ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`）
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x56`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR（`Setup[0x1D]` / `Setup[0x1E]`）
- **S3 睡眠**：原厂 `Setup` 菜单仅暴露 `禁用挂起 (0x00)`，保留原厂 `0x00` 默认值；已配套 `A134S3Pei v5.6`
- **开机 Logo**：已替换为定制静态 `brand_logo.bmp`（`1200×900` 8bpp，`7BB28B99`，MD5 `59507b568517b6e677728fc02dfcd5db`）
- **归档底包**：[`原厂底包/aigox99md3.rom`](原厂底包/aigox99md3.rom)（16 MB）

## 主要特性
- 精准移除 `0x306F2 (rev 0x43)` 微码，保留 `0x306F0`、`0x306F1`、`0x406F0` 与 E5 v4 `0x406F1 (0xB000036)`；`MPDT` 严格锁定 `ffs_end - 0x10` 并同步更新 `FIT`；重建纯净激活单 `StdDefaults` `FV[0]` 并擦除原厂脏 `FV[1]`
- 注入 `A134C001 v5.6` 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd = Enabled / Auto`、`PL1 Tau = 56s`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei v5.6`
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature 0x03F0`、`Page Policy 0x007D`、`Memory Training 0x007E`、`XE Ratio Limit 0x0381`、`PP0_CURT_CFG_CTRL_MSR 0x03A3`），补入 `Form 0x0081` `内存时序与电压手动调节` 入口并同步 `$SPF`（含 `CONTROL_INFO` / `PageParentID` / `IfrInfo` / 指针平移）
- 甜点预设版四重默认存储全量同步（`FV0 StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`），同步产出原版默认 `*_DEF` 伴随版
- 双语专业汉化 & `SimSun 16px` 点阵字库（`907` 字形、`0` 缺字、`0` 黑名单命中）+ `AMITSE` 顶底栏与 `SnowModBrandDxe v5.6` 品牌标识 + 定制 `brand_logo.bmp`

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认已开启 `PL1 Ovrd = 启用`（`PL1/PL2 = Auto`，按 CPU 出厂熔丝 TDP `1.2x/1.4x` 运行）、`PL1 Tau = 56s` 与 `Core -30 mV / CLR -20 mV / SA 0 mV`。若主板供电散热较弱或无风道直吹，请改刷 `_DEF` 或手动调回 `PL1 Tau = 1s`。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `原厂底包/aigox99md3.rom` | 原厂参考底包 16MB | `16,777,216` | `3FFE9512B6C8879A4BF4AC3B7A1B4375` | `3CC973CDF9DAC815E350CB205C795227943ECB8F881CC762E574509896E75B65` |
| `AGMD3ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `035B0F819520925FCB167785F9078A64` | `C7FACF3E055B8BF33B7DFFBC85399D6953585C79623A4A8F1356F0EC0D3A7925` |
| `AGMD3ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `4E992915734C03049D98600693082E7D` | `25D4F4A5BBE9D03D908AAAC6CE67FA12D3AD297F1D08FEDE88CB4BFEB6FAF2AE` |
| `AGMD3ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `02DE73C78194F1E7D5D9BC4BC4FB4501` | `72A70AC79930E5F3993C55155BC13FCE67CF22762F0300F430001CC35C2FF7D2` |
| `AGMD3ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `18D98F4EFDDFB9444ADEF4DE1713E7B7` | `304D5DFC9ABFBD796A1D969565382BE2D269213C99EE9F97404C56EBF709ED7C` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
