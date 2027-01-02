# 劲鲨 JINGSHA X99SE_D3 V1.0（`X94TP001` / ME `9.1.40.1000`，定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `JSSED3ZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `JSSED3ZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `JSSED3ZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `JSSED3ZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `JSSED3ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `JSSED3ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：劲鲨 JINGSHA `X99SE_D3 V1.0`（PCB 丝印 `X99SE` / `2 Channels DDR3` / `LGA2011`，单路 LGA2011-3 双通道 4 槽 DDR3 小板，非 C612 8 系拆机桥 **`ME 9.1.40.1000`**，`PCHSTRP0 = 0x0020D483`，`NCT5532D`，`$FID = X94TP001`，SMBIOS `JIKE / X99SE_D3 / V1.0`，`10/08/2026`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎 [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) 反馈实测结果！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99SE-D3/Jingsha-X99SE-D3-flash-kit.zip) · [📄 原厂底包](原厂底包/YBIOS.rom) ｜ [English](README_EN.md)

基于 [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89) 提供的原厂镜像 [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom)（`16,777,216 B`，`$FID = X94TP001`，SMBIOS `JIKE / X99SE_D3 / V1.0 / JIKE-202610082026`，非 C612 `ME 9.1.40.1000`）深度定制，完整保留原厂前 8 MB IFD/ME、静态 SMBIOS/DMI (`DAF4BF89`) 与原厂原生 Resizable BAR `PciBus`；采用 **`SnowMod v5.6`** 全动态鸡血与三路独立负压引擎。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **严禁与共享 `$FID = X94TP001` 的华南 `X99-4MT PLUS V1.0` 混刷**：虽然本板与 [`Huananzhi-X99-4MT-PLUS-V1.0`](../Huananzhi-X99-4MT-PLUS-V1.0/) 共享 `$FID = X94TP001`，但前 8 MB 南桥基底完全不同——**本板为非 C612 8 系拆机桥（`ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`）**，而 `4MT PLUS` 为正统 C612 服务器南桥（`SPS 3.1.3.72`），**跨刷前 8 MB 必砖**！同样严禁与劲鲨 [`X99-8D3`](../Jingsha-X99-8D3/)（`KLX99017`）、[`X99 V1.0`](../Jingsha-X99-V1.0/)（`KLX99018`）或 [`X99-D8I-PLUS`](../Jingsha-X99-D8I-PLUS/)（`X99-D007`）混刷。
> 2. **选对版本**：MBR 系统盘或无 GOP 老显卡/矿卡（如 `R9 390` 等不支持 ReBAR 的显卡）**必选 `JSSED3ZH_DEF_8M.bin`**。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\JSSED3\`），右键管理员运行 `一键刷写BIOS.bat`，仅写后 8 MB BIOS 区，不动原厂前 8 MB IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下直接开启 `大于 4G 地址解码`**；必须先将 **`视频` 改为 `UEFI`** → `F4` 保存重启 → 禁用 `CSM` → 最后再开启 `Above 4G` / `ReBAR`。若已乱码，断电清 CMOS 即可恢复。

---

## 常见问题速查

| 现象 | 常见原因 | 处理办法 |
| :--- | :--- | :--- |
| **刷甜点预设版后每次重启一直进 BIOS** | 原系统盘为 **MBR 分区（Legacy 引导）**，甜点预设版默认关 CSM 找不到 UEFI 启动项 | 改刷 **`JSSED3ZH_DEF_8M.bin`**；或先在 `PCI 子系统设置` 禁用 `Above 4G`/`ReBAR`，再开启 `CSM` 并将 `存储` 设为 `Legacy`（保持 `视频 = UEFI`） |
| **`R9 390` 等老卡进系统变 `640×480` / 黑白屏** | 老卡不支持 ReBAR / Above 4G 导致驱动加载异常（代码 12/43）回退基本显示适配器 | 改刷 **`JSSED3ZH_DEF_8M.bin`**；若误触灰度滤镜可按 `Win + Ctrl + C` 切换 |
| **刷后黑屏无画面 / 卡代码** | 显卡无 UEFI GOP、显示握手异常或误刷错板 | **禁止再在 Windows 下刷写**；使用**编程器**整片写入 16 MB **`JSSED3ZH_DEF.ROM`**（老卡）或写回 `本机备份/` 原机备份，刷后断电清 CMOS |
| **进系统正常，但进 BIOS 全屏乱码** | `CSM = 启用` 且 `视频 = Legacy` 状态下开启了 `Above 4G` | 断电清 CMOS 立即恢复；后续如需开启 4G/ReBAR，须先改 `视频 = UEFI` 重启并禁用 CSM 后再开 |

---

## 🔧 底层技术细节与校验清单

- **原厂基底**：`原厂底包/YBIOS.rom`（`16,777,216 B`，`$FID = X94TP001`，SMBIOS `JIKE / X99SE_D3 / V1.0` `10/08/2026`，非 C612 `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，`NCT5532D`，`Setup = 0x7E`，`IntelSetup = 0x17EC`，原厂 `GraphicsConsole` / `CsmVideo` 已原生对齐 `800×600`）
- **微码 / FIT / MPDT**：规范化 `FV[2]` 空微码前置 `PAD@0x320FA0` 为全 `0xFF` GUID；从 `FV[3]` 精准移除 `0x000306F2 (rev 0x3D)`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x14)` 与 E5 v4 `0x0406F1 (0x0B000038)`；`MPDT` 固定于 `ffs_end - 0x10`，`FIT[1..3]` 与校验和同步更新，`FIT[4]` 清为 `0xFF`。
- **纯净 NVRAM**：因原厂底包为实机导出，已将 `FV[0]` 重建为仅含单条 `StdDefaults`（`0x1AB4 B`，`State=0xF8` + 尾 GUID）的纯净激活卷，`FV[1]` 擦除为全 `0xFF`，杜绝前机主脏设置残留。
- **驱动栈与功耗墙**：`A134C001 v5.6`（`Jssed3A134D`，含 `SmPerfSnap`、`SmPwrSnap v2`、`EndOfDxe` 与 SVID 冷启 `CC=0x07` 单次防死循环热复位；不锁倍频 `ocBins==7` 安全跳过 `OC_LOCK`）+ `PpmInitialize` 三点防覆写补丁（`sigA`，15,040 B）+ `A134S3Pei v5.6`（原厂 `ACPI Sleep State` 仅开放 `Suspend Disabled`，保持 `0`）。
- **原厂原生 ReBAR 双开关**：逐字节保留原厂 `PciBus`（`69,376 B`），甜点预设版默认启用 `Above 4G Decoding @ Setup[0x48]` 与 `Re-Size BAR Support @ Setup[0x49]`、禁用 `CSM @ Setup[0x75]`、并将 `Storage`/`Video OpROM` 设为 `UEFI`，**无需 `ReBarState.exe`**。
- **菜单解锁与字库**：原地解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)` 与 `PP0_CURT_CFG_CTRL_MSR (0x03A3)`（`Form 0x0081` 与 `$SPF` 原生已开放）；`SimSun 16px` **`924` 字形**（`103` 窄 + `821` 宽），**0 缺字**、术语黑名单 **0** 命中、含 `[Above 4G Decoding]` 防乱码警示。
- **四重默认存储同步**：甜点预设版全量同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含全部 23 项控件及显式 `DefaultId=0/1`）与 `Setup`/`Platform` IFR（`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`Offset Prefix = [-]`、`PL1 Ovrd=启用` / `Auto` / `Tau=56s`、`Package C-State=C0/C1`、关 `C3/C6` / `ASPM` / `L1 Substates` / `MemTest`、关 `CSM`、开 `Above 4G` / `ReBAR`、`OpROM = UEFI`、`Overclocking Lock = 禁用 [反向 raw=1]`）；`_DEF` 完整保留原厂默认值（`0 mV`、原厂 C-State/Tau/CSM/OpROM）。
- **品牌印记**：`AMITSE` 硬编码顶底栏 `SnowMod-X99BIOS` + `SnowModBrandDxe`（`SnowMod-JSSED3-v5.6`，`01/02/2027`，保留 Type 2 原厂 `JIKE / X99SE_D3`）+ `SnowModGopLogoDxe`（`5A90D302`，已将原厂 `7BB28B99` 替换为等长 `PAD`）。
- **推荐负压参考**：甜点预设版预置 `Core = 30 mV` / `CLR = 20 mV` / `SA = 0 mV`（**务必确保 `偏移符号` 为 `[-]`**）；`E5-2673 v3` 等体质良好的处理器可从 `-40/-30 mV` 逐步微调并用 Prime95/OCCT 烤机验证稳定；`PL1/PL2` 设为 `Auto` 时甜点预设版自动按出厂熔丝 TDP `1.2x / 1.4x` 运行并拉长 `Tau = 56s`，散热供电一般时请谨慎手动拉高功耗墙。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
| :--- | ---: | :--- | :--- |
| **`JSSED3ZH.ROM`** | `16,777,216` | `340aff87d7c2411c8475d71fd35b41a8` | `b6d9db6500626f6233370ae87868b437b91783809da7581a2697e879522453c4` |
| **`JSSED3ZH_8M.bin`** | `8,388,608` | `ac08b0c42cd1b4a23cc9768651c5c920` | `e3151f46799dea9e8e657bbb1389f220253a2f11f47ac077bd0bc4f8f3ee50eb` |
| **`JSSED3ZH_DEF.ROM`** | `16,777,216` | `1c492befca26efd71de7485559a1dec4` | `00ce52ac6a22047ce9cff72d78e4a91a371a9fcdff95edd006934718ecd6db9b` |
| **`JSSED3ZH_DEF_8M.bin`** | `8,388,608` | `20b270d88c3f66c6b115a7e1da919a2b` | `57615941740145203d6d5d23af39843ae80259fd871e3c8b778912869afc222d` |
| [`原厂底包/YBIOS.rom`](原厂底包/YBIOS.rom) | `16,777,216` | `f4cfecc7f4795f49299c65fbcf7859ad` | `ad51fbda887dbb6e306ffbff9f4943059c040b2698ff78227fe8764127e7b5f1` |

## 刷写与回退说明

- **Windows 首选（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\JSSED3\`），右键 **`一键刷写BIOS.bat`** → 以管理员身份运行（若先跑 `B` 备份，请保存 `本机备份/`）。
  > Windows 默认关闭整片写入。完整 `.ROM` 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat` 或 `X_DOS_NOBACKUP.bat`（若 16 MB 读取失败，仅可按提示带 `-bios` 刷写 8 MB `.bin`）。
- **编程器与回退**：整片写入 16 MB `JSSED3ZH.ROM`（或 `JSSED3ZH_DEF.ROM`）或写回 `本机备份/` / `原厂底包/YBIOS.rom`，刷后断电清 CMOS。
