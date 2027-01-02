# 华南金牌 X99-AD4 V2.0 / V2.2 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-AD4V20-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `AD4V20ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `AD4V20ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `AD4V20ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `AD4V20ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `AD4V20ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `AD4V20ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建、`UEFIExtract`、LZMA 回环、反汇编重定位、四重默认与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：基于华南官网 [`X99-AD422-12-8.rar`](https://huananzhi.com/attach/Drive/X99-AD4Drive/X99-AD422-12-8.rar)（`X99-AD4 22-12-8 图形LOGO ALC897/AD4V22.bin`，SMBIOS `HUANANZHI / X99-AD4 / V2.2 / HNZ-202212082022 / 12/08/2022`，`$FID = X9AD4008`，正统 C612 服务器南桥 `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`，`NCT5532D`，DDR4，16MB SPI）。严禁与 V2.3 (`X9AD4010`，请使用 [`Huananzhi-X99-AD4-V2.3/`](../Huananzhi-X99-AD4-V2.3/README.md)) 或 DDR3 版 `X99-AD3` / `AD3 V3.0 (X9AD3010)` 混刷！

## 原厂底包基线
- **主板型号**：华南金牌 X99-AD4 V2.0 / V2.2（`ALC897` 图形 LOGO 版）
- **内存类型**：`DDR4`
- **`$FID` / BIOS 日期**：`X9AD4008` / `2022-12-08`
- **南桥 / `PCHSTRP0`**：正统 C612 服务器南桥（`SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`）
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x7D`
- **ReBAR 方案**：同源移植自 [`Huananzhi-X99-AD4-V2.3`](../Huananzhi-X99-AD4-V2.3/README.md) 原生 `PciBus`（`69,312 B`），已逐指令反汇编重定位 `Setup` 缓冲长度（`0x7E → 0x7D`）、`IntelSetup` 缓冲长度（`0x17EC → 0x17CB`）及 33 处 `Setup` 偏移，并将 ReBAR 绑定联动至 **`大于 4G 地址解码`（`Setup[0x48]`）**（免运行 `ReBarState.exe`，无独立 ReBAR 选项属正常设计）
- **S3 睡眠**：甜点预设版默认启用 S3（`ACPI Sleep State = S3`），配套 `A134S3Pei v5.6`
- **开机 Logo**：已替换为定制静态 `brand_logo.bmp`（`1200×900` 8bpp，`7BB28B99`，MD5 `59507b568517b6e677728fc02dfcd5db`）
- **归档底包**：[`原厂底包/AD4V22.bin`](原厂底包/AD4V22.bin)（16 MB）

## 主要特性
- 精准移除 `0x306F2 (rev 0x3D)` 微码，保留 `0x306F1 (0x80000013)`、`0x406F0` 与 E5 v4 `0x406F1 (0xB000038)`；`MPDT` 严格锁定 `ffs_end - 0x10` 并同步更新 `FIT`
- 注入 `A134C001 v5.6` 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd = Enabled / Auto`、`PL1 Tau = 56s`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei v5.6`
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature 0x03F0`、`Page Policy 0x007D`、`Memory Training 0x007E`、`XE Ratio Limit 0x0381`、`PP0_CURT_CFG_CTRL_MSR 0x03A3`），补入 `Form 0x0081` `内存时序与电压手动调节` 入口并同步 `$SPF`（含 `CONTROL_INFO` / `PageParentID` / `IfrInfo` / 指针平移）
- 甜点预设版四重默认存储全量同步（`FV0 StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`），同步产出原版默认 `*_DEF` 伴随版
- 双语专业汉化 & `SimSun 16px` 点阵字库（`922` 字形、`0` 缺字、`0` 黑名单命中）+ `AMITSE` 顶底栏与 `SnowModBrandDxe v5.6` 品牌标识 + 定制 `brand_logo.bmp`

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认已开启 `PL1 Ovrd = 启用`（`PL1/PL2 = Auto`，按 CPU 出厂熔丝 TDP `1.2x/1.4x` 运行）、`PL1 Tau = 56s` 与 `Core -30 mV / CLR -20 mV / SA 0 mV`。若主板供电散热较弱或无风道直吹，请改刷 `_DEF` 或手动调回 `PL1 Tau = 1s`。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `原厂底包/AD4V22.bin` | 原厂参考底包 16MB | `16,777,216` | `F5D6FD173882CA8C9E21EEF328D218A8` | `6B1DAC0A3B1879977E692FE2ABF55583266774FF5F99C73BE88EA273E8001EE8` |
| `AD4V20ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `35511A106F8295DE6D799479E20E18B5` | `9C545B699CB43D513B6CC3DFA1F3EAF597D06D3A5616B75B7F4369E72A2B040B` |
| `AD4V20ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `ECAC5F469D3402F9A6E60867E5904669` | `C5DA27F58D5BFD6D2A600A4B601D33785721C0BE164B712BC64DEB04C768E7CA` |
| `AD4V20ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `D5CAC0CF1535FB7BBF349CA650BDB9EC` | `707CAC45483EC4386C4DC4464FB37343C69EE2032223F4A5F96AA0A4D5E54722` |
| `AD4V20ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `666432A88BED937B343F513669E4655B` | `78AA3B9F2B71AD0AB723C763FAEA6FBADEBE9F798CFBCD5580526F8E276FB675` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
