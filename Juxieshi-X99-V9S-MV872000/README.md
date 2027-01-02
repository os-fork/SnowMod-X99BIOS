# 巨械师 MACHINIST X99-V9S（新批次 MV872000，定制版 BIOS）

> **固件选版 · 下载前必看**：不带 `_DEF` 的正式固件是**甜点预设版**；带 `_DEF` 的是**兼容默认版**。兼容默认版仍保留本板 SnowMod 魔改功能，仅采用兼容性默认设置，并非未修改的原厂 BIOS。不确定显卡 GOP、引导方式或供电散热时，优先选兼容默认版（须先核对 PCB/$FID 与本板刷写说明）。8MB BIOS 区与 16MB 整片不能混用。

| 中文版本与容量 | 实际固件文件名（保持不变） |
| --- | --- |
| 🛡️ 兼容默认版（DEF） · 8MB BIOS 区 | `V9SMVZH_DEF_8M.bin` |
| ⚡ 甜点预设版 · 8MB BIOS 区 | `V9SMVZH_8M.bin` |
| 🛡️ 兼容默认版（DEF） · 16MB 整片 | `V9SMVZH_DEF.ROM` |
| ⚡ 甜点预设版 · 16MB 整片 | `V9SMVZH.ROM` |


> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **兼容默认版（`_DEF`）** | `V9SMVZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡 / 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点预设版** | `V9SMVZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设（`-30/-20 mV`、`56s`、`C0/C1`） | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **适用主板**：巨械师 MACHINIST X99-V9S 新批次（单路 LGA2011-3 DDR4，非 C612 8 系芯片组 / `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，**`NCT6796D`**，`$FID = MV872000`，`2026-07-08`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-V9S-MV872000/Juxieshi-X99-V9S-MV872000-flash-kit.zip) ｜ [English](README_EN.md)

基于本地原厂包 `巨械师-X99-V9S.zip` 内 [`原厂底包/X99V9S.bin`](原厂底包/X99V9S.bin)（`$FID = MV872000`，`2026-07-08`，`NCT6796D_SMF`）深度定制，完整保留原厂前 8 MB IFD/ME 与静态 SMBIOS/DMI (`DAF4BF89`)；提供中英对照与批注菜单、`A134C001` **v5.6** 全动态鸡血与三路独立负压、`A134S3Pei` S3 唤醒保活、原厂原生 `PciBus` Resizable BAR 双开关与隐藏菜单解锁。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **严禁与旧批次 `G796K010` 混刷**：本固件**仅限 `$FID = MV872000`（`2026-07-08`，`NCT6796D`）新批次**；**严禁与仓库旧批次 [`Juxieshi-X99-V9S`](../Juxieshi-X99-V9S/)（`$FID = G796K010`，`2025-09-05`）、`X99-K9` / `K9-D3` 或其他品牌 X99 混刷！**
> 2. **选对版本**：MBR 系统盘或无 GOP 老显卡/矿卡**必选 `V9SMVZH_DEF_8M.bin`**。
> 3. **优先只刷 8 MB BIOS 区**：解压到纯英文短路径（如 `C:\V9SMV\`），管理员运行 `一键刷写BIOS.bat`，仅刷后 8 MB 不动原厂 IFD/ME。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 或开启 CSM 时，**切勿在 `视频 = 传统模式 (Legacy)` 下开启 `大于 4G 地址解码`**；若已乱码，断电清 CMOS 即可恢复。

---

## 🔧 底层技术细节与校验清单

- **原厂基底**：`原厂底包/X99V9S.bin`（`16,777,216 B`，`$FID = MV872000`，`2026-07-08`，`ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，`Setup = 0x6E`，`IntelSetup = 0x17CA`）
- **微码 / FIT / MPDT**：精准移除 `0x000306F2 (rev 0x43)`，保留 `0x0406F0`、`0x0406F1 (0xB000036)`、`0x0306F0`、`0x0306F1`；`MPDT` 固定于 `ffs_end - 0x10`，`FIT @ 0xFFD90000` 同步完成。
- **驱动栈与功耗墙**：`A134C001 v5.6`（`V9sMvA134Dig`，默认模式 0 等同全动态鸡血）+ `PpmInitialize` 3 点防覆写补丁（`sigB` `15,008 B`）+ `A134S3Pei v5.6`（`FV[2] @ 0x6DE510`，`base=0xFFEDE568`）。
- **原厂原生 ReBAR 双开关**：逐字节保留原厂 `PciBus`（`69,216 B`），甜点预设版默认启用 `Above 4G Decoding @ Setup[0x36]` 与 `Re-Size BAR Support @ Setup[0x37]`、禁用 `CSM @ Setup[0x61]`，**无需 `ReBarState.exe`**。
- **菜单解锁与字库**：解锁 `0x03F0`、`0x007D`/`0x007E`、`0x0381`、`0x03A3 (PP0)`；`$SPF` 原生含 `Form 0x0081` 唯一 `QID` 入口指针；`SimSun 16px` **`910` 字形**（`103` 窄 + `807` 宽），**0 缺字**、术语黑名单 **0** 命中；四重默认存储完全同步。
- **品牌印记**：`AMITSE` 顶底栏 `SnowMod-X99BIOS` + `SnowModBrandDxe`（`SnowMod-V9SMV-v5.6`，`01/01/2027`，保留 Type 2 原厂 `MACHINIST / X99-V9S`）+ `SnowModGopLogoDxe`（`5A90D302`）。

| 文件 | 大小 | MD5 | SHA-256 |
|---|---|---|---|
| `原厂底包/X99V9S.bin` | `16,777,216` B | `95a00ea71e02ad12892b7385f7998015` | `8d59be9f4d38a2ec605901d48b0e26df67cb49fed0adbdea65a84cb8cd13d3bb` |
| `V9SMVZH.ROM` | `16,777,216` B | `44836799659c9c17212794ce144e3bf4` | `dc4800f3e211381612cfcff57641bffeb40fb4761fc97576eb16a89a1e7fd261` |
| `V9SMVZH_8M.bin` | `8,388,608` B | `0f5061caf433893ed1a279934ef262fa` | `39ed09c122f35b564627e42033ffb85af2549282d65a4b57f42b11e04ddda6f7` |
| `V9SMVZH_DEF.ROM` | `16,777,216` B | `272f0ab4cbafd1d2b1c415bad49e147e` | `6291434350c66e1aee1e54b9c053171cc03bcb64269e4df38732b6e348706a35` |
| `V9SMVZH_DEF_8M.bin` | `8,388,608` B | `70116add4076fd7cd21dbb9513c00c9d` | `9c1d0895b053247d67713e872ac1de74f7c39c54812bd8aae8dfeb4ecf45ba0b` |
