# 科脑 / 巨械师 MACHINIST X99Z V102（定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `X99ZZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `X99ZZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `X99ZZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `X99ZZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `X99ZZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `X99ZZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：科脑 / 巨械师 MACHINIST X99Z V102（单路 LGA2011-3，非 C612 8 系桌面拆机桥 Intel ME `9.1.37.1002`，16MB SPI 芯片，`$FID = C612RD23`，SMBIOS `MACHINIST / X99Z V102 / C612RD24 / 2020-11-02`，`NCT5532D`）｜**验证状态**：✅ 社区已实测（B 站网友 [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) 12-21 21:34 评论：已经刷上了，目前没问题；前一天反馈的 `_DEF` 缺 ReBAR 选项更新后已通过；B 站网友 [黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001) 12-23 19:02 反馈：已刷上可用，并问「刷了之后没有关核心的功能了么，找了半天没找到」）  
> **快速入口**：[English Version](README_EN.md)

基于 GitHub Discussion #58 上传包 `C612RD24R.zip` 内原厂底包 [`原厂底包/C612RD24R.BIN`](原厂底包/C612RD24R.BIN)（`$FID = C612RD23`，`2020-11-02`，16MB）深度定制。尽管文件名为 `C612RD24R.BIN`，经前 8MB IFD/ME 实证确认其南桥为 **Intel ME `9.1.37.1002`（非 C612 8 系桌面拆机桥）**、Super-I/O 为 `NCT5532D`，完整保留原厂前 8MB IFD/ME 与硬件驱动，并注入 `SnowModBrandDxe` + `SnowModGopLogoDxe`（`5A90D302` 高分自适应开机 Logo）。刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并通过同源移植自 `HSGM-X99-S680`（原厂 `PciBus` 68,704 B 逐字节一致）的原生 `PciBus` ReBAR 引擎支持 Resizable BAR，配合 `A134S3Pei` 实现 S3 休眠唤醒全状态恢复。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库（`885` 字形：`103` 窄 + `782` 宽），全固件 **0 缺字**、格式符 100% 保留、脏误译黑名单 0 命中。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 休眠恢复 (`SnowMod v5.6`)**：免外挂 EFI 驱动，内置 `A134C001` v5.6 引擎（`IntelSetup = 0x17CB`，诊断变量 `Sm17CBA134D`）、`PpmInitialize` 3 点防覆写补丁（`sigB`）以及 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，甜点预设版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`（`_DEF` 保持 `0 mV` 原厂默认）；插 E5 v4 自动跳过倍频解锁并保留调压。
* **同源移植原生 ReBAR 开箱即用（免工具）**：经逐字节确认本板原厂 `PciBus`（`68,704 B`，MD5 `d5d6c8a7`）与 `HSGM-X99-S680` 原厂 `PciBus` 100% 一致，同源移植 `HSGM-X99-S680` 原生 ReBAR `PciBus`（`69,440 B`，绑定 `Above 4G Decoding @ Setup[0x3A]`）；甜点预设版默认开启 `大于 4G 地址解码`、禁用 `CSM` 并同步 `Boot option filter = UEFI only`、`Storage/Video OpROM = UEFI`，清 CMOS 后直接生效，**不需要运行 `ReBarState.exe`**。
* **隐藏菜单解锁 + 默认值按字段同步**：解锁 18 处 `Platform` 隐藏菜单限制（本板 `Form 0x0081` 内存时序菜单原厂已开放）；精确解压重压 LZMA 封装的 `9221315B` 嵌套 `StdDefaults`，按已确认的字段同步 `FV[0]` + `9221315B` + `Setup/Platform IFR` + `$SPF` 四重默认存储；同步提供 **`X99ZZH_DEF.ROM` / `X99ZZH_DEF_8M.bin`** 原版默认伴随版兼容无 GOP 老显卡。

> 主版本的两份 `Setup` 沿用底包的不同布局。FV[0] 长度为 `0x72`，嵌套记录为 `0x80`。CSM、启动过滤、存储和显卡 OpROM 分别对应 `65/69/6B/6C` 与 `73/77/79/7A`（十六进制）。Above 4G 在 FV[0] 的 `0x3A` 为 1，嵌套记录中的对应字段尚未确认。

* **Win10/11 微码安全旁路**：附带 `微码开关工具.bat`，采用微软签名级微码旁路占位替代。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与芯片组（严禁跨刷）**：本固件**仅限科脑 / 巨械师 MACHINIST X99Z V102（`$FID = C612RD23`，SMBIOS `MACHINIST X99Z V102 / C612RD24`，`2020-11-02`，非 C612 8 系桥 `ME 9.1.37.1002`，16MB SPI Flash，`NCT5532D`）**；**严禁刷入 `HSGM-X99-S680`、`X99-K9` 或其它科脑/巨械师型号！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本二选一）**：
>    * **`[1]` 甜点预设版（`X99ZZH_8M.bin`）**：现代 UEFI GOP 显卡 + GPT 系统盘推荐，开箱即开原生 ReBAR（单开关联动 `Above 4G Decoding`）。
>    * **`[2]` 兼容默认版（`X99ZZH_DEF_8M.bin`）**：老显卡、矿卡、无 GOP 亮机卡或 MBR 引导推荐，保留全部魔改功能与菜单解锁但默认恢复原厂 CSM 开启。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（如 `C:\X99Z\`），优先运行 **`一键刷写BIOS.bat`** 仅刷后 8MB，不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 兼容默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。现代 UEFI 显卡请直接刷甜点预设版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G`**。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
2. 刷完重启后**清一次 CMOS**（或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存）。默认负压为 `0 mV`，`偏移符号` 预设为 **`[-]`**；进入 **`Intel 平台设置 → 超频设置`** 按需调节（`5–110 mV`，`5 mV` 步进）。
3. 按文件名选择固件，核对完整型号后输入 `Y`。脚本先备份到 `本机备份/`，写入后回读校验。

> [!CAUTION]
> **⚡ v5.6 供电与散热安全警告（必读）**：`v5.6` **甜点预设版**默认已开启 `PL1 Ovrd = 启用`、`PL1 / PL2 = Auto`（按 CPU 出厂熔丝 TDP **`1.2x / 1.4x`** 运行）、`长期功耗时间窗口 (PL1 Tau) = 56s`、`Core -30 mV` / `CLR -20 mV` / `SA 0 mV` 与 `C0/C1`；**`_DEF` 伴随版保持原厂保守默认**（`0 mV`、`1.0x / 1.2x TDP`、`Tau = 1s`）。**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，建议将 `PL1 Tau` 调回 `1s` / 关闭 `PL1 Ovrd`（或改刷 `_DEF` 版），严禁盲目拉高瓦数或关闭 SVID 通信长时间烤机，以免烧毁供电！**

---

## 🔧 技术详情与校验值

| 文件名 | 大小（字节） | MD5 | SHA-256 |
|---|---:|---|---|
| `原厂底包/C612RD24R.BIN`（原厂 16MB） | `16,777,216` | `199EAC24E9CD278D366B7984DA67B4CF` | `F30150AE8CBE828FD9E3775BE659D9EADF96D98414E43C7D298776439A5ABA63` |
| `X99ZZH.ROM`（甜点 16MB） | `16,777,216` | `07A2987B1BB25DEC41880F1B7368B7E1` | `563EBE8A879C5EF9F6E0B5EC4638404D95F06BD6737594C0DDDCBFE635E0E406` |
| `X99ZZH_8M.bin`（甜点 8MB，推荐） | `8,388,608` | `8D3B12C8E447318E9DEA0F8BB81D0C2A` | `47CF9E88BAAEE6DCE64D7BC7D82C0EAF9EEBA9C965F96C09E76CF8876B7EB113` |
| `X99ZZH_DEF.ROM`（原版默认 16MB） | `16,777,216` | `C0F713AF426D555F97C2166200E7D6A3` | `13754737910475291766E65076EBC463BD76B68D32192CC36284672243A33DE1` |
| `X99ZZH_DEF_8M.bin`（原版默认 8MB） | `8,388,608` | `9B4EF0AB98056855DAF7C1DCFCFB1C50` | `EDBEB5368B35E6ABCD716903961AC632DA160FB6917BFB8623214CD76E397B16` |

- **微码清理**：仅移除 `0x306F2`（`0x44`），保留 `0x406F1 (0xB000038)` / `0x406F0 (0x14)` / `0x306F1 (0x14)`，`MPDT` 严格锚定于 `0x698390`（`ffs_end - 0x10`），同步更新 `FIT Type 0x01`。
- **驱动注入**：`A134C001 v5.6`（`Sm17CBA134D`）、`PpmInitialize` 3 点防覆写补丁（`sigB`）、`A134S3Pei`（`@0x6983A0`, `ImageBase=0xFFE983F8`）、`SnowModBrandDxe`（`SnowMod-X99Z-v5.6`）、`SnowModGopLogoDxe`（`5A90D302`）。
- **静态校验**：`x99_rom_inspect.py verify` 全 7 项 `[PASS]`、`x99_bios_localize.py verify` 全 6 项 `[PASS]`（`885` 字形 `0` 缺字、`0` 黑名单）、`UEFIExtract_win64.exe` BIOS 区 `0` 告警。
