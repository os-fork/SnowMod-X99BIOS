# 昂迅 ANGXUN X99-P3 V1.6（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `AXP3V16ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `AXP3V16ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `AXP3V16ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `AXP3V16ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `AXP3V16ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `AXP3V16ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> [!CAUTION]
> **昂迅 `X99-P3` 版本众多，官网存在 10+ 个跨南桥批次（横跨 C612 服务器南桥 SPS 与桌面 8 系南桥 ME 9.1，混刷必黑屏），刷写前务必核对主板 PCB 丝印准确版本号！**
> * **本页仅适用于 `X99-P3 V1.6`**（桌面 8 系南桥 / ME 9.1，`$FID = X99P3010`，DDR3）。
> * 其他已支持版本：[`V5.23`（C612/X99 服务器南桥 SPS，`X99P3005`）](../Angxun-X99-P3-V5.23/README.md) ｜ [`V9.01`（桌面 8 系南桥 / ME 9.1，`X99P3002`）](../Angxun-X99-P3-V9.01/README.md)。
> * **未适配版本严禁刷入**：`V1.2/V1.4/V1.5/V1.61/V1.62`、`V9.02` 及 `P32/P33/P3X`。

> **适用主板**：昂迅 ANGXUN X99-P3 V1.6（LGA2011-3 DDR3，桌面 8 系南桥 ME 9.1，16MB SPI 芯片，`$FID = X99P3010`）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V1.6/X99-P3-V1.6-flash-kit.zip) ｜ [English README](README_EN.md)

基于昂迅官网 `X99-P3 (V1.6)` 官方包 `X99-P3V1.6_010_2026-3-11.rar` 内 `X99P3010.bin`（`$FID = X99P3010`，SMBIOS `INTEL / X99-P3 / V1.6 / MB-202603112026`，2026-03-11，桌面 8 系南桥 / ME 9.1，`NCT5532D`）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。刷入后即可在 BIOS 中英对照与批注菜单中直接调节 IA/CLR/SA 三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **中英对照与批注菜单 + SimSun 16px 点阵字库**：左栏精简专业中文，右栏首行保留 `[Original English Name]` 英文原名对照与 `[本固件]` 实效批注，内置 **899 字形** `SimSun 16px` 点阵字库，0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压**：内置 `A134C001` v5.6 引擎 + `A134S3Pei` v5.6 + `PpmInitialize` 3 点防覆写补丁（`SmOcSnap` 只读快照可用 `鸡血超频检测.bat` 查看），支持 `5–1000 mV` 负压保护钳位与 `MSR 0x601` 电流上限控制；甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`（`_DEF` 版保持原厂默认）。插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎，默认开启 `大于 4G 地址解码`（`Setup[0x47]`）与 `Resizable BAR 支持`（`Setup[0x48]`）并禁用 `CSM`（`Setup[0x74]`），清 CMOS 后无需运行 `ReBarState.exe`。
* **解锁隐藏菜单 + 稳定性调优**：解除 `超频设置 (0x03F0)`、`页面策略 (0x007D)`、`内存训练 (0x007E)`、`XE 倍频限制 (0x0381)` 隐藏限制（原厂已开放 `内存时序与电压手动调节 0x0081`），默认关闭 C3/C6、PCIe ASPM/L1 节能与 MemTest。

---

## ⚠️ 刷前必看（红线提醒）

> [!CAUTION]
> 1. **严禁与同系列不同南桥/批次混刷！** 昂迅官网同名 `X99-P3` 横跨多套不兼容芯片组：
>    * **本目录仅适用于 `X99-P3 V1.6`（`$FID = X99P3010`，桌面 8 系南桥 / ME 9.1，2026-03-11）**。
>    * `V5.23`（C612/X99 服务器南桥 SPS）请改用 [`Angxun-X99-P3-V5.23`](../Angxun-X99-P3-V5.23/README.md)；
>    * `V9.01`（桌面 8 系南桥 / ME 9.1）请改用 [`Angxun-X99-P3-V9.01`](../Angxun-X99-P3-V9.01/README.md)；
>    * 严禁与 `V1.2/V1.4/V1.5/V1.61/V1.62`、`V9.02` 或 `P32/P33/P3X` 盲目混刷（**混刷必黑屏**）。
> 2. **未实机测试提示**：本固件 **⚠️ 暂未实机测试**（已通过 `x99_rom_inspect.py verify`、`x99_bios_localize.py verify`、`audit-ffs` 与 `UEFIExtract` BIOS 区 0 告警审计），首次刷写请保留备份并建议备好编程器。
> 3. **选对变体**：现代 UEFI/GOP 显卡 + GPT 系统选 **`[1]` 甜点预设版**（`AXP3V16ZH_8M.bin`）；老显卡、矿卡、无 GOP 显卡或 MBR/Legacy 系统选 **`[2]` 兼容默认版**（`AXP3V16ZH_DEF_8M.bin`，保持 CSM 开启保底亮机）。
> 4. **避免中文 BIOS 乱码**：在 `_DEF` 版或 CSM 开启时，切勿在 `视频 = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`。
> 5. **优先只刷 8MB BIOS 区**：解压到纯英文短路径（如 `C:\AXP3V16\`），右键以管理员身份运行 `一键刷写BIOS.bat`（仅刷后 8MB，自动备份并回读校验）。

---

## 🚀 三步刷写与上手

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
2. **清 CMOS**：重启后断电清 CMOS（或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启）。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

---

## 🔧 回退与校验值

使用 一键刷写BIOS.bat 的 R 恢复已校验的本机 BIOS 备份。
* **回退原厂 16MB 底包**：将 `原厂底包/X99P3010.bin` 复制到当前目录后执行 `fptw64.exe -f X99P3010.bin`（若已黑屏无法开机，请直接用**编程器**整片写入 `原厂底包/X99P3010.bin` 或备份文件并清 CMOS）。

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AXP3V16ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（Windows `-bios` 首选） | `db01303524d8a37f4924e4ae1f7e724a` | `6a1cbc48d7e4c167e9f1cb69133118913365f4f0c365b313edd1098c11e848a1` |
| **`AXP3V16ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（老显卡/无 GOP 兼容） | `88479c18a96a6d5854dae5028fbde7cc` | `dda38082d247958ee496a4e11a9f686973b85908f0f0a9d82e64371e72a3d2d9` |
| **`AXP3V16ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB 原厂 IFD/ME） | `7b3dc38495ec4ef357525a570b776276` | `f23f27f7fd7bff343d966a2f2154e21f0e5cb9b794a0f19a6111beb54a478351` |
| **`AXP3V16ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME） | `70155c7b76188ef2453d8350c2d25cbd` | `c71459df3a805ecf2ad7d6d2b60998d6f82bd6e0b79704cb29d89ff1ad8fd6f0` |
| [`原厂底包/X99P3010.bin`](原厂底包/X99P3010.bin) | `16,777,216` | 原厂 16MB 底包（`X99P3010`，2026-03-11） | `69aa48296498739fc3e3a8ad5ac3e79b` | `cce5d169c9d3f17a3f3782ae04e0f3ff2f69639abf14d922cc04e7dbfba2dbf1` |

<details>
<summary>⚙️ 点击展开：底层技术摘要</summary>

* **微码与 FIT/MPDT**：仅移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 E5 v4 `0x0406F1 (0x0B000038)`，固定 `MPDT` 尾标并更新 `FIT Type 0x01`。
* **`A134C001` v5.6 + `A134S3Pei` v5.6 + `PpmInitialize` 3 点补丁**：适配 `IntelSetup = 0x17CB`（`OC Feature=0x161E`、`OC Lock=0x13DC` 反向逻辑、`PL1=0x13B5/0x13B7/0x13B8`、`Core=0x1644/0x1646`、`CLR=0x167F/0x1681`、`SA=0x1684/0x1686`）；诊断标签 `P316A134Dig`。
* **菜单解锁与四重默认同步**：原位解锁 `0x03F0`（`0x168AC`）、`0x007D/0x007E`（`0x388FE`）、`0x0381`（`0x3B6EC`）；`Setup = 0x7E`（`Above 4G=0x47`、`ReBAR=0x48`、`CSM=0x74`、`Storage/Video/Other=0x7A/0x7B/0x7C`），四重默认存储（`NVRAM`/`9221315B`/`$SPF`/`IFR`）全同步。
* **品牌与字库**：`AMITSE` 顶底栏 `SnowMod-X99BIOS`、`SnowModBrandDxe`（`SnowMod-AXP3V16-v5.6` / `01/01/2027`）、静态 Logo `492×400`、`SimSun 16px` `899` 字形（0 缺字、0 黑名单）。
* **校验提示**：`UEFIExtract_win64.exe report` 在 BIOS 区（`>=0x800000`）0 告警；原厂只读 ME 区（`0x10D0–0x1210`）存在 11 条原厂 `FPT entry | Invalid` 占位项，未做任何修改。

</details>
