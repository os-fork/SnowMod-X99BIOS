# 精粤 X99M-G D4/ARGB V2.3 — SnowMod-X99BIOS v5.4

> ✅ **社区已实测**｜B 站网友 [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) 12-21 20:03 反馈成功吃上（仅功耗读数偏低）；22:38 更正实际主板为精粤 X99M-G D4/ARGB（官网 id/302）。欢迎前往 [GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions) 反馈稳定性与传感器/ReBAR 表现。

## 1. 主板与底包信息

| 项目 | 数值 |
| :--- | :--- |
| 品牌 / 型号 | 精粤 (JGINYUE) X99M-G D4/ARGB V2.3（DDR4，单路） |
| `$FID` | `X99MG007`（独立 FID） |
| 原厂 BIOS 日期 | `10/31/2025`（官方压缩包内“原版BIOS”） |
| Super I/O | `NCT5532D`（含 `NCT5532D_SMF`） |
| 原厂镜像 | `bak/X99MG007.bin`（16 MB，`MD5=2d41e98a4fb20a5222c47e644456509a`） |
| 前 8 MB (`IFD+ME`) | 逐字节保留原厂，与 `Jingyue-X99M-D-D3` 同源 |

## 2. 魔改特性（SnowMod-X99BIOS v5.4）

- **微码与鸡血调压**：移除 `0x000306F2` 微码（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 与 `FIT` 指针）；注入 `A134C001` v5.4 动态全核睿频与 IA/CLR/SA 负压驱动 + `PpmInitialize` 三点防覆写 + `A134S3Pei` S3 恢复。
- **原生 Resizable BAR**：保留原厂原生 `PciBus` Resizable BAR 支持（`Above 4G` 偏移 `0x47`，`Re-Size BAR` 偏移 `0x48`），甜点版默认开启。
- **菜单解锁与四重默认同步**：`Platform` IFR 解锁；甜点版默认开启 `Above 4G`、`Re-Size BAR`、`OverClocking Feature`、关闭 `CSM`、OpROM 设 `UEFI`、三路负压前缀 `[-]`（`0 mV`）；同时提供全量恢复原厂默认值的 `_DEF` 伴随版。
- **品牌印记与专业汉化**：`AMITSE` 顶底栏 + `SnowModBrandDxe` (`5A90D301`) + 自适应 `SnowModGopLogoDxe` (`5A90D302`)；`SimSun 16px` 双语汉化（916 字形，0 缺字，含 `Above 4G` 防乱码警示）。

## 3. 镜像校验值

| 文件 | 大小 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- |
| `MGV23ZH.ROM` | 16,777,216 B | `0a56ef86c15e9bde49b103346c50482b` | `daa40c743750c82d45ad6b35631da2a093dc74a7d97a8a419955b1d58a36cf90` |
| `MGV23ZH_8M.bin` | 8,388,608 B | `b65608f81fe17646c77962bb3c4fea01` | `5c2b58e19aab7177d29805b362f0529afdf84d5d8c5187f21db9dda05f148164` |
| `MGV23ZH_DEF.ROM` | 16,777,216 B | `9ac10b2827b150ac538d4e3a225834c2` | `3e4f57d8b911c6b3c86ffa8414dea7f3271a95d61052203ea6f447a2a6810288` |
| `MGV23ZH_DEF_8M.bin` | 8,388,608 B | `843e05c9eabb96658357fc371095ac71` | `98c842d3b0accfaaecf36bb1d4f8ce0d44e7774e4759a41c20ad7eff04d7dfc1` |

## 4. 刷写说明

- **防混刷提示**：请核对 PCB 丝印为 **精粤 X99M-G D4/ARGB V2.3**（DDR4，`$FID=X99MG007`），严禁与 `X99M GAMING D4/ARGB` (`X9MPA005`) 或其他版本混刷！
- **Windows 刷写**：以管理员身份运行 `FLASH_WINDOWS_MGV23_BIOS_ONLY.bat`（仅刷 BIOS 区，推荐）或 `FLASH_WINDOWS_MGV23_FULL.bat`（全片刷写）。无 UEFI GOP 的老显卡请选择 `_DEF` 版本。
- **DOS 刷写**：使用 `X_MGV23.bat`（带备份）或 `X_MGV23_NOBACKUP.bat`。
- **编程器**：使用编程器整片写入 16 MB `MGV23ZH.ROM`（或 `MGV23ZH_DEF.ROM`），刷后断电清 CMOS。
