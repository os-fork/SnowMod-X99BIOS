# 华南金牌 X99-4MF（V1.0，定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `X94MFZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `X94MFZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `X94MFZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `X94MFZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `X94MFZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `X94MFZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：华南金牌 X99-4MF V1.0（单路 LGA2011-3 DDR4，桌面 8 系南桥 / ME `9.1.30.1008`，NCT5532D，16MB SPI 芯片，`$FID = X94MF005`）｜**验证状态**：🧪 静态全检通过，待实机回传  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94MF/Huananzhi-X99-4MF-flash-kit.zip) ｜ [English README](README_EN.md)

基于华南金牌官网 `X99-4MF` 官方包 [`X99-4MF2023-11-20.rar`](https://huananzhi.com/attach/Drive/X99-4MFDrive/X99-4MF2023-11-20.rar)（`图形LOGO_X99-4MF V1.0增加Resizable BAR_005_2023-11-20`，`$FID = X94MF005`，SMBIOS `HUANANZHI / X99-4MF / HNZ-202311202023`，`BIOS Message: X94MF Ver:005 11/20/2023 14:08:13`）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。免外挂驱动开箱即用：直接在中文对照与批注菜单中调节 IA/CLR/SA 三路独立负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **中英对照与批注菜单 + `SimSun 16px` 点阵字库**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；全固件 **925 字形**（103 半角 + 822 宽字形），0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压（`A134C001` v5.6）**：内置 `A134C001` v5.6（搭配 `PpmInitialize` 3 点防覆写补丁 + `A134S3Pei` v5.6），甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd = 启用` / `Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Package C State = C0/C1`（`_DEF` 保持原厂保守默认 `0 mV`）；支持 `SmOcSnap` 免驱动快照与 E5-16xx v3 不锁倍频调节，E5 v4 可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR），甜点预设版四重默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 稳定性调优**：解锁 `超频设置 (0x03F0)`、`页面策略 (0x007D)`、`XE 倍频限制 (0x0381)`（`内存训练 (0x007E)` 与 `内存时序与电压手动调节 (0x0081)` 原厂已开放），默认关闭 C3/C6、PCH DMI ASPM、PCIe L1 Substates 与 MemTest，降低降压待机冻屏及掉卡风险。
* **三层品牌印记**：更新 `AMITSE` 顶底栏与 `SnowModBrandDxe` (`5A90D301`) SMBIOS（保留 Type 2 原厂厂商与型号 `HUANANZHI / X99-4MF`），并注入自适应 `SnowModGopLogoDxe` (`5A90D302`) 开机 Logo。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与芯片组**：本固件**仅限 华南金牌 X99-4MF V1.0**（DDR4，桌面 8 系南桥 `PCHSTRP0=0x0020D7A2` / `ME 9.1.30.1008`，`$FID=X94MF005`，16MB SPI Flash）；**严禁与 DDR3 版 `X99-4MT PLUS (X94TP001)` 或正统 C612 平台 `X99-AD3 V3.0/V4.5 (X9AD3010)` 混刷！** 混刷必黑屏。
> 2. **选对版本**：请严格按上方「选版必看」选择；**MBR 系统盘与不支持 ReBAR 的老卡/矿卡必选 `X94MFZH_DEF_8M.bin`**。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（如 `C:\X94MF\`），以管理员身份运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`**。现代 UEFI 显卡请直接刷甜点预设版并清 CMOS，或按顺序：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**。若已乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

1. 解压到纯英文短路径（如 `C:\X94MF\`），右键管理员运行 **`一键刷写BIOS.bat`**，核对型号后按提示输入 `Y`（自动备份到 `本机备份/` 并回读校验）。
2. 重启后**清一次 CMOS**（或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启）。进入 **`Intel 平台设置 → 超频设置`** 按需调节降压（**务必确认偏移符号为 `[-]`**；供电散热偏弱请调低 `PL1 Tau` 或改刷 `_DEF`）。
3. 先用 CPU-Z / HWiNFO 检查全核睿频是否生效；仅当 Win10/11 下鸡血未生效时，再以管理员运行 `微码开关工具.bat` 按 `Y` 启用微软签名级微码旁路（随时按 `R` 无损还原）。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告**：甜点预设版默认 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto (1.2x / 1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`C0/C1`；`_DEF` 伴随版保持原厂保守默认（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。供电散热偏弱、无风道直吹或 MOS 管老化的主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd` 或改刷 `_DEF`。

---

## 🔧 技术细节、文件清单与校验值

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记**：前 8MB（IFD + ME `9.1.30.1008`）与 [`原厂底包/X94MF005.bin`](原厂底包/X94MF005.bin) 逐字节一致；`AMITSE` 顶底栏更新为 `SnowMod-X94MF-v5.5`；`SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0/1、Type 2 Version (`V1.0 / SnowMod-v5.5`) 与首条 Type 11（保留 Type 2 原厂厂商/型号）；注入自适应 `SnowModGopLogoDxe` (`5A90D302`) 并原地等长 `PAD` 替换 `7BB28B99`。
2. **`A134C001` v5.6 + `A134S3Pei` v5.6 + `PpmInitialize` 3 点补丁**：针对 `IntelSetup (0x17CB)` 注入 `A134C001` v5.6（`14,848 B` PE，诊断变量 `X94MFA134Dg`）与 `A134S3Pei` v5.6（`FV[2]` `VTF` 前原地切分 `PAD`）；`PpmInitialize (3FFCAE95)` 应用标准 3 点防覆写补丁并重算 CheckSum。
3. **精准微码清理**：从 `FV[2]` `17088572` 仅移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1`、`0x0406F0`、`0x0406F1 rev 0x0B000038` 与 `MPDT`（固定于 `0x6AEC30`），同步更新 `FIT Type 0x01`。
4. **原生 `PciBus` ReBAR + 四重默认全同步**：反汇编确认 `Setup` 读取长度 `0x7E`，`Setup[0x47]` = Above 4G Decoding、`Setup[0x48]` = Re-Size BAR Support；已完整同步 `FV[0] StdDefaults`、LZMA 封装 `9221315B`、`FE612B72 ($SPF)`（Setup 7 项 + IntelSetup 13 项基础 + v5.5 10 项）、`Setup/Platform IFR`（含 `CSM Support` 与 `Re-Size BAR` 显式 `0x5B` 默认值）；`X94MFZH_DEF*` 保留全部魔改与汉化，四重默认恢复原厂。
5. **双语汉化与字库**：`Setup`（left `696` / help `156`）、`Platform`（left `4319` / help `860`）、`AMITSE`（`164` 词条），`SimSun 16px` 共 `925` 字形（103 半角 + 822 宽字形），0 缺字、0 黑名单、格式符 100% 保留。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-4MF/
├─ X94MFZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X94MFZH_DEF_8M.bin                   # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡/MBR 必选）
├─ X94MFZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X94MFZH_DEF.ROM                      # 兼容默认版 16MB 完整镜像（保持原厂默认，编程器恢复用）
├─ 一键刷写BIOS.bat                      # SnowMod v6.5
├─ board.json                           # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat       # DOS：16MB 整片刷写脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md             # 中英文说明文档
└─ 原厂底包/
   └─ X94MF005.bin                      # 原厂 16MB 底包（$FID = X94MF005）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X94MFZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `26c88ab5617cb0f8c6d6e3d600ba6c0a` | `0054f9d24678583def287d9c9c1e2f3ec8acf035d8a7d4500bf9174498c9339c` |
| **`X94MFZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（保持原厂默认，MBR / 老显卡兼容） | `7136611165d4cf34ccf4e65dcf035eac` | `3b2177f8b01c58053060d2675604e2967c1c24f089e5b282880759ea78334e9e` |
| **`X94MFZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `bb84ca01624a60567da56d9a407cc2cf` | `3b722b3bbe8dd8732634d658fff31fe4625e92a67eaee7b84d4f9e4ba29a29f3` |
| **`X94MFZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认） | `6842cb245c5773c1f76eb46d1411f8b5` | `85447366acb78c4db6c6a418ec889e8022ddad768a4098c6ab3defaf34da1c9b` |
| [`原厂底包/X94MF005.bin`](原厂底包/X94MF005.bin) | `16,777,216` | 原厂 16MB 底包（`X94MF005`，2023-11-20） | `3288856e228388f4e9d511df74da115a` | `c7b5c61340770cde6a07d38064607c51005a08c6298a6a4713a47037f1870702` |

</details>
