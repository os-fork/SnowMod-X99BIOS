# 科脑 KOENAO ZX-D3M V1.2 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-D3M12-v5.6`）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `D3M12ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `D3M12ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `D3M12ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `D3M12ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `D3M12ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `D3M12ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> **验证状态**：✅ 社区已实测（2026-12-30，B 站用户 **风挽寄遥舟** 实机验证通过）
>
> [!TIP]
> **社区实测通刷与跨刷经验（2026-12-30 · B 站用户 风挽寄遥舟）**
> 1. **同系 8 MB 通刷**：本板（`ZX-D3M V1.2 / 99D3M005`）与 [科脑 ZX-X99D3M V1.21](../Koenao-ZX-X99D3M-V1.21/README.md)（`99D3M006`，`2024-03-05` 较新底包）实测 8 MB BIOS 区可通刷且功能均正常。
> 2. **修复 `SYSFAN` 调速与 `EFI Shell` 缺失**：若遇到 `SYSFAN` 风扇无法调速或缺少 `EFI Shell`，实测可通过跨刷 [黑金刚 KINGBOX X99Ultra-D3](../Kingbox-X99-Ultra-D3/README.md)（`$FID = X9UD3001`，**仅刷 8 MB BIOS 区**）解决。
> 3. **安全提示**：日常仍建议优先选用匹配原板 `$FID` 的固件；跨版/跨牌刷写仅代表特定批次实测通过，不同生产批次可能存在差异，操作前请务必备份原机 BIOS、仅使用 `-bios` 刷写 8 MB 区并备好编程器，刷后断电清 CMOS。
>
> [!WARNING]
> **适用范围红线**：请确认主板为科脑 ZX-D3M V1.2（DDR3，$FID=99D3M005，2023-10-25，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与英捷 ZX-X99D3M V2.1 (9D3MR202) 或科脑其它 ZX-X99D3 型号混刷！

## 原厂底包基线
- **主板型号**：科脑 KOENAO ZX-D3M V1.2
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`99D3M005` / `2023-10-25`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**：`原厂默认`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x56`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：原厂 IFR 未暴露 S3 选项，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：`原厂底包/99D3M005.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x43` 微码，保留 `0x406F0:0x14`、`0x406F1:0xB000036`、`0x306F0:0xFFFF0017`、`0x306F1:0x14`；注入 `A134C001` v5.6 动态全核睿频 + 三路负压（甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点预设版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 保持 `Disabled (0)`、C0/C1 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `微码开关工具.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D3M12ZH.ROM` | 甜点预设版 16MB 完整镜像（编程器） | `16,777,216` | `BCE8C76BB6F689BB4700F3213BAFE7B4` | `0AF28EE9E983FD0E57F4D7D6329A472680C41AF191392C883AABCFA4190435F0` |
| `D3M12ZH_8M.bin` | 甜点预设版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `7252FFEFFB84CFBDD99CB1F6532840BA` | `010ABB29C7B5C0C99BF5FA8ACA0F66BEAB70496DCF7161C86440F2EFFC04DD1A` |
| `D3M12ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `A88410226C29BE0FAA9BF72922C62806` | `CE2BED12413D6B50CB2550F3C94FD49E31DC36732CF107569D427CA4E4938134` |
| `D3M12ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `4BA801F373C78EF0765BD9422F9D716F` | `B4E46340655F406920D323E77DCD87B06D0517A80F1E68F94050A665454AF34C` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
