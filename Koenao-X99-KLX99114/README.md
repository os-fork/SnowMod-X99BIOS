# 科脑 ZX99 V1.31（`ZX99_V1.31` / `KLX99114` 8MB 纯 BIOS 定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `KL114ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `KL114ZH_8M.bin` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `KL114ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `KL114ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 ZX99 V1.31（`ZX99_V1.31`，DDR3，C610/X99 芯片组 `8086:8D44`，`$FID = KLX99114`，BIOS 日期 `2024-03-06`，SMBIOS `INTEL / X99`，Super-I/O `NCT5532D`，**8 MB 纯 BIOS Region 底包**）
> **验证状态**：⚠️ 暂未实机测试（已完成静态结构、校验和与 `SimSun 16px` 零缺字机审，欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-KLX99114/Koenao-X99-KLX99114-flash-kit.zip) ｜ [English](README_EN.md)

> [!IMPORTANT]
> **8 MB 纯 BIOS Region 底包说明**：本板原厂底包仅为 8 MB 纯 BIOS Region（不含前 8 MB IFD/ME），因此本套件**仅提供 8 MB 镜像（`KL114ZH_8M.bin` / `KL114ZH_DEF_8M.bin`）与 `-bios` 刷写脚本**，完整保留主板原有 IFD/ME。严禁自行拼接或跨板写入 16 MB 镜像。

> [!WARNING]
> **适用范围红线**：请务必核对主板丝印 `ZX99_V1.31` 及 `$FID = KLX99114`（`2024-03-06`，`NCT5532D`，`IntelSetup = 0x17CA`，`Setup = 0x55`）；**严禁与 `Koenao-X99-Turbo-V1.31`（`X99H8816` / `IT8772E`）、`Koenao-X99-KLX99115`（`KLX99115`）、`KLX99109`、`KLX99117`、`99EV3408`、`X99M4005`、`JX9D3205` 或其他品牌 X99 混刷！**

---

## 原厂底包基线

- **主板型号**：科脑 ZX99 V1.31（`ZX99_V1.31`，DDR3，C610/X99 `8086:8D44`，网卡 `RTL8168`，`$FID = KLX99114`，SMBIOS `INTEL / X99`）
- **`$FID` / BIOS 日期**：`KLX99114` / `2024-03-06`
- **Super-I/O**：Nuvoton `NCT5532D`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x55`（4 顶级 FV）
- **ReBAR 方案**：原厂原生 `PciBus`（`3C1DE39F`，`69,216 B`，与 `Koenao-X99-KLX99115` 逐字节一致，绑定 `Setup[0x1D]` / `Setup[0x1E]`）
- **S3 睡眠**：原厂 `Setup` IFR 仅开放 `Suspend Disabled`，保持 `0`
- **归档底包**：[`原厂底包/KLX99114_orig_20261230_161925.bin`](原厂底包/KLX99114_orig_20261230_161925.bin)（8 MB，MD5 `f1b703998933decef1fea3cf9c42fe92`，SHA-256 `79ed19c48bcde09cdfee16a0728380e30782254987b58f0a692b5e8b1ac25757`，由 QQ 群友 **2666x99** 提供实机备份）

## 主要特性

- ⚡ **清除旧版固定 `Ser8989_DXETurboHack` + `A134C001 v5.6` 动态鸡血调压**：原厂底包已不含 `0x000306F2` 微码（保留 `0x0406F0` / `0x0406F1 rev 0x0B000036` / `0x0306F0` / `0x0306F1`、`MPDT` 与 `FIT`），但内置旧版固定不可调 `Ser8989_DXETurboHack` (`E7DF4CFA`)；本固件已彻底移除该旧驱动，注入 `A134C001` **v5.6**（`Kl114A134Dg`，支持 `SmPerfSnap` 与模式切换）、`PpmInitialize` 三点防覆写补丁（`7 B`）与 32 位 XIP `A134S3Pei` v5.6。
- 🚀 **原厂原生 ReBAR**：逐字节保留原厂原生 `PciBus`（`Setup[0x1D]` Above 4G / `Setup[0x1E]` Re-Size BAR），甜点预设版默认开启，**无需 `ReBarState.exe`**。
- 🔓 **解锁隐藏菜单 + `Form 0x0081` & `$SPF` 同步**：解锁 `OverClocking Feature` (`0x03F0`)、`Page Policy` (`0x007D`)、`Memory Training` (`0x007E`)、`XE Ratio Limit` (`0x0381`) 与 `PP0_CURT_CFG_CTRL_MSR` (`0x03A3`)；安全扩容 `Platform .rsrc +0x20`（全部重定位目标均在 `.rsrc` 之前）并在 `Form 0x0004` 插入指向 **`Form 0x0081`（内存时序与电压手动调节）** 的 `EFI_IFR_REF`（`QID = 0x2852`），同步平移 `$SPF` `2,111` 处指针、补充 `CONTROL_INFO` 并修正 `PageParentID (0x1C -> 0x8C)`。
- 🛡️ **显示模式对齐 + 四重默认存储同步 + `_DEF` 伴随版**：`GraphicsConsole` / `CsmVideo` Mode 0 对齐 `800×600`；甜点预设版全量同步 `FV[0]/FV[1]`（含活跃 `FV[1]` 尾节点）、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR（`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`[-]`、`PL1 Ovrd=启用` / `Auto` / `Tau=56s`、`C0/C1`、关 `C3/C6` / `ASPM` / `L1 Substates` / `MemTest`、关 `CSM`、开 `Above 4G` / `ReBAR`、`OpROM = UEFI`）；`_DEF` 保留原厂默认并将活跃 `FV[1]` 尾节点对齐至 `StdDefaults`。
- 🌐 **双语专业汉化 & 品牌印记**：`SimSun 16px` 点阵字库（**`895` 字形**：103 窄 + 792 宽，0 缺字、0 黑名单、含 `[Above 4G Decoding]` 防乱码警示）；内置 `AMITSE` 顶底栏、`SnowModBrandDxe`（`SnowMod-KL114-v5.6`，`01/01/2027`，保留 Type 2 原厂 `INTEL / X99`）与 `SnowModGopLogoDxe`（`5A90D302`）。

> [!CAUTION]
> **防乱码警示**：如使用 `_DEF` 版或开启 CSM，**切勿在 `视频 (Video) = Legacy` 下直接开启 `Above 4G Decoding`**（会导致传统 VBE 初始化失败而满屏乱码）。请先将 `CSM → 视频` 改为 `UEFI` 并保存重启 → 禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`。若已乱码，断电清 CMOS 即可恢复。

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
| :--- | :--- | ---: | :--- | :--- |
| **`KL114ZH_8M.bin`** | 甜点预设版 8MB 纯 BIOS 区（Windows/DOS `-bios`） | `8,388,608` | `cb869e151a6a10b9a56e72d70ac1e593` | `11459442a6fc6b342643687352ac4fc50130044ead83f04fcfcd83f39a4b958a` |
| **`KL114ZH_DEF_8M.bin`** | 原版默认伴随版 8MB（老显卡 / MBR 系统盘） | `8,388,608` | `9433429f489e7cd77a3ef5e6a9b611bf` | `8c9c315bdc007cdd60335ce1d2990936fb2431d30507723f351a37d240513e48` |
| [`原厂底包/KLX99114_orig_20261230_161925.bin`](原厂底包/KLX99114_orig_20261230_161925.bin) | 科脑 ZX99_V1.31 原厂 8MB 纯 BIOS 区底包备份 | `8,388,608` | `f1b703998933decef1fea3cf9c42fe92` | `79ed19c48bcde09cdfee16a0728380e30782254987b58f0a692b5e8b1ac25757` |

## 刷写步骤

1. 将刷写套件解压到**纯英文短路径**（如 `C:\KL114\`）。
2. 右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**（`board.json` 自动限定仅刷写 8 MB BIOS 区 `-bios`）；DOS 启动盘环境可用 `X_DOS_BIOS_ONLY.bat`。
3. MBR 系统盘或无 GOP 老显卡请务必选择 **`KL114ZH_DEF_8M.bin`**。
4. 刷完重启后**断电清 CMOS**（或进 BIOS 按 `F3` 加载优化默认 + `F4` 保存退出）。
5. 建议进系统后先确认 E5 v3 全核鸡血是否已生效；已生效则无需运行微码旁路工具。
