#  X99 双语全动态鸡血 + IA/CLR 独立调压 + ReBAR 魔改 BIOS 套件（`V3.0` / `V3R` / 多平台）

> English version: [README_EN.md](README_EN.md)

> [!NOTE]
> **⭐ 首选推荐：[`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README.md)（`V3R`）—— 已在 HUANANZHI X99-TF V3.0 实机验证通过**
> 刷入后 **开机自动开启 Resizable BAR**，无需再运行 `ReBarState.exe`；V3.0 的 Realtek UNDI 网卡、NVMe、NCT5532D 风扇/温度监控全部正常。X99-TF V3.0 用户请优先选择该版本。

本仓库提供基于不同官方/汉化基底深度定制的 **X99-TF / X99-T8 / X99-XD3 / X99-2D3 / X99-DD31 / 火神革命 X99** 双语/中文魔改 BIOS 刷写套件，分别位于独立目录：

> **命名约定**：`V3R` = 稳定 `V3.0` 基底 + 移植 V6.0 **Native ReBAR**（R = ReBAR Native），对应目录 [`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README.md)，镜像前缀统一为 `TFZH_V3R_*`。

| 目录 | 基底版本 | 适用场景 | ReBAR 方案 | E5 v4 微码 | 实机测试 | 兼容 | 状态 |
|---|---|---|---|---|---|---|---|
| ⭐ **[`X99-TF-V3.0-ReBAR-Native/`](X99-TF-V3.0-ReBAR-Native/README.md)**<br>**（首选推荐）** | `TFV30JX.bin` + 移植 `TFV60` `PciBus` | X99-TF V3.0 主板（V3.0 稳定基底升级版，简称 **V3R**） | **移植 V6.0 原生 `PciBus` ReBAR（免工具）** | 保留 (`0x0B000038`) | ✅ 已实机测试 | — | ✅ 开机自动开启 ReBAR（免 `ReBarState.exe`）+ 保留 V3.0 网卡/NVMe/风扇温度监控 + 独立 ReBAR 菜单开关 + 同步 V6.0 PCIe/内存稳定性默认项 |
| **[`V3.0/`](V3.0/README.md)** | `TFV30JX.bin`（X99-TF V3.0 JX，2022-09-16） | X99-TF V3.0 旧主板（原厂同代基底） | `ReBarDxe` + `ReBarState.exe` | 保留 (`0x0B000038`) | ✅ 已实机测试 | B站网友华南 X99-8M刷入此BIOS正常 | ✅ 长期稳定验证 |
| **[`x99-t/`](x99-t/README.md)** | `T8V60.bin`（X99-T8 V6.0 默认，2026-04-17） | **X99-T8 GAMING V6.0** 主板（原厂 V6.0 IFD/ME + 原厂 `X99-T8` DMI） | **官方原生 `PciBus` ReBAR（免工具）** | 保留 (`0x0B00002E`) | ⚠️ 未实机测试 | — | 🆕 X99-T8 V6.0 专属魔改套件（含新版 `fparts.txt`） |
| **[`X99-XD3/`](X99-XD3/README.md)** | `X9XD3003_ZH_16M.bin`（X99-XD3 V2.11 汉化版） | **X99-XD3** 主板（原厂 IFD/ME + 原厂 `X99-XD3` DMI） | **官方原生 `PciBus` ReBAR（免工具）** | 保留 (`0x0B000038`) | ✅ B站网友已实机测试 | — | 🆕 全动态 `A134C001` (`IntelSetup=0x17EC`) + IA/CLR 调压 + 原生 ReBAR |
| **[`X99-2D3/`](X99-2D3/README.md)** | `X92D3006.bin`（X99-2D3 V1.02 TPM，2026-07-08） | **X99-2D3 V1.02** 主板（原厂 IFD/ME + 原厂 `X99-2D3` DMI） | **官方原生 `PciBus` ReBAR（免工具）** | 保留 (`0x0B000038`) | ⚠️ 未实机测试 | — | 🆕 全量双语 + 16px 点阵 0 缺字 + `A134C001` (`IntelSetup=0x17EC`) + 解锁隐藏超频/内存菜单 + 原生 ReBAR |
| **[`X99-DD31/`](X99-DD31/README.md)** | `X9D31005.bin`（X99-DD31 V1.1 高跑分互刷，2026-01-23） | **X99-DD31 V1.1** 主板（原厂 IFD/ME + 原厂 `X99-DD31` DMI） | **官方原生 `PciBus` ReBAR（免工具）** | 保留 (`0x0B000038`) | ✅ B站网友已实机测试 | — | 🆕 全量双语 + 16px 点阵 0 缺字 + `A134C001` (`IntelSetup=0x17EC`) + 解锁隐藏超频/内存菜单 + 原生 ReBAR |
| **[`火神革命X99/`](火神革命X99/README.md)** | `火神革命X99_PF7_ZH_16M.rom`（火神革命 PF7 汉化版，2021-06-28） | **火神革命 X99 (PF7)** 主板（保留原厂 IFD/ME + `HSGM` DMI + 原汉化字库） | `ReBarDxe` + `ReBarState.exe` | 保留 (`0x0B000038`) | ✅ 群友已实机测试 | — | 🆕 按 TF V3.0 体系集成 `A134C001` 全动态鸡血 + IA/CLR 独立调压 + ReBAR |

---

## 快速导航

- ⭐ **X99-TF V3.0 首选推荐（`V3R` = `X99-TF-V3.0-ReBAR-Native`，原生 ReBAR + 稳定性默认项）**：进入 [**`X99-TF-V3.0-ReBAR-Native/`**](X99-TF-V3.0-ReBAR-Native/README.md) 查看在 V3.0 稳定基底上移植原生 `PciBus` ReBAR、新增独立 `显存智取支持 (ReBAR)` 菜单开关与 PCIe L1/ASPM 关闭的独立刷写套件（镜像 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`）。
- **X99-TF 稳定首选（V3.0 原代基底）**：进入 [**`V3.0/`**](V3.0/README.md) 查看完整特性、实机效果图与刷写教程。
- **X99-T8 GAMING V6.0 魔改套件**：进入 [**`x99-t/`**](x99-t/README.md) 查看基于官方 `T8V60.bin`（2026-04-17）定制的完整说明、校验值与刷写教程。
- **X99-XD3 魔改套件**：进入 [**`X99-XD3/`**](X99-XD3/README.md) 查看基于汉化底包 `X9XD3003_ZH_16M.bin` 定制的全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 刷写教程与校验值。
- **X99-2D3 V1.02 魔改套件**：进入 [**`X99-2D3/`**](X99-2D3/README.md) 查看基于官方 `X92D3006.bin`（2026-07-08）定制的双语全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 刷写教程与校验值。
- **X99-DD31 V1.1 魔改套件**：进入 [**`X99-DD31/`**](X99-DD31/README.md) 查看基于官方 `X9D31005.bin`（2026-01-23）定制的双语全动态鸡血 + IA/CLR 独立调压 + 原生 ReBAR 刷写教程与校验值。
- **火神革命 X99 (PF7) 魔改套件**：进入 [**`火神革命X99/`**](火神革命X99/README.md) 查看基于汉化底包 `火神革命X99_PF7_ZH_16M.rom` 定制的全动态鸡血 + IA/CLR 独立调压 + ReBAR 完整说明、校验值与刷写教程。

> **风险提示**：刷写 BIOS 存在风险，请务必在刷写前备份原片并核对主板具体型号（16 MB SPI Flash）。在 X99-TF V3.0 主板上体验 **`V3R`** 时，请优先使用 `X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区；在 X99-T8 V6.0 / X99-XD3 / X99-2D3 / X99-DD31 / 火神革命 X99 主板上推荐优先使用对应的 `*_BIOS_ONLY.bat`。
