# 华南金牌 X99-QD4 V3.0（定制版 BIOS）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `QD4V30ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `QD4V30ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 **X99-QD4 V3.0**（单路 LGA2011-3，16MB SPI 芯片，`$FID = H81X9903`，出厂 SMBIOS `V0.1 693H` / `2024-03-09`）｜**验证状态**：⚠️ 未实机测试  
> **官方页面**：[X99-QD4 V3.0 - 华南金牌](https://huananzhi.com/list_6/152.html)  
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V3.0/X99-QD4-V3.0-flash-kit.zip)

基于华南金牌 **X99-QD4 V3.0** 官方原厂 16MB 固件 [`bak/QD4V01.bin`](bak/QD4V01.bin)（`X99-QD4 V0.1 693H 24-03-09 出厂BIOS`）深度定制，完整保留原厂 IFD/ME、`$SGN$`（`03/09/2024`）、SMBIOS/DMI（`V0.1 693H`）及全部原厂硬件驱动。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR 独立降压（`v5.5`）**：免外挂 EFI 驱动，内置 `A134C001` v5.5 引擎（搭配原厂未改动的 `PpmInitialize` 规避锁频风险）与 `A134S3Pei` S3 唤醒恢复，甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 也可直插使用。
* **自带原生 ReBAR（免工具）**：移植同源原生 `PciBus` 并绑定 `大于 4G 地址解码`，清 CMOS 后开箱生效，**不需要再运行 `ReBarState.exe`**。
* **开箱稳定性优化**：默认调优 C-State（C0/C1 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win10/11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win10/11。

---

## ⚠️ 刷前必看（重要提示）

> [!CAUTION]
> 1. **核对主板型号与共享 `$FID` 说明**：本版与 [`Huananzhi-X99-QD4-V1.0`](../Huananzhi-X99-QD4-V1.0/README.md)（DDR4）及 [`Huananzhi-X99-QD3`](../Huananzhi-X99-QD3/README.md)（DDR3）共享 `$FID = H81X9903`。**严禁与 DDR3 的 `X99-QD3` 跨内存类型混刷（混刷必不开机）！**与 `QD4-V1.0` 逐字节比对，前 8 MB（IFD+ME）、NVRAM、FIT、微码与 264/266 个功能 FFS 完全一致，仅 `$SGN$`（`03/09/2024 Ver: X99-QD4 693H`）与静态 SMBIOS（`V0.1 693H`）不同；**本版当前为 ⚠️ 未实机测试**，请务必先保留备份，建议优先只刷 8MB BIOS 区。
> 2. **选对版本**：请严格按上方「选版必看」对照表选择；**MBR 系统盘与不支持 ReBAR 的老卡必选 `QD4V30ZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：使用 `一键刷写BIOS.bat` 最安全，不动原机 ME 和网卡 MAC，且刷前会自动备份 `backups/<run>-bios.bin`。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）
1. 下载并解压刷写套件到**纯英文短路径**（例如 `D:\QD4V30\`，不要放桌面或带中文的文件夹）。
2. 以管理员身份运行 `一键刷写BIOS.bat`，核对型号、PCB 版本和引导模式。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `backups/`，写入后回读校验。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第 2 步：清 CMOS & 按需调降压
1. 刷完重启，进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启（或关机断电清 CMOS）。
2. 甜点版默认已启用超频总开关、原生 ReBAR 及 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 版为 `0 mV` 原厂默认）。如需手动微调，进入 **`Intel 平台设置 → 超频设置`**。

> [!CAUTION]
> **⚡ v5.5 供电与散热安全警告**：供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机！

### 第 3 步：按需开启 Win10/11 微码开关（仅 E5 v3 鸡血需要）
先用 **CPU-Z / HWiNFO** 检查全核睿频是否已生效：**已生效则无需运行**；仅当鸡血未生效时，再以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。

---

## 🔧 文件清单与校验值（MD5 / SHA-256）

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| `bak/QD4V01.bin`（官方原厂 16MB 底包） | `16,777,216` | `b40a9908c496d1e36c77761d6a44a490` | `7c7abaf8c33041e4272da4bb65020b31692279ef81b9ad01faead5fd7258711d` |
| `QD4V30ZH.ROM`（16MB 甜点默认版） | `16,777,216` | `2d99b6e13f4860fa204f4dcd52938a32` | `0df2dd7099a98ea22ee57288a2cb41a61d48938f76b09a2346dcffbcac393a34` |
| `QD4V30ZH_8M.bin`（8MB 甜点默认版 · 推荐） | `8,388,608` | `47e6dc02cc7bd4d4879f58cc6a587d2d` | `21698f8e0be9b484c56e0bbf49ba75c5e2b1cf38fdc8fa3bd1dab279d1c5d3fc` |
| `QD4V30ZH_DEF.ROM`（16MB 原版默认版） | `16,777,216` | `0e34a1506d62d2b7f11aca4c185f6f5e` | `e6d31b449de851757463d259cc7147d01e2da51f6f13f8c7f1d2abdb0a8ba37a` |
| `QD4V30ZH_DEF_8M.bin`（8MB 原版默认版） | `8,388,608` | `b675a4b77b5309211fd867434107b9d8` | `733e56cef4e983ca82c7bc235f245130e01cc1b1a7c786a54c616561d4b25c76` |
