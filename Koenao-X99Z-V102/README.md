# 科脑 / 巨械师 MACHINIST X99Z V102（定制版 BIOS）

> **适用主板**：科脑 / 巨械师 MACHINIST X99Z V102（单路 LGA2011-3，非 C612 8 系桌面拆机桥 Intel ME `9.1.37.1002`，16MB SPI 芯片，`$FID = C612RD23`，SMBIOS `MACHINIST / X99Z V102 / C612RD24 / 2020-11-02`，`NCT5532D`）｜**验证状态**：✅ 社区已实测（B 站网友 [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) 12-21 21:34 评论：已经刷上了，目前没问题；前一天反馈的 `_DEF` 缺 ReBAR 选项更新后已通过）  
> **快速入口**：[English Version](README_EN.md)

基于 GitHub Discussion #58 上传包 `C612RD24R.zip` 内原厂底包 [`bak/C612RD24R.BIN`](bak/C612RD24R.BIN)（`$FID = C612RD23`，`2020-11-02`，16MB）深度定制。尽管文件名为 `C612RD24R.BIN`，经前 8MB IFD/ME 实证确认其南桥为 **Intel ME `9.1.37.1002`（非 C612 8 系桌面拆机桥）**、Super-I/O 为 `NCT5532D`，完整保留原厂前 8MB IFD/ME 与硬件驱动，并注入 `SnowModBrandDxe` + `SnowModGopLogoDxe`（`5A90D302` 高分自适应开机 Logo）。刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并通过同源移植自 `HSGM-X99-S680`（原厂 `PciBus` 68,704 B 逐字节一致）的原生 `PciBus` ReBAR 引擎支持 Resizable BAR，配合 `A134S3Pei` 实现 S3 休眠唤醒全状态恢复。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库（`885` 字形：`103` 窄 + `782` 宽），全固件 **0 缺字**、格式符 100% 保留、脏误译黑名单 0 命中。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 休眠恢复 (`SnowMod v5.4`)**：免外挂 EFI 驱动，内置 `A134C001` v5.4 引擎（`IntelSetup = 0x17CB`，诊断变量 `Sm17CBA134D`）、`PpmInitialize` 3 点防覆写补丁（`sigB`）以及 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，默认 `0 mV` 零风险起步；插 E5 v4 自动跳过倍频解锁并保留调压。
* **同源移植原生 ReBAR 开箱即用（免工具）**：经逐字节确认本板原厂 `PciBus`（`68,704 B`，MD5 `d5d6c8a7`）与 `HSGM-X99-S680` 原厂 `PciBus` 100% 一致，同源移植 `HSGM-X99-S680` 原生 ReBAR `PciBus`（`69,440 B`，绑定 `Above 4G Decoding @ Setup[0x3A]`）；甜点版默认开启 `大于 4G 地址解码`、禁用 `CSM` 并同步 `Boot option filter = UEFI only`、`Storage/Video OpROM = UEFI`，清 CMOS 后直接生效，**不需要运行 `ReBarState.exe`**。
* **隐藏菜单解锁 + 四重默认存储同步**：解锁 18 处 `Platform` 隐藏菜单限制（本板 `Form 0x0081` 内存时序菜单原厂已开放）；精确解压重压 LZMA 封装的 `9221315B` 嵌套 `StdDefaults`，同步 `FV[0]` + `9221315B` + `Setup/Platform IFR` + `$SPF` 四重默认存储；同步提供 **`X99ZZH_DEF.ROM` / `X99ZZH_DEF_8M.bin`** 原版默认伴随版兼容无 GOP 老显卡。
* **Win10/11 微码安全旁路**：附带 `WIN10_11_MCUPDATE_TOGGLE.bat`，采用微软签名级微码旁路占位替代。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板型号与芯片组（严禁跨刷）**：本固件**仅限科脑 / 巨械师 MACHINIST X99Z V102（`$FID = C612RD23`，SMBIOS `MACHINIST X99Z V102 / C612RD24`，`2020-11-02`，非 C612 8 系桥 `ME 9.1.37.1002`，16MB SPI Flash，`NCT5532D`）**；**严禁刷入 `HSGM-X99-S680`、`X99-K9` 或其它科脑/巨械师型号！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本二选一）**：
>    * **`[1]` 甜点默认版（`X99ZZH_8M.bin`）**：现代 UEFI GOP 显卡 + GPT 系统盘推荐，开箱即开原生 ReBAR（单开关联动 `Above 4G Decoding`）。
>    * **`[2]` 原版默认版（`X99ZZH_DEF_8M.bin`）**：老显卡、矿卡、无 GOP 亮机卡或 MBR 引导推荐，保留全部魔改功能与菜单解锁但默认恢复原厂 CSM 开启。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（如 `C:\X99Z\`），优先运行 **`FLASH_WINDOWS_X99Z_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**。现代 UEFI 显卡请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G`**。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

1. 解压到**纯英文短路径**（如 `C:\X99Z\`），以管理员身份运行 **`FLASH_WINDOWS_X99Z_BIOS_ONLY.bat`**，选 **`1`**（甜点版）或 **`2`**（原版默认版），核对预检后输入 **`Y`**。（整片 16MB 用 `FLASH_WINDOWS_X99Z_FULL.bat`；DOS 下用 `X_X99Z.bat` / `X_X99Z_NOBACKUP.bat`；编程器整片写 `X99ZZH.ROM` / `X99ZZH_DEF.ROM`。）
2. 刷完重启后**清一次 CMOS**（或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存）。默认负压为 `0 mV`，`偏移符号` 预设为 **`[-]`**；进入 **`Intel 平台设置 → 超频设置`** 按需调节（`5–110 mV`，`5 mV` 步进）。
3. 先用 **CPU-Z / HWiNFO** 检查全核睿频（鸡血）是否已生效：**已生效则无需运行**（实测开启微码旁路可能导致内存延迟增加约 `11–12 ns`）；仅当鸡血未生效时，再右键以管理员身份运行 [`WIN10_11_MCUPDATE_TOGGLE.bat`](WIN10_11_MCUPDATE_TOGGLE.bat) 按 **`Y`** 启用微软签名微码旁路并重启（随时可再次运行按 **`R`** 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。

> [!CAUTION]
> **⚡ v5.4 供电与散热安全警告**：`v5.4` 默认 `PL1 / PL2 = Auto`（CPU 出厂熔丝 TDP），`PL1 Tau` 默认 `1s`。若单烤 FPU/AVX2 需手动调高功耗上限并拉长 `Tau`，供电散热较弱或老化主板严禁盲目拉长窗口或关闭 SVID 长时间烤机！

---

## 🔧 技术详情与校验值

| 文件名 | 大小（字节） | MD5 | SHA-256 |
|---|---:|---|---|
| `bak/C612RD24R.BIN`（原厂 16MB） | `16,777,216` | `199EAC24E9CD278D366B7984DA67B4CF` | `F30150AE8CBE828FD9E3775BE659D9EADF96D98414E43C7D298776439A5ABA63` |
| `X99ZZH.ROM`（甜点 16MB） | `16,777,216` | `60202DE2DDD4FC1B27447837CC9E414D` | `E921C8C997737ECD8D3A8A5DF70B2246EF45E92FEB8D9D89355A9F4DEB2DB941` |
| `X99ZZH_8M.bin`（甜点 8MB，推荐） | `8,388,608` | `B4C708FD2EC5DC1AD4E162109C39E360` | `42D894F067979EC0F7E2DCF9D99DA9283C9EB86034A5A58F91A033FB5EA6DDE8` |
| `X99ZZH_DEF.ROM`（原版默认 16MB） | `16,777,216` | `F58F1231F3700D6492A3141F7DB7CF50` | `C72F05B7E380B2849FFEE8F6C32AC7567C622427EF56652FAABFBAB4065BC12F` |
| `X99ZZH_DEF_8M.bin`（原版默认 8MB） | `8,388,608` | `D6079EF02549C3F89A071C966DDA6720` | `EE2968D6B81ED71BD7A1C17B73F6BDC6E889F3A70DA88B997B7AE224CA8F9C98` |

- **微码清理**：仅移除 `0x306F2`（`0x44`），保留 `0x406F1 (0xB000038)` / `0x406F0 (0x14)` / `0x306F1 (0x14)`，`MPDT` 严格锚定于 `0x698390`（`ffs_end - 0x10`），同步更新 `FIT Type 0x01`。
- **驱动注入**：`A134C001 v5.4`（`Sm17CBA134D`）、`PpmInitialize` 3 点防覆写补丁（`sigB`）、`A134S3Pei`（`@0x6983A0`, `ImageBase=0xFFE983F8`）、`SnowModBrandDxe`（`SnowMod-X99Z-v5.4`）、`SnowModGopLogoDxe`（`5A90D302`）。
- **静态校验**：`x99_rom_inspect.py verify` 全 7 项 `[PASS]`、`x99_bios_localize.py verify` 全 6 项 `[PASS]`（`885` 字形 `0` 缺字、`0` 黑名单）、`UEFIExtract_win64.exe` BIOS 区 `0` 告警。
