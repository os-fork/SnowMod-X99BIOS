#  X99 双语全动态鸡血 + IA/CLR 独立调压 + ReBAR 魔改 BIOS 套件（`V3.0` / `V3R` / 多平台）

> English version: [README_EN.md](README_EN.md)　[![Latest Release](https://img.shields.io/github/v/release/snow930/X99-Bilingual-Modded-BIOS?style=flat-square&label=release)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/latest) [![Downloads](https://img.shields.io/github/downloads/snow930/X99-Bilingual-Modded-BIOS/total?style=flat-square&label=downloads)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases) [![Last Commit](https://img.shields.io/github/last-commit/snow930/X99-Bilingual-Modded-BIOS?style=flat-square&label=last%20commit)](https://github.com/snow930/X99-Bilingual-Modded-BIOS/commits/main) [![Support Project](https://img.shields.io/badge/❤️%20支持项目-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square)](docs/SUPPORT.md)

> [!NOTE]
> **⭐ 首选推荐：[`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)（`V3R`）—— 已在 HUANANZHI X99-TF V3.0 实机验证通过**
> 刷入后 **开机自动开启 Resizable BAR**，无需再运行 `ReBarState.exe`；V3.0 的 Realtek UNDI 网卡、NVMe、NCT5532D 风扇/温度监控全部正常。X99-TF V3.0 用户请优先选择该版本。

本仓库提供基于不同官方/汉化基底深度定制的 **华南金牌 X99-TF / X99-T8 / X99-AD3、昂迅 X99-XD3 / X99-2D3 / X99-DD31、火神革命 X99-PF7、精粤 X99M-PLUS D4 V5.X / X99M-PLUS D3 V4.1 / X99-8D3/2.5G / X99-TI D3 PLUS、科脑 X99D4M4 / X99-EV3** 双语/中文魔改 BIOS 刷写套件，分别位于独立目录。

> **命名约定**：本仓库所有 `V3.0` / `V3R` 等版本号均指**本仓库的汉化魔改版**，并非华南官方原版（X99-TF V3.0 原厂原片保存在 [`Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin`](Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin)）。其中 `V3R` = 本仓库 `V3.0` 魔改版（已集成汉化 / 鸡血 / 调压 / ReBAR）+ 移植 V6.0 **Native ReBAR**（R = ReBAR Native），对应目录 [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)，镜像前缀统一为 `TFZH_V3R_*`，**并非“官方 V3.0 只加了 V6 ReBAR”**。

> **原厂基底 BIOS 位置（`bak/` 文件夹）**：除 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 共用 [`Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin`](Huananzhi-X99-TF-V3.0/bak/TFV30JX.bin) 作为原厂基底外，**各主板目录内的 `bak/` 文件夹中均存放着对应主板用于本次魔改作为基底的原厂（或初始汉化底包）BIOS 文件**，供前 8 MB IFD/ME 校验对比与回退原厂备份使用。

## 版本一览

| 版本                                              | 适用主板                     | ReBAR         | 验证       | 下载                                   |
| :---------------------------------------------- | :----------------------- | :------------ | :------- | :----------------------------------- |
| ⭐ **[Huananzhi-X99-TF-V3.0-ReBAR-Native](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)** | 华南金牌 X99-TF V3.0 主板（`V3R`，社区反馈兼容 V1/V2，禁刷 V6） | 原生（免工具） | ✅ 已实机验证 | [完整刷写套件][V3R-KIT] |
| **[Huananzhi-X99-TF-V3.0](Huananzhi-X99-TF-V3.0/README.md)** | 华南金牌 X99-TF V3.0 主板（社区反馈兼容 V1/V2，禁刷 V6） | ReBarDxe + 工具 | ✅ 已实机验证 | [完整刷写套件][V30-KIT] |
| **[Huananzhi-X99-T8-V6.0](Huananzhi-X99-T8-V6.0/README.md)** | 华南金牌 X99-T8 GAMING V6.0 主板 | 原生（免工具）       | ⚠️ 未实机测试 | [完整刷写套件][T8-KIT]               |
| **[Huananzhi-X99-AD3](Huananzhi-X99-AD3/README.md)** | 华南金牌 X99-AD3（10相供电版，V1/V2 通用 / V4.4）主板 | 原生（免工具） | ⚠️ 未实机测试 | [完整刷写套件][AD3-KIT]              |
| **[Angxun-X99-XD3](Angxun-X99-XD3/README.md)**         | 昂迅 X99-XD3 主板            | 原生（免工具）       | ✅ 社区已实测  | [完整刷写套件][XD3-KIT] |
| **[Angxun-X99-2D3-V1.02](Angxun-X99-2D3-V1.02/README.md)**   | 昂迅 X99-2D3 V1.02 主板      | 原生（免工具）       | ⚠️ 未实机测试 | [完整刷写套件][2D3-KIT]              |
| **[Angxun-X99-DD31-V1.1](Angxun-X99-DD31-V1.1/README.md)**  | 昂迅 X99-DD31 V1.1 双路主板    | 原生（免工具）       | ✅ 社区已实测  | [完整刷写套件][DD31-KIT] |
| **[HSGM-X99-PF7](HSGM-X99-PF7/README.md)**           | 火神革命 X99-PF7 主板         | ReBarDxe + 工具 | ✅ 社区已实测  | [完整刷写套件][PF7-KIT] |
| **[Jingyue-X99M-PLUS-D4-V5.X](Jingyue-X99M-PLUS-D4-V5.X/README.md)** | 精粤 X99M-PLUS D4 V5.X 主板  | 原生（免工具）       | ⚠️ 未实机测试 | [完整刷写套件][X99M-KIT]               |
| **[Jingyue-X99M-PLUS-D3-V4.1](Jingyue-X99M-PLUS-D3-V4.1/README.md)** | 精粤 X99M-PLUS D3 V4.1/V4.2 主板 | 原生（免工具） | ⚠️ 未实机测试 | [完整刷写套件][X99MD3-KIT]           |
| **[Jingyue-X99-8D3-2.5G](Jingyue-X99-8D3-2.5G/README.md)** | 精粤 X99-8D3/2.5G 双路主板    | 原生（免工具）       | ⚠️ 未实机测试 | [完整刷写套件][8D3-KIT]               |
| **[Jingyue-X99-TI-D3-PLUS](Jingyue-X99-TI-D3-PLUS/README.md)** | 精粤 X99-TI D3 PLUS 主板 | 原生（免工具）       | ⚠️ 未实机测试 | [完整刷写套件][TID3-KIT]              |
| **[Envinda-X99D4M4](Envinda-X99D4M4/README.md)**              | 科脑 X99D4M4 (`ZX-X99D4M4 V1.13`) 主板 | 原生（免工具） | ⚠️ 未实机测试 | [完整刷写套件][D4M4-KIT]               |
| **[Envinda-X99-EV3](Envinda-X99-EV3/README.md)**              | 科脑/PlexHD X99-EV3 (`ZX-99EV3 V1.51`) 主板 | 原生（免工具） | ⚠️ 未实机测试 | [完整刷写套件][EV3-KIT]               |

> **一键刷写说明**：直接下载对应型号的 **`*-flash-kit.zip`（全套刷写套件，已内置 16MB `.ROM` 与 8MB `_8M.bin` 固件、FPT 刷写工具、16MB/8MB 刷写脚本与说明）**，解压后以管理员身份运行对应 `*_BIOS_ONLY.bat`（仅刷 8MB BIOS 区，推荐）或 `*_FULL.bat` / `FLASH_WINDOWS.bat`（整片 16MB）即可一键刷写，无需单独下载镜像。

> **验证状态说明**：`已实机验证` = 作者本人实机刷写验证；`社区已实测` = B站网友 / 群友实机反馈通过；`未实机测试` = 暂无实机反馈。

<!-- Release 下载链接 -->
[V3R-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[V30-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/TFZH_8M.bin
[V30-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/TFZH.ROM
[V30-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TF-V3.0-JX/X99-TF-V3.0-flash-kit.zip
[T8-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[PF7-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[X99M-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3-8M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/X99-Bilingual-Modded-BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip

### 各版本要点

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native**（`V3R`）— [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)，镜像 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- 主板：华南金牌 X99-TF V3.0 主板
- 下载：[8MB 镜像][V3R-8M] · [16MB 镜像][V3R-16M] · [完整刷写套件（一键刷写）][V3R-KIT]
- 基底：`TFV30JX.bin` + 移植官方 `TFV60` 的 `PciBus`；E5 v4 微码保留 `0x0B000038`
- ReBAR：原生引擎，开机自动生效；`高级 → PCI 子系统设置` 内有独立开关，免 `ReBarState.exe`
- 亮点：完整保留 V3.0 网卡 / NVMe / NCT5532D 风扇温度监控，并同步 V6.0 的 PCIe L1/ASPM 与内存稳定性默认项

**Huananzhi-X99-TF-V3.0** — [`Huananzhi-X99-TF-V3.0/`](Huananzhi-X99-TF-V3.0/README.md)，镜像 `TFZH.ROM` / `TFZH_8M.bin`
- 主板：华南金牌 X99-TF V3.0 主板
- 下载：[8MB 镜像][V30-8M] · [16MB 镜像][V30-16M] · [完整刷写套件（一键刷写）][V30-KIT]
- 基底：官方 `TFV30JX.bin`（2022-09-16）原代基底；E5 v4 微码保留 `0x0B000038`
- ReBAR：`ReBarDxe` + `ReBarState.exe`（清 CMOS 后需重新运行工具）
- 状态：长期稳定验证；B站网友反馈华南 X99-8M 刷入此 BIOS 正常

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md)，镜像 `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V6.0 主板
- 下载：[8MB 镜像][T8-8M] · [16MB 镜像][T8-16M] · [完整刷写套件（一键刷写）][T8-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `T8V60.bin`（2026-04-17）；E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：X99-T8 V6.0 专属魔改套件，随附新版 `fparts.txt`；原厂 `X99-T8` DMI 保留；解锁隐藏超频/降压与内存菜单

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md)，镜像 `AD3ZH.ROM` / `AD3ZH_8M.bin`
- 主板：华南金牌 X99-AD3（10相供电版，V1/V2 通用 / V4.4）主板
- 下载：[8MB 镜像][AD3-8M] · [16MB 镜像][AD3-16M] · [完整刷写套件（一键刷写）][AD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网 `AD3V44.bin`（2023-03-01，`$FID = X9AD3008`）；清理 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（联动 `Above 4G Decoding` 开箱自动启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CB`）动态鸡血/降压 + 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md)，镜像 `XD3ZH.ROM` / `XD3ZH_8M.bin`
- 主板：昂迅 X99-XD3 主板
- 下载：[8MB 镜像][XD3-8M] · [16MB 镜像][XD3-16M] · [完整刷写套件（一键刷写）][XD3-KIT]
- 基底：汉化底包 `X9XD3003_ZH_16M.bin`（V2.11）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全动态 `A134C001`（`IntelSetup=0x17EC`）+ IA/CLR 独立调压 + 原生 ReBAR + 解锁隐藏超频/降压与内存菜单

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README.md)，镜像 `2D3ZH.ROM` / `2D3ZH_8M.bin`
- 主板：昂迅 X99-2D3 V1.02 主板
- 下载：[8MB 镜像][2D3-8M] · [16MB 镜像][2D3-16M] · [完整刷写套件（一键刷写）][2D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X92D3006.bin`（V1.02 TPM，2026-07-08）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17EC`）+ 解锁隐藏超频/内存菜单

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md)，镜像 `DD31ZH.ROM` / `DD31ZH_8M.bin`
- 主板：昂迅 X99-DD31 V1.1 双路主板
- 下载：[8MB 镜像][DD31-8M] · [16MB 镜像][DD31-16M] · [完整刷写套件（一键刷写）][DD31-KIT]
- 基底：官方 `X9D31005.bin`（V1.1 高跑分互刷，2026-01-23）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + `A134C001` & `Dd31MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，社区双路 E5-2696 v3 关三核/-70 mV 实测 PVE 双路全核 3.6 GHz 正常）+ 解锁隐藏超频/内存菜单

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md)，镜像 `PF7ZH.ROM` / `PF7ZH_8M.bin`
- 下载：[8MB 镜像][PF7-8M] · [16MB 镜像][PF7-16M] · [完整刷写套件（一键刷写）][PF7-KIT]
- 主板：火神革命 X99-PF7 主板
- 基底：汉化底包 `火神革命X99_PF7_ZH_16M.rom`（2021-06-28）；E5 v4 微码保留 `0x0B000038`
- ReBAR：`ReBarDxe` + `ReBarState.exe`（清 CMOS 后需重新运行工具）
- 亮点：按 TF V3.0 体系集成 `A134C001` 全动态鸡血 + IA/CLR 独立调压 + ReBAR

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md)，镜像 `X99MZH.ROM` / `X99MZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V5.X 主板
- 下载：[8MB 镜像][X99M-8M] · [16MB 镜像][X99M-16M] · [完整刷写套件（一键刷写）][X99M-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2024-06-14 版套件原厂 `JGINYUE_X99M.bin`（`$FID = X9MP2014`，同步 `JX_BIOS.bin` 微码清理）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CB`）替换原固定 -30 mV 驱动 + 解锁隐藏超频/内存菜单 + 默认关闭 ASPM / L1

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md)，镜像 `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- 主板：精粤 X99M-PLUS D3 V4.1/V4.2 主板
- 下载：[8MB 镜像][X99MD3-8M] · [16MB 镜像][X99MD3-16M] · [完整刷写套件（一键刷写）][X99MD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2024-07-03 版套件原厂未鸡血 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `V4.2`）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 FIT（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（联动 `Above 4G Decoding` 开箱自动启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CB`）动态鸡血/降压 + 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md)，镜像 `8D3ZH.ROM` / `8D3ZH_8M.bin`
- 主板：精粤 X99-8D3/2.5G 双路主板
- 下载：[8MB 镜像][8D3-8M] · [16MB 镜像][8D3-16M] · [完整刷写套件（一键刷写）][8D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `J9984301.bin`（2024-09-20）；E5 v4 微码保留 `0x0B00002E`，清理 `0x306F2` 微码并同步更新 FIT
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` & `J8d3MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17C5`）+ 解锁隐藏超频/内存菜单

**Jingyue-X99-TI-D3-PLUS** — [`Jingyue-X99-TI-D3-PLUS/`](Jingyue-X99-TI-D3-PLUS/README.md)，镜像 `TID3ZH.ROM` / `TID3ZH_8M.bin`
- 主板：精粤 X99-TI D3 PLUS 主板
- 下载：[8MB 镜像][TID3-8M] · [16MB 镜像][TID3-16M] · [完整刷写套件（一键刷写）][TID3-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2025-08-14 版原厂 `J99TI302.bin`（支持安全启动）；清理 `0x306F2 rev 0x43` 微码与 `FIT[5]`，保留 E5 v4 `0x406F1 rev 0x0B000036`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CA`）全动态鸡血/负压 + 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优

**Envinda-X99D4M4** — [`Envinda-X99D4M4/`](Envinda-X99D4M4/README.md)，镜像 `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- 主板：科脑 X99D4M4（`ZX-X99D4M4 V1.13` / `X99M4004`）主板
- 下载：[8MB 镜像][D4M4-8M] · [16MB 镜像][D4M4-16M] · [完整刷写套件（一键刷写）][D4M4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99D4M4.ROM`（2023-10-30）；清理 `0x306F2 rev 0x43` 微码，保留 `0x406F1 rev 0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CA`）全动态鸡血/降压 + 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Envinda-X99-EV3** — [`Envinda-X99-EV3/`](Envinda-X99-EV3/README.md)，镜像 `EV3ZH.ROM` / `EV3ZH_8M.bin`
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.51` / `A9EV3403`）主板
- 下载：[8MB 镜像][EV3-8M] · [16MB 镜像][EV3-16M] · [完整刷写套件（一键刷写）][EV3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `ZX-99EV3_V1.51.rom`（2023-03-31）；清理 `0x306F2 rev 0x43` 微码（保留 `MPDT`），保留 `0x406F1 rev 0x0B000036`
- ReBAR：移植 `TF_V3R` 原生 `PciBus`（联动 `Above 4G Decoding` 开箱自动启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001`（`IntelSetup=0x17CA`）全动态鸡血/降压 + 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

---

> **X99-TF 批次兼容性说明（社区实践经验）**：按以往社区实机实践经验，华南金牌 **X99-TF V1.0 / V2.0 / V3.0** 属于同代兼容架构，**V1 / V2 主板均可刷入 V3.0（及基于 V3.0 的 `V3R`）BIOS**（强烈建议先备份原片并优先仅刷 8 MB BIOS 区）；但 **V1 / V2 / V3 均严禁刷入后期 `V6.0` 的 BIOS**（`V6.0` 同样不能刷 V3 BIOS），硬件设计不同会导致无法点亮或外设失灵。

> **风险提示**：刷写 BIOS 存在风险，请务必在刷写前备份原片并核对主板具体型号（16 MB SPI Flash）。在 X99-TF V3.0（含同代 V1/V2）主板上体验 **`V3R`** 时，请优先使用 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](Huananzhi-X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat) 仅刷 8 MB BIOS 区；在 X99-T8 V6.0 / X99-AD3 / X99-XD3 / X99-2D3 / X99-DD31 / 火神革命 X99 / 精粤 X99M-PLUS D4 / 精粤 X99M-PLUS D3 / 精粤 X99-8D3/2.5G / 精粤 X99-TI D3 PLUS / 科脑 X99D4M4 / 科脑 X99-EV3 主板上推荐优先使用对应目录下的 `*_BIOS_ONLY.bat`。


---

## ❤️ 支持项目 | Support This Project

如果本项目对您有所帮助，欢迎自愿支持项目的持续维护。赞助将用于固件研究、硬件测试、兼容性验证、双语文档完善及后续维护。

<p align="center">
  <a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/爱发电-Afdian-946CE6?style=for-the-badge" alt="爱发电"/></a>
</p>

### 微信支付 | WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="微信支付赞助二维码"/></p>
<p align="center"><sub>扫码自愿支持项目 / Scan to support voluntarily</sub></p>

**所有 BIOS 文件及项目资源均免费开放。赞助完全自愿，不与下载权限、服务承诺或特殊权限绑定。**

详细支持方式：[docs/SUPPORT.md](docs/SUPPORT.md)。
