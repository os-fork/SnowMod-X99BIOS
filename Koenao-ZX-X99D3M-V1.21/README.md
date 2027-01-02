# 科脑 KOENAO ZX-X99D3M V1.21（`99D3M006` 8MB 纯 BIOS 定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `D3M121ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `D3M121ZH_8M.bin` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `D3M121ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390`、`HD 6850` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `D3M121ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 KOENAO `ZX-X99D3M V1.21`（`$FID = 99D3M006`，BIOS 日期 `2024-03-05`，DDR3 四槽双通道，Nuvoton `NCT5532D`，Realtek `ALC892`，**8 MB 纯 BIOS Region 底包**）
> **验证状态**：✅ 社区已实测（[Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79)：`@TigerShota`，`E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G`，`_DEF` 版 `D3M121ZH_DEF_8M.bin` 正常点亮，中文 BIOS 菜单、`SmOcSnap` 诊断与 10 核满载全核鸡血 `3.39–3.40 GHz` 均正常）
> **反馈来源**：[Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79)（`@TigerShota`）｜ [English](README_EN.md)

> [!IMPORTANT]
> **8 MB 纯 BIOS Region 底包说明**：本板原厂底包仅为 8 MB 纯 BIOS Region（不含前 8 MB IFD/ME），因此本套件**仅提供 8 MB 镜像（`D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin`）与 `-bios` 刷写脚本**，完整保留主板原有 IFD/ME。

> [!WARNING]
> **适用范围红线**：请务必核对 PCB 丝印为 **`ZX-X99D3M V1.21`**（DDR3，`$FID = 99D3M006`，`2024-03-05`，`NCT5532D`）；日常建议优先匹配原板 `$FID = 99D3M006`。社区已实测本板 8 MB BIOS 区可与科脑 `ZX-D3M V1.2`（`99D3M005`）通刷（见下方提示）；**严禁与鹰捷 `ZX-X99D3M V2.1`（`9D3MR202`）或科脑其它 `ZX-X99D3` 型号（`JX9D3205` / `X99D3201` / `KLX99109` / `KLX99117`）混刷！**

> [!TIP]
> **社区实测通刷与跨刷经验（2026-12-30 · B 站用户 风挽寄遥舟）**
> 1. **同系 8 MB 通刷**：本板（`ZX-X99D3M V1.21 / 99D3M006`）与 [科脑 ZX-D3M V1.2](../Koenao-ZX-D3M-V1.2/README.md)（`99D3M005`）实测 8 MB BIOS 区可通刷且功能均正常（本板 `2024-03-05` 底包版本较新）。
> 2. **修复 `SYSFAN` 调速与 `EFI Shell` 缺失**：若遇到 `SYSFAN` 风扇无法调速或缺少 `EFI Shell`，实测可通过跨刷 [黑金刚 KINGBOX X99Ultra-D3](../Kingbox-X99-Ultra-D3/README.md)（`$FID = X9UD3001`，**仅刷 8 MB BIOS 区**）解决。
> 3. **安全提示**：跨版/跨牌刷写仅代表特定批次实测通过，不同生产批次可能存在差异；操作前请务必备份原机 BIOS、仅使用 `-bios` 刷写 8 MB 区并备好编程器，刷后断电清 CMOS。

---

## 原厂底包基线

- **主板型号**：科脑 KOENAO `ZX-X99D3M V1.21`（板面丝印：`ZX-X99D3M V1.21`）
- **内存类型**：`DDR3`（四槽，部分批次/板型仅双通道）
- **`$FID` / BIOS 日期**：`99D3M006` / `2024-03-05`
- **Super-I/O / 声卡**：Nuvoton `NCT5532D` / Realtek `ALC892`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x55`
- **ReBAR 方案**：原厂原生 `PciBus`（`3C1DE39F`，69,216 B，保持 100% 零改动）
- **S3 睡眠**：原厂 `Setup` IFR 未开放 S3，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：[`原厂底包/ZX-X99D3M_V1.21.rom`](原厂底包/ZX-X99D3M_V1.21.rom)（8 MB，SHA-256 `6FD101B367CF487F2FD5E3D7D09D4C0881BA6F6CA256F2EF0139DF70BB969EB2`）

## 主要特性

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5.5）**：精准移除 `0x000306F2 rev 0x43` 微码，保留 `0x0406F0:0x14`、`0x0406F1:0x0B000036`（E5 v4）、`0x0306F0:0xFFFF0017`、`0x0306F1:0x14`、`MPDT` 与 `FIT`；注入 `A134C001` v5.6（`DIAG_TAG=D3m121A134Dg`）、`A134S3Pei` v5.6 与 `PpmInitialize` 三点防覆写（`sigB`）。
- 🚀 **原厂原生 ReBAR**：保留原厂原生 `PciBus` Resizable BAR（读取 `Setup[0x1D]` / `Setup[0x1E]`），甜点预设版默认开启。
- 🔓 **解锁隐藏超频、内存与电流墙菜单**：解锁 `OverClocking Feature` (`0x03F0`)、`Page Policy` (`0x007D`)、`Memory Training` (`0x007E`)、`XE Ratio Limit` (`0x0381`)、`PP0_CURT_CFG_CTRL_MSR` (`0x03A3` / `MSR 0x601` 电流墙)，并在 `Form 0x0004` 插入 **`内存时序与电压手动调节` (`0x0081`)** 入口与完整 `$SPF` 同步。
- 🛡️ **四重默认存储同步 + 双版可选**：`GraphicsConsole` / `CsmVideo` Mode 0 对齐 `800×600`；清理 `FV[0]/FV[1]` 脏 NVRAM；甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd=启用` / `Auto`（`1.2x/1.4x TDP`）/ `PL1 Tau = 56s`、`C0/C1`、关 `C3/C6` 与 `MemTest`、关 `CSM`、开 `Above 4G` / `ReBAR`、`OpROM = UEFI`；`*_DEF` 版完整保留原厂默认值（开 CSM、关 4G/ReBAR、`0 mV`）。
- 🌐 **双语专业汉化 & 品牌印记**：`SimSun 16px` 点阵字库（894 字形，0 缺字、0 黑名单），定制 `AMITSE` 顶底栏、`SnowModBrandDxe` (`SnowMod-D3M121-v5.6`) 与 `SnowModGopLogoDxe` 自适应 Logo。

> [!CAUTION]
> **防乱码警示**：如使用 `*_DEF` 版或开启 CSM，**切勿在 `视频 (Video) = Legacy` 下直接开启 `Above 4G Decoding`**（会导致传统 VBE 初始化失败而满屏乱码）。请先将 `CSM → 视频` 改为 `UEFI` 并保存重启 → 禁用 `CSM` → 最后再开启 `Above 4G` / `ReBAR`。若已出现乱码，断电清 CMOS 即可恢复。

## 常见问题速查

| 现象 | 常见原因 | 快速恢复方案 |
| :--- | :--- | :--- |
| 每次开机直接进 BIOS | 甜点预设版默认关 CSM，MBR 系统盘找不到 UEFI 启动项 | 进 BIOS 关 `Above 4G` / `ReBAR`，开 `CSM` 并将 `存储` 设为 `Legacy`（保持 `视频 = UEFI`），或改刷 `_DEF` |
| `R9 390` / `HD 6850` 等老卡变 `640×480` 或无驱动 | 老卡不支持 ReBAR / Above 4G 导致回退基本显示适配器 | 改刷 `_DEF` 版，或手动关闭 `Above 4G` / `ReBAR` 后重装驱动 |
| 刷完甜点预设版黑屏无画面 | 无 UEFI GOP 老卡/矿卡在纯 UEFI 模式下不输出画面 | 断电清 CMOS 后换亮机卡改刷 `_DEF` 版 |
| 进 BIOS 中文满屏乱码（进系统正常） | `CSM = 启用` + `Video = Legacy` 时误开了 `Above 4G` | 断电清 CMOS 立即恢复；后续按“防乱码警示”顺序操作 |
| `SYSFAN` 无法调速 / 缺少 `EFI Shell` | 科脑原厂底包限制 | 社区实测仅刷 8 MB BIOS 区跨刷 [黑金刚 KINGBOX X99Ultra-D3](../Kingbox-X99-Ultra-D3/README.md)（`X9UD3001`）可解决；跨刷前请务必备份原机 BIOS 并备好编程器 |

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
| :--- | :--- | ---: | :--- | :--- |
| `D3M121ZH_8M.bin` | 甜点预设版 8MB 纯 BIOS 区（Windows/DOS `-bios`） | `8,388,608` | `44467A090E9CD61632CA187E0391CF28` | `5BAF96FE5B673CB03046785F3877535EA9184704E8C8F6272142CEB06818EFD2` |
| `D3M121ZH_DEF_8M.bin` | 原版默认伴随版 8MB（老显卡 / MBR 系统盘） | `8,388,608` | `8B2484C08DA39FF548E5A1469EC54857` | `BB1CB22BF832116341A1F2617B67BF46F88927A01D429EF9E6C1F60E6986691B` |
| `原厂底包/ZX-X99D3M_V1.21.rom` | 原厂 8MB 纯 BIOS 区底包备份 | `8,388,608` | `49938E149BEA409BEC7BC66718FC17F3` | `6FD101B367CF487F2FD5E3D7D09D4C0881BA6F6CA256F2EF0139DF70BB969EB2` |

## 刷写步骤

1. 将刷写套件解压到**纯英文短路径**（如 `C:\D3M121\`）。
2. 右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**（`board.json` 自动限定仅刷写 8 MB BIOS 区 `-bios`）；DOS 启动盘环境可用 `X_DOS_BIOS_ONLY.bat`。
3. 如使用 `HD 6850` / `R9 390` 等老卡或 MBR 系统盘，请务必选择 **`D3M121ZH_DEF_8M.bin`**。
4. 刷完重启后**断电清 CMOS**（或进 BIOS 按 `F3` 加载优化默认 + `F4` 保存退出）。
5. **微码旁路按需开启**：进系统后先用 CPU-Z / HWiNFO 确认 E5 v3 全核鸡血是否已生效；已生效则**无需**运行微码旁路工具（以免内存延迟上升）。
