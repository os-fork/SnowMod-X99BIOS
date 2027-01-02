# 精粤 X99M-G D4/ARGB V2.3 — SnowMod-X99BIOS v5.6

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `本机备份/` 和 `日志/`（兼容读取旧版 `本机备份/`）。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `MGV23ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `MGV23ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> ✅ **社区已实测**｜B 站网友 [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) 12-21 20:03 反馈成功吃上（仅功耗读数偏低）；22:38 更正实际主板为精粤 X99M-G D4/ARGB（官网 id/302）；[你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952) 12-22 07:39 反馈「昨天刷了成功点亮」（此前反馈没找到超频总开关）；[三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185) 12-23 16:44 追加反馈「可以，现在一切正常，功耗正常显示」。欢迎前往 [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions) 反馈稳定性与传感器/ReBAR 表现。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 精粤 (JGINYUE) X99M-G D4/ARGB V2.3（DDR4，单路） |
| `$FID` | `X99MG007`（独立 FID） |
| 原厂 BIOS 日期 | `10/31/2025`（官方压缩包内“原版BIOS”） |
| Super I/O | `NCT5532D`（含 `NCT5532D_SMF`） |
| 原厂镜像 | `原厂底包/X99MG007.bin`（16 MB，`MD5=2d41e98a4fb20a5222c47e644456509a`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂，与 `Jingyue-X99M-D-D3` 同源 |

## 2. 魔改特性（SnowMod-X99BIOS v5.6）

- **微码与鸡血调压**：移除 `0x000306F2` 微码（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 与 `FIT` 指针）；注入 `A134C001` v5.6 动态全核睿频与 IA/CLR/SA 负压驱动 + `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 恢复。
- **原生 Resizable BAR**：保留原厂原生 `PciBus` Resizable BAR 支持（`Above 4G` 偏移 `0x47`，`Re-Size BAR` 偏移 `0x48`），甜点版默认开启。
- **菜单解锁与四重默认同步**：`Platform` IFR 解锁；甜点版默认开启 `Above 4G`、`Re-Size BAR`、`OverClocking Feature`、关闭 `CSM`、OpROM 设 `UEFI`、三路负压前缀 `[-]`（`0 mV`）；同时提供全量恢复原厂默认值的 `_DEF` 伴随版。
- **品牌印记与专业汉化**：`AMITSE` 顶底栏 + `SnowModBrandDxe` (`5A90D301`) + 自适应 `SnowModGopLogoDxe` (`5A90D302`)；`SimSun 16px` 双语汉化（916 字形，0 缺字，含 `Above 4G` 防乱码警示）。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MGV23ZH.ROM` | 16,777,216 B | `6a905f9b321385d6d537362a53ca6754` | `222586f7381d901f45cfb35f85211abacc037de011a0f7745bb0864dc526f842` |
| `MGV23ZH_8M.bin` | 8,388,608 B | `00002fd11b1c0f3222a0310627885fb7` | `75886706ee8f637ea341111c4f98e52520027999bc2bafd2ab09e01ae46d29cf` |
| `MGV23ZH_DEF.ROM` | 16,777,216 B | `437cda896855cf97a46b02b1732cac91` | `0931cab7d4d8297712b7cd62a961d21aa17364b675eaba934d4a9f890aea17b4` |
| `MGV23ZH_DEF_8M.bin` | 8,388,608 B | `e69c2b103d588bfc40266e07eaa74267` | `2c5a8bf1bee5d9ca1339010d32b38abcfcead1f3848637d808b29548b1982497` |

## 4. 刷写说明

- **防混刷提示**：请核对 PCB 丝印为 **精粤 X99M-G D4/ARGB V2.3**（DDR4，`$FID=X99MG007`），严禁与 `X99M GAMING D4/ARGB` (`X9MPA005`) 或其他版本混刷！
> Windows 默认关闭整片写入。完整 ROM 仅供核对板型后使用编程器恢复。
- **DOS 刷写**：使用 `X_DOS.bat`（带备份）或 `X_DOS_NOBACKUP.bat`。
- **编程器**：使用编程器整片写入 16 MB `MGV23ZH.ROM`（或 `MGV23ZH_DEF.ROM`），刷后断电清 CMOS。
