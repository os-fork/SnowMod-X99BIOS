# 科脑 / 巨械师 X99Z V102（`C612RD25` 批次）— SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99Z25-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `X99Z25ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `X99Z25ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `X99Z25ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `X99Z25ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `X99Z25ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `X99Z25ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建、`UEFIExtract`、LZMA 回环、四重默认与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **南桥实证与禁刷红线**：虽然底包/型号包含 `C612` 字样（来自夸克网盘奶昔改版 `X99ZV102奶昔版C612RD25.ROM`，`$FID = C612RD25`，SMBIOS `MACHINIST / X99Z V102 / iEngineer / C612RD25 / 07/14/2023`），但经前 8 MB IFD/ME 实证确认其南桥实为 **非 C612 8 系桌面拆机桥 `ME 9.1.37.1002`（`PCHSTRP0 = 0x8020D783`）**，且与仓库既有旧版 [`Koenao-X99Z-V102`](../Koenao-X99Z-V102/README.md)（`C612RD24R.BIN` / `$FID = C612RD23` / `2020-11-02`）前 8 MB 差异达 **`45,440` 字节**，**严禁跨批次混刷**！

## 原厂底包基线
- **主板型号**：科脑 / 巨械师 MACHINIST X99Z V102（`C612RD25` 批次，`iEngineer`）
- **`$FID` / BIOS 日期**：`C612RD25` / `2023-07-14`
- **南桥 / `PCHSTRP0`**：**非 C612 8 系桥**（`ME 9.1.37.1002`，`PCHSTRP0 = 0x8020D783`；并非正统 C612 SPS）
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `FV0=0x72`（`9221315B` 嵌套 `0x80`，已按偏移分别同步）
- **ReBAR 方案**：已移除原包残留外挂 `ReBarDxe`（`A8EE1777-A4F5-4345-9DA4-13742084D31E`，已彻底移除并并入重打包后的 `PAD`），同源移植 [`Koenao-X99Z-V102`](../Koenao-X99Z-V102/README.md) 原生 `PciBus`（`69,440 B`，原厂 `68,704 B` `d5d6c8a7` 100% 同源），绑定 **`大于 4G 地址解码`（`Setup[0x3A]`）**
- **S3 睡眠**：甜点预设版默认启用 S3（`ACPI Sleep State = S3`），配套 `A134S3Pei v5.6`
- **开机 Logo**：已替换为定制静态 `brand_logo.bmp`（`1200×900` 8bpp，`7BB28B99`，MD5 `59507b568517b6e677728fc02dfcd5db`）
- **归档底包**：[`原厂底包/C612RD25.ROM`](原厂底包/C612RD25.ROM)（16 MB）

## 主要特性
- 精准移除 `0x306F2 (rev 0x49)` 微码，保留 `0x306F0`、`0x306F1`、`0x406F0` 与 E5 v4 `0x406F1 (0xB000040)`；`MPDT` 严格锁定 `ffs_end - 0x10` 并同步更新 `FIT`；重建纯净激活单 `StdDefaults` `FV[0]` 清除旧机脏尾节点
- 注入 `A134C001 v5.6` 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd = Enabled / Auto`、`PL1 Tau = 56s`、`C0/C1`）+ `PpmInitialize` 三点防覆写 + `A134S3Pei v5.6`
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature 0x03F0`、`Page Policy 0x007D`、`Memory Training 0x007E`、`XE Ratio Limit 0x0381`、`PP0_CURT_CFG_CTRL_MSR 0x03A3`；`Form 0x0081` 原厂已开放）
- 甜点预设版四重默认存储全量同步（`FV0 StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`），同步产出原版默认 `*_DEF` 伴随版
- 双语专业汉化 & `SimSun 16px` 点阵字库（`904` 字形、`0` 缺字、`0` 黑名单命中）+ `AMITSE` 顶底栏与 `SnowModBrandDxe v5.6` 品牌标识 + 定制 `brand_logo.bmp`

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认已开启 `PL1 Ovrd = 启用`（`PL1/PL2 = Auto`，按 CPU 出厂熔丝 TDP `1.2x/1.4x` 运行）、`PL1 Tau = 56s` 与 `Core -30 mV / CLR -20 mV / SA 0 mV`。若主板供电散热较弱或无风道直吹，请改刷 `_DEF` 或手动调回 `PL1 Tau = 1s`。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `原厂底包/C612RD25.ROM` | 参考底包 16MB（奶昔版 `C612RD25`） | `16,777,216` | `796BEADDA4430C5F8FC50405F3426A2B` | `01FED5CB74FADFA5C20A184833DDA41B1CCDEA77D03155E75FE11035BA188177` |
| `X99Z25ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `01A4DFBE6C76C1BD6C1E4B7C77E04288` | `489210FF685234FB3041B027C5CC81D8E27337574D5DCD82FACBCBF72C2F4D47` |
| `X99Z25ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `216B7A91C7CB79274C7DC2CED10FCC99` | `ECBA718882B6A12774AE86F61D27B73674F3D67753F5A4C6C4DB62152169E691` |
| `X99Z25ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `AB0014329C753A53EF4F8325ACBE8BC1` | `9515776421352B7CEAA76E9D15DD8BF08BF272719CC113DB03D08F8786F07188` |
| `X99Z25ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `909B651745DBB38139AA70243CD1BA1E` | `C079E755ED7EFBD13069CE24CAD53684BBB2331ACEE3F9EE5B0EBA1F0B3550AD` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
