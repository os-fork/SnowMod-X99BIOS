# 科脑 KOENAO ZX-X99D4M4 V1.11（`X99M4003`，定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `D4M411ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `D4M411ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `D4M411ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `D4M411ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `D4M411ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `D4M411ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 KOENAO ZX-X99D4M4 V1.11（单路 LGA2011-3 DDR4，非 C612 桌面 8 系南桥 / `ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`，`$FID = X99M4003`，`2023-09-05`，16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测（[官网 Waline #64](https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin)（2027-01-02）：E5-2680 v4 / 32 GB DDR4 / RX580，甜点预设版正常点亮、跑分正常、GPU-Z ReBAR 已开启；具体镜像及刷写方式、v3 全核鸡血和三路负压尚未验证。）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D4M4-V1.11/Koenao-ZX-X99D4M4-V1.11-flash-kit.zip) · [📄 原厂编程器备份](原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin) ｜ [English](README_EN.md)

基于实机编程器备份 [`原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin`](原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin)（`$FID = X99M4003`，`2023-09-05`）深度定制，完整保留原厂前 8 MB IFD/ME、静态 SMBIOS/DMI (`DAF4BF89`)、原厂 `PpmInitialize`（防重启循环）与原厂原生 Resizable BAR `PciBus`；提供中英对照与批注菜单、`A134C001` **v5.6** 全动态鸡血与三路独立负压、`A134S3Pei` S3 唤醒保活与隐藏菜单全解锁。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **严禁与 `V1.13` 批次 `X99M4004` 混刷**：本固件**仅限 `ZX-X99D4M4 V1.11`（`$FID = X99M4003`，`2023-09-05`）**；**严禁与仓库已有 [`Koenao-X99D4M4`](../Koenao-X99D4M4/)（`ZX-X99D4M4 V1.13`，`$FID = X99M4004`，`2023-10-30`）或其他品牌型号 X99 混刷！**
> 2. **选对版本**：MBR 系统盘或无 GOP 老显卡/矿卡**必选 `D4M411ZH_DEF_8M.bin`**。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\D4M411\`），管理员运行 `一键刷写BIOS.bat`，仅刷后 8 MB 不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。

---

## 🔧 底层技术细节与校验清单

- **原厂基底**：`原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin`（`16,777,216 B`，`$FID = X99M4003`，`2023-09-05`，`ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`，`Setup = 0x56`，`IntelSetup = 0x17CA`）
- **微码 / FIT / MPDT**：精准移除 `0x000306F2 (rev 0x43)`，保留 `0x0406F0`、`0x0406F1 (0xB000036)`、`0x0306F0`、`0x0306F1`；`MPDT` 固定于 `ffs_end - 0x10`，`FIT @ 0xFFD90000` 与 `17088572` FFS 头校验同步完成。
- **驱动栈与功耗墙**：`A134C001 v5.6`（`D4m411A134D`，默认模式 0 等同全动态鸡血）+ **逐字节保留原厂 `PpmInitialize`（`3FFCAE95`，防 D4M4 重启循环）** + `A134S3Pei v5.6`。
- **原厂原生 ReBAR 双开关**：逐字节保留原厂 `PciBus`（`69,216 B`），甜点预设版默认启用 `Above 4G Decoding @ Setup[0x1D]` 与 `Re-Size BAR Support @ Setup[0x1E]`、禁用 `CSM @ Setup[0x48]`，**无需 `ReBarState.exe`**。
- **菜单解锁与字库**：解锁 `0x03F0`、`0x007D`/`0x007E`、`0x0381`、`0x03A3 (PP0)`；在 `Form 0x0004` 插入 `Form 0x0081` 内存时序直达入口（`QID = 0x2852`）并同步 `$SPF`（`2,111` 处指针 `+15` 平移、`IfrInfo` 长度 `206978 -> 206993`、`PageParentID 0x1C -> 0x8C`）；`SimSun 16px` **`896` 字形**（`103` 窄 + `793` 宽），**0 缺字**、术语黑名单 **0** 命中、含 Above 4G 防乱码警示。
- **四重默认存储同步**：甜点预设版全量同步 `FV[0]/FV[1] StdDefaults`（含活跃 `FV[1]` `attr=0x88` 尾节点对齐）、`9221315B`、`FE612B72 ($SPF)`（含 `CSM Support 0x272F = 0/0/0`）与 `Setup`/`Platform` IFR（`VarStoreId == 1`、`0x5B`）；`_DEF` 保留原厂 V1.11 默认值并将活跃 `FV[1]` 尾节点对齐至 `StdDefaults`。
- **品牌印记**：`AMITSE` 顶底栏 `SnowMod-X99BIOS` + `SnowModBrandDxe`（`SnowMod-D4M411-v5.6`，`01/01/2027`，保留 Type 2 原厂 `INTEL / X99`）+ `SnowModGopLogoDxe`（`5A90D302`，已移除原厂 `7BB28B99` 并重排 `FV[2]`）。

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/ZX-X99D4M4-V1.11-X99M4003.bin` | `16,777,216` B | `97fa46365385f7bbd6e69c71b42a02b0` | `ec045113a4895b45f70d9e6a73f232e533615b0357c56993c26ba51102fec203` |
| `D4M411ZH.ROM` | `16,777,216` B | `917f20cce14a7f55df491c3344864e0a` | `8afc89a7a2c4097c37156a3f0a05d8ff68843662e46373778034d884a1c9da13` |
| `D4M411ZH_8M.bin` | `8,388,608` B | `2b218ccbaca0e2752cc67944fc2787fa` | `01f1e27d64bd78621611da89ad0ca1391086f05666add054c2e7b7da90094605` |
| `D4M411ZH_DEF.ROM` | `16,777,216` B | `d7273d76ce9a696d1a453a1b7335ba54` | `ff31e659a18a5733435e9acd678fc4d62ac45c8d6551a6cbe94f5541f113e728` |
| `D4M411ZH_DEF_8M.bin` | `8,388,608` B | `465c5ea171468ffca9958092210a2274` | `a8de92c608f273ee8659e952c5f9988ace0484997e415141142ebc168c813820` |
