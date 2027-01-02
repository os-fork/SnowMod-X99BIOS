# 超微 Supermicro X10DRi（BIOS 3.4a，SnowMod-X99BIOS v5.6 编程器专用定制版）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `X10DRIZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `X10DRIZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `X10DRIZH_DEF.ROM` | 保留全部魔改功能（含解锁 `IntelRCSetup` / 双路鸡血 / `ReBarDxe`）；开 CSM、关 4G、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `X10DRIZH.ROM` | 关 CSM、开 4G、OpROM 纯 UEFI、鸡血与功耗墙甜点预设（`-30/-20 mV`、`56s`、`C0/C1`、`OC Lock=Disable`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：超微 Supermicro X10DRi（**双路** LGA2011-3 DDR4，正统 C612 / `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`，`$FID = 00728007`，官方 BIOS `3.4a` `2021-08-16`，16 MB SPI Flash；`X10DRi-T` / `X10DRi-LN4F` 等衍生型号未在本版纳入适配与校验范围，请勿混刷） ｜ **验证状态**：✅ **社区已实测**（[Discussion #86](https://github.com/snow930/SnowMod-X99BIOS/discussions/86)：双 E5-2699 v3 / 4×8GB DDR4 / RX580 8GB，甜点预设版正常点亮、ReBAR 已开启；FID、具体镜像及刷写方法未在打卡中填写） —— **仅限 SPI 编程器整片 16 MB 刷写！**
> **快速入口**：[English](README_EN.md) ｜ 来源：[GitHub Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80)

基于超微官方干净原厂 [`原厂底包/X10DRI1.816`](原厂底包/X10DRI1.816)（`3.4a`，`2021-08-16`，MD5 `c2da43e4e4064546f81f21d28cc497e3`，未采用用户第三方改标 Lenovo 的备份包）深度定制。由于超微 X10 Grantley 平台带官方 FDT/ME 保护且未验证 Windows `fptw64` 刷写，本板**不提供 `_8M.bin` 与 Windows 一键刷写脚本，严禁使用超微 `AFUDOSU`/`afuefi` 直接强刷魔改包**；请使用 **CH341A / RT809F 等 SPI 编程器**整片写入 16 MB `.ROM`。

---

## ✨ 本定制版包含什么？（完整覆盖 Discussion #80 诉求）

- **直接释放顶栏 `IntelRCSetup` + 解锁全部隐藏高级菜单**：
  - 反汇编定位并清零 `AMITSE.efi`（`0x1CE0..0x1CFF`）移除表中的 `IntelRCSetup (EC87D643 / 0x0001)`，直接在 BIOS 顶栏显示 **`Intel 平台设置`**；
  - 在 `Setup` (`899407D7`) `Advanced` 页解锁 `Hide ACPI Settings`、`SMART Settings`、`PCI Subsystem Settings`；
  - 在 `Platform` (`ABBCE13D`) 解锁 `OverClocking Feature`、`Memory Thermal` / `Page Policy` / `Memory Training` / `Memory Timings & Voltage Override` (`Form 0x0081`)、`XE Ratio Limit` 与 **`PP0_CURT_CFG_CTRL_MSR` (`Form 0x03A3`)**。
- **双路 `SnowMod v5.6` 全动态鸡血 + `SmX10MpAll` 双路同步 + S3 恢复**：
  - 从 `FV[2]` 微码区精准移除 `0x000306F2 (rev 0x46)`，保留 E5 v4 `0x0406F1 (0xB00003E)`、`0x0406F0`、`0x0306F1`、`0x0306F0`，`MPDT` 固定于 `ffs_end - 0x10` 并同步 `FIT @ 0xFFDD0000`；
  - 注入 **`A134C001 v5.6`**（`IntelSetup = 0x17CA`，诊断变量 `SmX10A134Dig`，默认模式 0 等同全动态鸡血）、**`SmX10MpAll`**（`425CA10D`，`audit-pe`/`audit-ffs` `[PASS]`，紧随 `A134C001` 抢在 `ExitPmAuth` 前同步 Socket 1 MSR 与 BSP 侧 PCU CSR，适配 `CpuDxe` `...3D08` MP GUID）与 **`A134S3Pei v5.6`**（`FV[2] @ 0x7273B0`，`base=0xFFF27408`）；
  - `PpmInitialize`（`15,040 B`，`audit_convergence` 分类 `other`）按精确特征码应用 3 点防覆写补丁（`0x1FAC`/`0x300F`/`0x32DE`）并重算 PE CheckSum。
- **双语专业汉化与 `SimSun 16px` 字库**：
  - 完整汉化 `AMITSE`（顶底栏在 `.rsrc` HII 内同步改为 `SnowMod-X99BIOS`）、`Setup`、`Platform`、`ServerMgmtSetup`、`EventLogsSetupPage` 等模块；嵌入 **`934` 字形**（`103` 窄 + `831` 宽），**0 缺字**、术语黑名单 **0** 命中；**原样保留超微原厂开机 Logo (`7BB28B99`)** 以兼容服务器 BMC/iKVM。
- **Resizable BAR（`ReBarDxe` + `ReBarState.exe`）**：
  - 反汇编确认超微原厂 `PciBus`（`68,800 B`）仅含 `Above 4G Decoding @ Setup[0x64]` 且深度耦合服务器 `IntelSetup` IIO 映射，**不含原生 ReBAR**，因此逐字节保留原厂 `PciBus` 并注入 `ReBarDxe` (`A8EE1777`)，附带 `ReBarState.exe`。

---

## ⚠️ 刷前必看与步骤

> [!CAUTION]
> 1. **仅限 SPI 编程器整片 16 MB 刷写**：刷前务必保存好本机完整 16 MB 原始备份！**严禁使用超微 `AFUDOSU` / `afuefi` 或常规 8 MB Windows 脚本强刷魔改包**。
> 2. **清 CMOS**：写入完成装回后，务必**断电清一次 CMOS**（或开机进 BIOS 加载优化默认再保存重启）。
> 3. **开启 Resizable BAR**：在纯 UEFI + GPT 系统下，以管理员身份运行目录内 `ReBarState.exe`，输入 **`32`** 回车后重启即可（甜点预设版已默认开启 `Above 4G`、关闭 `CSM` 并设为 `UEFI only`）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 恢复。
> 5. **双路与服务器安全**：本板默认保持 `BIOS Lock = 1`、`Host Flash Lock-Down = 1`、`ACPI Sleep State = 0 (Suspend Disabled)`（兼容 IPMI/BMC；如需 S3 睡眠可在已解锁的 `Hide ACPI Settings` 手动开启，已配套 `A134S3Pei`）；甜点预设版已将 `Overclocking Lock @ 0x13DC` 设为 `1 (Disable)`（原厂 `0 = Enable`）。

---

## 文件与哈希清单

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X10DRI1.816` | `16,777,216` B | `c2da43e4e4064546f81f21d28cc497e3` | `0c0673750621ec4ba9bbdbac012bd647b1694b95afa06d555fe90f9fe1194339` |
| `X10DRIZH.ROM` | `16,777,216` B | `39fcde281fab9a3c2e33890f9670f221` | `79410cc3b098869b2beb96467c75ccbbe815b2f8ec268458e38a919f1198de48` |
| `X10DRIZH_DEF.ROM` | `16,777,216` B | `1c438b1052ab20becade67ed1822e104` | `6614479448fc07ecf0203610c7bd8bec284bfa4ef4eab3c9965248dde643a6b0` |
