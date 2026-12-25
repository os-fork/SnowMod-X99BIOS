# 火神革命 HSGM X99-PF4 — SnowMod-X99BIOS v5.5

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `PF4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `PF4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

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
- **微码、鸡血调压与品牌汉化**：移除 `0x000306F2` 微码（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 与 `FIT`）；注入 `A134C001` v5.5 + `PpmInitialize` 三点防覆写 + `A134S3Pei`（甜点版默认开启 S3）；四重默认同步（含 `FV0`/`FV1` 双区同步）并附全量原厂默认 `_DEF` 版；`AMITSE` 顶底栏 + `SnowModBrandDxe` (`5A90D301`) + `SnowModGopLogoDxe` (`5A90D302`)；`SimSun 16px` 双语汉化（900 字形，0 缺字）。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `PF4ZH.ROM` | 16,777,216 B | `e315065a75b120b7bfbfa2c16267d24c` | `0873bc874ecd1a022c5aa3e43b6c693a801e6ed0dbd0f80b166a9cf5542daa3d` |
| `PF4ZH_8M.bin` | 8,388,608 B | `7a2759186f0e7d637c7508b583859cb6` | `679fd61e5c5f60ff67c137896f09b0d8fac7cc2f996868416066b7ef3a17f60b` |
| `PF4ZH_DEF.ROM` | 16,777,216 B | `00cacd46fae954a9110340529271c3e8` | `2b9077950d9155510a92b511bea1a0c2daf8ef9d06275df16359f6f4bb2fb45f` |
| `PF4ZH_DEF_8M.bin` | 8,388,608 B | `c9c04ae2a266857947f3f6bf0bede450` | `b3167fab8b7bd6cb5f1a3e22c7625afbb426127bc2a1e24e4e5697bdb5f0c82c` |

## 4. 刷写说明

- **防混刷提示**：请确认主板为 **火神革命 X99-PF4**（DDR4，`$FID=G3X99911`），切勿与 `X99-S680` (`FLX99011`) 或其他品牌 X99 混刷。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat`（带备份）或 `X_DOS_NOBACKUP.bat`。
- **编程器**：使用编程器整片写入 16 MB `PF4ZH.ROM`（或 `PF4ZH_DEF.ROM`），刷后断电清 CMOS。
