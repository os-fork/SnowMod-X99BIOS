# 科脑 Koenao ZX-DU99D4 双路大板 V1.41（SnowMod-X99BIOS v5.6 定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `DU99D4ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `DU99D4ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `DU99D4ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `DU99D4ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `DU99D4ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `DU99D4ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 Koenao ZX-DU99D4 双路大板 V1.41（双路 LGA2011-3，**DDR4**，正统 Intel C612 服务器南桥 `SPS 3.1.3.38`，`PCHSTRP0=0x4120D783`，`$FID = DU994400`，BIOS 日期 `2024-09-11`，16 MB SPI Flash）｜ **验证状态**：⚠️ **未实机测试（Untested on real hardware）** —— 首次刷写前请务必做好整片 16 MB SPI 备份
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-DU99D4-V1.41/Koenao-ZX-DU99D4-V1.41-flash-kit.zip) ｜ [English](README_EN.md)

基于实机 CH341 完整备份底包 [`原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom`](原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom)（固件内串 `(09/11/2024)ZX-DU99D4 V1.4`，`$FID = DU994400`）深度定制，完整保留原厂前 8 MB IFD / C612 `SPS 3.1.3.38`，采用 **`SnowMod-X99BIOS v5.5`**（品牌标识 **`SnowMod-DU99D4-v5.5`**，刷写脚本前缀 **`DU99D4`**）。提供中英对照与批注菜单、`A134C001` v5.5 + `Du99MpAll` 双路全动态鸡血、IA/CLR/SA 三路负压、功耗墙解耦、S3 恢复驱动与原厂原生 `PciBus` Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块（`Setup` `466` 左栏 / `112` 帮助，`Platform` `4338` 左栏 / `833` 帮助，`AMITSE` `145` 条），内置 **`SimSun 16px` 点阵字库（`900` 字形，0 缺字）**，并在 `Above 4G Decoding` 帮助文本中加入防乱码警示；`AMITSE` 顶/底栏横幅位于 `.rsrc` 资源段内，保持原厂未硬改以避免破坏资源目录。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压（`SnowMod v5.6`）**：内置 `A134C001` v5.6（`IntelSetup = 0x17C5`，诊断变量 `Du99A134Dig`）与双路伴生驱动 `Du99MpAll` v5（`425CA10D`，`MP_ENABLE_SA_CSR=1`），同步 Socket 0 / Socket 1 全核睿频、负压与功耗墙；对 `PpmInitialize`（`15,008 B`，`sigB`）应用 3 点防覆写补丁，并注入 32 位 XIP `A134S3Pei` v5.6；甜点预设版默认 **`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`**、偏移符号 `[-]`、**`PL1/PL2 = Auto`（`1.2x / 1.4x` TDP）**、**`PL1 Tau = 56s`**、封装 **`C0/C1`**（`_DEF` 保持原厂保守默认）；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：原厂 `PciBus`（`68,736 B`）逐字节原样保留，直接绑定 `Setup[0x15]`（`Above 4G Decoding`）与 `Setup[0x16]`（`Re-Size BAR Support`）；甜点预设版默认同时开启并禁用 `CSM`（`Setup[0x41]=0`），清 CMOS 后无需运行 `ReBarState.exe`。
- **精准微码清理 + `SnowMod-X99BIOS` 品牌印记**：从 `FV[3]` 微码区仅移除 `0x000306F2`（rev `0x3D`），保留 E5 v4 `0x0406F1`（rev `0xB00002E`）等 4 条微码与固定末尾的 `MPDT` 并同步 `FIT`（`FV[2]` 空占位保持原样）；注入 `SnowModBrandDxe` v5.5（`5A90D301`）与自适应高分开机 Logo `SnowModGopLogoDxe`（`5A90D302`，原 `7BB28B99` 原位替换为等长 `PAD`）。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与批次（严禁跨刷）**：本固件**仅限科脑 ZX-DU99D4 V1.41 双路大板（DDR4，C612 / `SPS 3.1.3.38`，`$FID = DU994400`，`2024-09-11`，16 MB SPI）**；严禁与单路科脑 `ZX-X99D3` 系列、`X99D4M4` 或其他任何主板跨刷！本版**尚未实机测试**，刷写前务必做好原机 16 MB 完整备份；若刷后黑屏或卡 POST 代码，请直接用编程器整片写回 `原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom` 或完整 16 MB `.ROM`（严禁把 `_8M.bin` 夹写进 16 MB 芯片）。
> 2. **刷写前先选对版本**：
>    * **`[1]` 甜点预设版**（`DU99D4ZH_8M.bin`）：现代 UEFI/GOP 显卡 + GPT 系统首选，默认关闭 CSM、开启 Above 4G 与原生 ReBAR、默认 `-30/-20/0 mV` 与 `PL1 Tau = 56s`。
>    * **`[2]` 兼容默认版**（`DU99D4ZH_DEF_8M.bin`）：老显卡/矿卡/无 GOP 显卡或保守起见首选，保留全部魔改功能与汉化，默认保持原厂 CSM 开启、`0 mV`、`Tau = 1s`。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\DU99D4\`），以管理员身份运行 **`一键刷写BIOS.bat`**，不动前 8 MB IFD/SPS。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，切勿在 `视频 (Video) = Legacy` 状态下直接开启 `Above 4G Decoding` / `Re-Size BAR Support`；需按顺序操作：**视频改 UEFI 保存重启 → 禁用 CSM → 再开启 4G/ReBAR**。若已乱码，断电清 CMOS 即可恢复。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认 `PL1/PL2 = Auto`（`1.2x / 1.4x` 出厂熔丝 TDP）、`PL1 Tau = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、封装 `C0/C1`。供电散热较弱或无风道直吹时，建议将 `PL1 Tau` 调回 `1s` 或改刷 `_DEF` 版，严禁盲目拉高功耗墙长时间烤机。

---

## 🚀 三步刷写与校验值

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
2. **清 CMOS & 调压**：刷完断电清 CMOS（或进 BIOS 按 `F3` 再按 `F4`）。双路只需配置一次，`Du99MpAll` 自动同步两颗 CPU；`Offset Prefix` 保持 `[-]`。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

### 文件与哈希清单

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/zxdu99d4-1.41-ch341-ftp-fullbackup.rom` | `16,777,216` B | `f6ee82c0b0103d819a47ac4cfc9d0e49` | `0c464a94ccc9077b5a30f9d9d08a67299d5564138234042f814877ebc9dbbec6` |
| `DU99D4ZH.ROM` | `16,777,216` B | `ea40fdc991ea3768f493cf8dc0f8405d` | `dd65beabf5db8eed7cb4c98f9122ae9a0aa84b394673369684317f485522f931` |
| `DU99D4ZH_8M.bin` | `8,388,608` B | `2a8ee32b8a3d3d9eb85eb95bcc5a2dad` | `e660c78bcb889998e605cefdf148d8f0b3b825f773a73413a101d556bf3f0f05` |
| `DU99D4ZH_DEF.ROM` | `16,777,216` B | `8cde077a3460f4551651c1508f4bfdbd` | `849cd139e66aee9dab885db879d45e010427315077320b54f2dd6c88614771e3` |
| `DU99D4ZH_DEF_8M.bin` | `8,388,608` B | `5d12b0a00cbf71820ed05c46cfdc134c` | `a23be95a835704b09bda9661db1b881a49dd7c54c14dc2118d193a6949a32539` |
