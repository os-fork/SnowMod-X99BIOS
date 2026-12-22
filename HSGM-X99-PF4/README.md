# 火神革命 HSGM X99-PF4 — SnowMod-X99BIOS v5.4

> ⚠️ **未实机测试**｜对应需求：[Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68)。欢迎刷写实机后反馈 ECC、CR 时序调节与 ReBAR 实测情况。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 火神革命 (HSGM) X99-PF4（DDR4，单路） |
| `$FID` | `G3X99911`（与 `HSGM-X99-PF7`、`HSGM-X99-YF3` **同属共享 FID 组**） |
| 原厂 BIOS 日期 | `06/28/2021` |
| 原厂镜像 | `bak/HSGM_PF4.rom`（16 MB，`MD5=83718488426e0e1669e29e1056406b37`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂 |

## 2. 针对 Discussion #68 诉求的专项修复与特性

- **解锁“内存时序 CR 锁定 3T”与完整时序/电压调节（含 2026-12-22 底层 `UncoreInitPeim` 修复）**：除补插 `Form 0x0004 → Form 0x0081`（内存时序与电压手动调节）入口并同步 `$SPF`（2,112 处偏移指针 + `CONTROL_INFO` + `PageParentID`）外，进一步反汇编定位到**原厂 `UncoreInitPeim`（`0x8E261`）硬编码 `mov byte ptr [esi+0x3d5], 3`**（无视菜单设定强制 3N）。现已通过 `.text` 尾部 `0x926C0` Trampoline 补丁（**方案 B**）动态读取 `IntelSetup+0x1245`：**`自动 (0)`（或非法值 `>3`）仍安全回退 `3N` 保底兼容；手动选择 `1N / 2N / 3N` 真正按设定生效**。
- **ECC 校验支持说明**：原厂 `Platform` IFR 中已包含 `ECC Support` (`VarOffset: 0x11FF`，默认 `2=Auto`)、`IIO IRP0/IRP1 wrcache uncecc/correcc error` 及 `CECC WA Control`，未被 `SuppressIf` 锁死。若需强制启用，可在 **内存配置 → ECC 校验支持 (ECC Support)** 中由 `Auto` 切换为 `Enable`（须 CPU 与内存条本身同时支持 ECC 才会实际生效）。
- **移植同源原生 Resizable BAR**：`PF4` 原厂 `Setup`（`0x53`）、`Platform`（`637,600 B`）、`PciBus`（`68,800 B`）与 `HSGM-X99-YF3` 逐字节完全一致。本固件已移植经过验证的同源原生 ReBAR `PciBus`（`69,440 B`，反汇编确认缓冲 `0x53`、`Above 4G` 与 `ReBAR` 策略均精确绑定至偏移 `0x1E`），甜点版默认开启。
- **微码、鸡血调压与品牌汉化**：移除 `0x000306F2` 微码（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 与 `FIT`）；注入 `A134C001` v5.4 + `PpmInitialize` 三点防覆写 + `A134S3Pei`（甜点版默认开启 S3）；四重默认同步（含 `FV0`/`FV1` 双区同步）并附全量原厂默认 `_DEF` 版；`AMITSE` 顶底栏 + `SnowModBrandDxe` (`5A90D301`) + `SnowModGopLogoDxe` (`5A90D302`)；`SimSun 16px` 双语汉化（900 字形，0 缺字）。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `PF4ZH.ROM` | 16,777,216 B | `c1cbfbc5cb0e969523f2e4035178fb17` | `5b86787bcfb60952d93586a3d6ea36f933a154e8cce3659f85f97d69c88ac88c` |
| `PF4ZH_8M.bin` | 8,388,608 B | `d0ecaac10e377d8c281f011b9eda6806` | `8c2bedbca0de47c18639623bc92a4bfd5e235367ff0aaa33e3932224287fa53b` |
| `PF4ZH_DEF.ROM` | 16,777,216 B | `5c30f1a5534d69c8d31d1349f3c6339f` | `ae96f2753530127ac1b65b06fdba03b04df733f4ca37bbeb19f5f3176267b9b1` |
| `PF4ZH_DEF_8M.bin` | 8,388,608 B | `72b206d4a2eb8a53f206cd1dac80cabf` | `61b78a0fa718b36195fb6507a0d71845554c6d532cec8d337368c45e75c2470e` |

## 4. 刷写说明

- **防混刷提示**：请确认主板为 **火神革命 X99-PF4**（DDR4，`$FID=G3X99911`），切勿与 `X99-S680` (`FLX99011`) 或其他品牌 X99 混刷。
- **Windows 刷写**：以管理员身份运行 `FLASH_WINDOWS_PF4_BIOS_ONLY.bat`（仅刷 BIOS 区，推荐）或 `FLASH_WINDOWS_PF4_FULL.bat`。无 UEFI GOP 的老显卡请选择 `_DEF` 版本。
- **DOS 刷写**：使用 `X_PF4.bat`（带备份）或 `X_PF4_NOBACKUP.bat`。
- **编程器**：使用编程器整片写入 16 MB `PF4ZH.ROM`（或 `PF4ZH_DEF.ROM`），刷后断电清 CMOS。
