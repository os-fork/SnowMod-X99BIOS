# 精粤 JGINYUE X99I-SERVER — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-X99IS-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `X99ISZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `X99ISZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `X99ISZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `X99ISZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `X99ISZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `X99ISZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为精粤 X99I-SERVER（单路，$FID=X990A006，2022-04-26，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与精粤 X99M/8D3/8D4/TITANIUM 系列混刷！

## 原厂底包基线
- **主板型号**：精粤 JGINYUE X99I-SERVER
- **内存类型**：`DDR3/DDR4`
- **`$FID` / BIOS 日期**：`X990A006` / `2022-04-26`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**：`NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CB` / `0x87`
- **ReBAR 方案**：同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并重定位（`Setup=0x87`, `+7/+8`, 绑定 `Above 4G` 偏移 `0x50`）
- **S3 睡眠**：甜点预设版默认启用 S3（`ACPI Sleep State = S3`）
- **归档底包**：`原厂底包/X990A006.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x3C` 微码，保留 `0x406F1:0xB00002A`、`0x306F1:0x14`、`0x406F0:0x14`；注入 `A134C001` v5.6 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点预设版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 启用、C0/C1 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 同源移植 `F8D-V2.0` 原生 `PciBus` ReBAR 并重定位（`Setup=0x87`, `+7/+8`, 绑定 `Above 4G` 偏移 `0x50`），清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `微码开关工具.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `X99ISZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `BB3CD63BE638D9FCB4E4B35182F1CF28` | `58405CFED4D35A25D55C676358140EE26AFE729016EDCCC4FED3689B8744C284` |
| `X99ISZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `A3A59DA235FA031FF05BF9DE8F2C4E3E` | `26F9A7D2FB05653B9386938CF0507B4BB4596A4D7566A817135FF65ABF81A7BD` |
| `X99ISZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `B03CE6A2FF6B2A35AF34449BA9AD5245` | `7EAF54A54CEF2227BC1CE103C4A1D1009151796210354528F1F08F8A2911D576` |
| `X99ISZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `3BD62CD2C9E8345C9F9A57BF8C5ED5EE` | `29D26AC80F893228BB7FD298CBE8D8311BEE5974175D953687F1D610D673ADB4` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
