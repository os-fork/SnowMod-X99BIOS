# 劲鲨 JINGSHA X99-8D3 烈焰战神（PCB `X99 V1.0Y`，单路 8 槽 DDR3）（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `JS8D3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `JS8D3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `JS8D3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `JS8D3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `JS8D3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `JS8D3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`v5.6`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：劲鲨 JINGSHA X99-8D3 烈焰战神 / 至尊大板（**单路 8 槽 DDR3**，PCB 底部丝印 **`X99 V1.0Y`**，老版 `$FID = KLX99017`，`2019-09-10`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `UEFIExtract` 0 告警审计，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip) · [📄 官方原厂底包备份](原厂底包/X99-8D3.rom) ｜ [English](README_EN.md)

本定制版 BIOS 基于劲鲨 **X99-8D3 烈焰战神（单路 8 槽 DDR3 / PCB `X99 V1.0Y`）**原厂 16 MB 固件 [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom)（`$FID = KLX99017`，日期 `09/10/2019`，`ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`，SMBIOS `X99-D3`；与群友提取的 `劲鲨X99-8D3烈焰战神YBIOS.rom` 除运行态 NVRAM 外逐字节一致）深度打造，为单路 8 槽 DDR3 平台提供开箱即用的**中英对照与批注菜单、动态全核鸡血（`v5.6`）、三路独立降压、S3 睡眠唤醒恢复、原生 Resizable BAR 与完整内存时序解锁**，同时完整保留原厂 IFD/ME 与硬件驱动。

> [!NOTE]
> **勘误说明（2026-12-31）**：早期建档曾误将本板标为“双路”并附带 `Js8d3MpAll` 伴随驱动。经核对实拍 PCB（单 LGA2011-3 底座 + 左右各 4 条 DDR3，底部丝印 `X99 V1.0Y`），本板实为**单路 8 槽 DDR3 大板**。本版已将元数据修正为 `sockets: 1`，原位零挪动移除多余的 `Js8d3MpAll` 与旧 `src/` 目录，并同步升级至 **`v5.6`**（`A134C001 v5.6` + `A134S3Pei v5.6`）。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照；内置 `SimSun 16px` 点阵字库，全固件 0 缺字、显示清晰不乱码。
- **E5 v3 全核鸡血 + 三路独立降压 + S3 恢复（`v5.6`）**：通过 `A134C001` v5.6 主驱动（兼容 `ocBins == 7` 不锁倍频 XE/16xx v3，导出 `SmPerfSnap` / `SmOcSnap` / `SmPwrSnap` 快照）与 32 位 XIP `A134S3Pei` v5.6 睡眠恢复模块，开机与 S3 唤醒自动恢复全核睿频、Ring 频率、负压与功耗墙，并支持在 BIOS 内直接调节 Core / Ring / SA 负压降温（无需反复刷机）。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植同源原生 `PciBus` ReBAR 驱动并与“大于 4G 地址解码”单开关联动，甜点预设版默认已开启纯 UEFI 与 ReBAR，直接释放现代独显性能。
- **隐藏超频、`PP0` 电流墙与内存时序全面解锁**：开放原厂隐藏的超频子菜单、`PP0_CURT_CFG_CTRL_MSR`（`Form 0x03A3` 电流墙）与 `0x0081` 内存时序/电压调节入口。
- **精简微码 & 稳态预设**：精准移除 2 份 `0x306F2` 微码并保留 E5 v4 支持与 `MPDT`，甜点预设版默认启用 `C0/C1` 封装限制与稳态电源参数，降低轻重负载切换掉压风险。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与批次（严禁混刷！）**：
>    - 本固件仅适用 **2019 老版劲鲨 X99-8D3 烈焰战神 / 至尊大板（单路 8 槽 DDR3，PCB 底部丝印 `X99 V1.0Y`，`$FID = KLX99017`，`2019-09-10`）**；
>    - **严禁与 2023 新版 `X99 V1.0`（[`Jingsha-X99-V1.0`](../Jingsha-X99-V1.0/README.md)，`$FID = KLX99018`，`2023-04-21`）混刷**（Discussion #70 已证实误刷必卡 `B7`！）；
>    - **严禁与 `X99-D8I-PLUS`（[`Jingsha-X99-D8I-PLUS`](../Jingsha-X99-D8I-PLUS/README.md)，单路，`$FID = X99-D007`）或其他 `X99-D8` 系列混刷**。
>    - 本固件目前 **⚠️ 暂未实机测试**，刷写前请确保供电稳定，建议留存编程器备用或先完成自动备份。
> 2. **按显卡与系统盘类型选择版本**：**现代支持 UEFI GOP 的显卡 + GPT 系统盘请选甜点预设版（`JS8D3ZH_8M.bin`）**；**MBR 系统盘 / 老显卡 / 无 GOP 亮机卡请选兼容默认版（`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 与 `0 mV`，同时完整保留全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`一键刷写BIOS.bat`**，只刷写 8 MB BIOS 区域，完全不动原厂 IFD 与 Intel ME 分区，安全性最高。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将解压后的 `Jingsha-X99-8D3` 文件夹放到**纯英文短路径**下（如 `D:\JS8D3\`），右键 **`一键刷写BIOS.bat`** → **以管理员身份运行**。脚本会自动进行硬件预检、将当前 BIOS 区备份为 **`本机本机备份/<run>-BIOS备份.bin`**，根据你的选择写入对应镜像并执行 `fc /b` 回读校验（FPT 询问确认时按 **`Y`**）。
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS，或开机进 BIOS 按 **`F3`** 加载优化默认值，再按 **`F4`** 保存重启。
2. 此时超频总开关、动态鸡血、原生 ReBAR、纯 UEFI 与 `C0/C1` 封装限制均已就绪；甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）。
3. 如需降压降温或手动限频，可进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `30` ~ `65` / `[-]` | 甜点预设版默认 `-30 mV` 起步（`5 mV` 步进，最高支持 `1000 mV` 防溢出钳位） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档可提升缓存与内存控制器稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `20` ~ `45` / `[-]` | 甜点预设版默认 `-20 mV`，避免缓存降压过深报 WHEA 错 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前会自动探测 `0x80000310`，若零售 CPU 屏蔽该域则自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C0/C1 状态` / `禁用` / `禁用` | 防止大幅降压后在轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **锁倍频 E5-26xx v3 调整电压偏移时，下方 `偏移符号` 必须选择 `[-]`（负压降压）！**（不锁倍频 E5-16xx v3 / XE 已支持 `[+]` 与固定电压模式。）

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版四重默认全量沿用原厂（`OverClocking Feature = 禁用`、`0 mV`、`Tau = 1s`，`A134C001` 默认跳过不应用任何功耗/电压改写；若后续手动开启超频总开关并保持 `PL1 Ovrd = 启用 / Auto`，则会走 `1.2x / 1.4x TDP`）。供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

### 第三步：按需开启 Windows 10/11 微码安全旁路
- 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`微码开关工具.bat`](微码开关工具.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

| 现象 | 常见原因 | 处理方式 |
| :--- | :--- | :--- |
| 刷完一直进 BIOS、进不了系统 | 误刷甜点预设版（关 CSM），但原盘是 **MBR 分区** | **先关 `大于 4G 地址解码` 与 `Resizable BAR 支持`** → 开 **`CSM 兼容支持`** → **`存储`** 改 `传统模式 (Legacy)`（**`视频`** 保持 `UEFI` 防乱码）→ 保存重启；或直接改刷 **`JS8D3ZH_DEF_8M.bin`** |
| 进系统变 `640×480` / `Microsoft 基本显示适配器` / 黑白屏 | `R9 390` 等老卡与甜点预设版 `Above 4G` / `ReBAR` 冲突，或未装驱动 | 进 BIOS 关 **`大于 4G 地址解码`** 与 **`Resizable BAR 支持`**（或改刷 **`JS8D3ZH_DEF_8M.bin`**）并重装显卡驱动；黑白屏顺手按 `Win + Ctrl + C` |
| 刷完开机黑屏 / 无画面 | 老显卡 / 矿卡无 UEFI GOP 支持 | 清 CMOS 或换亮机卡进系统改刷 **`JS8D3ZH_DEF_8M.bin`** |
| 进 BIOS 全屏乱码 | `CSM 视频 = 传统 (Legacy)` 下开了 `Above 4G` | 断电清 CMOS 恢复；切勿两者同开 |
| 刷完卡代码 `B7` | 主板实为 2023 新版 `X99 V1.0`（`KLX99018`），误刷了本板 `KLX99017` | 使用编程器写回原机备份或改用 [`Jingsha-X99-V1.0`](../Jingsha-X99-V1.0/README.md) 对应 16 MB 镜像（卡码时禁止再使用 Windows 刷写） |

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用甜点预设版（或已在 BIOS 中确保 **`大于 4G 地址解码 (Above 4G Decoding)` = `启用`** 且 **`CSM 兼容支持` = `禁用`**）。
  - 注意：本板已将原生 ReBAR 直接与 **`大于 4G 地址解码`（`Setup[0x39]`）单开关联动**，无需寻找额外的 `Re-Size BAR` 独立开关或运行 `ReBarState.exe`；同时请确保显卡本身与驱动支持 Resizable BAR，且系统盘为 GPT 分区纯 UEFI 启动。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - 使用 `一键刷写BIOS.bat` 的 `R` 恢复已校验的本机 BIOS 备份。
  - **回退到官方原厂底包**：将 [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) 复制到同级目录并执行 `fptw64.exe -f X99-8D3.rom`（或使用编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`微码开关工具.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `JS8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME `9.1.40.1000`，`PCHSTRP0 = 0x0020D783`）与 [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom)（`$FID = KLX99017`，BIOS 日期 `09/10/2019`）逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`X99-D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-JS8D3-v5.6`）与 Type 2 Version（`1.0 / SnowMod-JS8D3-v5.6`）。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **922 字形**（103 半角 + 819 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **单路 `v5.6` 动态鸡血 + S3 恢复（`A134C001 v5.6` + `A134S3Pei v5.6`）**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`、`SA = 0x1684/0x1686`）升级至 `A134C001 v5.6`（`17,920 B`，`diag = Js8d3A134Dig`，含 `SmPerfSnap` / `SmOcSnap` / `SmPwrSnap`、不锁倍频 XE 支持、`EndOfDxe` 与 `ReadyToBoot` 双阶段保护）并更新 `FV[3]` 末尾 32 位 XIP `A134S3Pei v5.6`（`@0x6C3230`、`base = 0xFFEC3288`）；
   - 已原位以等长 `PAD (0xF0)` 零挪动移除多余的 `Js8d3MpAll`（`425CA10D`，槽长 `0x2060 B`）并保留 `PpmInitialize`（`sigB`）三点防覆写补丁。
4. **移植同源原生 `PciBus` Resizable BAR（绑定 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动）**
   - 原厂 `PciBus` 不含 ExtCap `0x15` ReBAR 分支，已从同源 `Koenao-X99D4M4` 移植原生 `PciBus (3C1DE39F)` 并重定位 `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`；甜点预设版中 `Above 4G Decoding` 默认 `Enabled` 且禁用 `CSM`，开箱自动激活原生 ReBAR（免 `ReBarDxe` 与 `ReBarState.exe`）。
5. **全隐藏超频、`PP0` 电流墙与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)` 与 `PP0_CURT_CFG_CTRL_MSR (0x03A3)`，插入 15 B `REF` 开放 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `$SPF (FE612B72)` 内 **2,110 处**指针及 FormSet 包长（`206924 → 206939`）精确 `+15` 平移校验。
6. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 移除 2 份 `0x000306F2` 微码并紧凑前移，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000021`**（2017-03-01）及 `MPDT`，同步维护 `FIT`。
7. **四重默认存储全同步（`v5.6` 甜点基准）**
   - 甜点预设版配置：`OverClocking Feature = Enabled`、`OverClocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`CPU C State = Enabled`、`Package C State limit = C0/C1 (0)`、`CPU C3/C6 = Disabled`、`PL1 Ovrd = Enabled`、`PL1 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`MemTest = Disabled`。
   - 兼容默认版（`JS8D3ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（`OverClocking Feature = Disabled`、`A134C001` 默认跳过不覆写、开启 CSM、关闭 Above 4G/ReBAR、`0 mV`、`Tau = 1s` 等；注意原厂 `OFF_PL1_EN = 1`，若手动开启超频总开关且保持 `PL1 Ovrd = Enabled / Auto`，引擎会按 `1.2x / 1.4x TDP` 处理），完整保留上述全部魔改功能。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`原厂底包/` 文件夹说明**：本目录 [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ JS8D3ZH_DEF_8M.bin                    # 兼容默认版 8MB BIOS 区（保持原厂默认，老显卡/MBR 兼容）
├─ JS8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ JS8D3ZH_DEF.ROM                       # 兼容默认版 16MB 完整镜像（保持原厂默认，老显卡/MBR 兼容）
├─ 一键刷写BIOS.bat                      # SnowMod v6.5
├─ board.json                            # 主板策略、镜像与 SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat        # DOS：16MB 整片刷写脚本
├─ 微码开关工具.bat                      # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # 中英文说明文档
└─ 原厂底包/
   └─ X99-8D3.rom                        # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`v5.6` 甜点默认，Windows `-bios` 首选） | `37b131eb821fec4f310f8789e4b9df2b` | `41309e305fdd555132815bc5d21e3273fc00ad5e677264966e55ff5c48210f03` |
| **`JS8D3ZH_DEF_8M.bin`** | `8,388,608` | 兼容默认版 8MB 纯 BIOS 区（`v5.6` 原厂默认，老显卡/MBR 兼容） | `cdf3b78bbe87deb5c3e0d26f3c603c40` | `30343ad9832de1817677d451b3d9283ac81722e79320f5a706bff7604286bf66` |
| **`JS8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（`v5.6` 甜点默认，前 8MB 与原厂逐字节一致） | `3a0508189f8febc1f83850876d032866` | `9dde24a3d8373c035cd796a3c0da9b23949886b1c3b6bf39807ae2f6574899f8` |
| **`JS8D3ZH_DEF.ROM`** | `16,777,216` | 兼容默认版 16MB 完整镜像（`v5.6` 原厂默认，老显卡/MBR 兼容） | `0126799bdbe68abe8da014460fd1a20b` | `e282762e8dfea4f5734b602bc0a1c462ecb7ecd3573d3a567f0ddfdc522b8a25` |
| [`原厂底包/X99-8D3.rom`](原厂底包/X99-8D3.rom) | `16,777,216` | 原厂 16MB 底包 | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |

</details>
