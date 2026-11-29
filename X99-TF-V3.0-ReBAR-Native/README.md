# 华南金牌 X99-TF V3R（V3.0 稳定基底 + V6.0 原生 ReBAR + 稳定性优化）

> English version: [README_EN.md](README_EN.md) | 经典原版稳定分支：[V3.0/](../V3.0/README.md)  
> **目录约定**：本目录 `X99-TF-V3.0-ReBAR-Native/` 即 **`V3R`**（V3 + ReBAR Native），镜像命名统一为 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`。

**`V3R`** 基于长期实机稳定验证的 [V3.0/](../V3.0/README.md) 定制而成：完整保留 V3.0 的全部稳定硬件驱动与监控链路，同时从官方 V6.0（`TFV60.bin`）**精确移植原生 Resizable BAR 引擎与 PCIe/内存稳定性默认项**，并移除了外挂 `ReBarDxe` 模块，彻底免去清 CMOS 后手动运行 `ReBarState.exe` 的麻烦。

> **刷写有风险，请务必提前备份原片并确认主板型号（HUANANZHI X99-TF V3.0，16MB SPI Flash）。**  
> 强烈建议优先使用 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) 仅刷写 8MB BIOS 区；如需回退，运行 `..\V3.0\FLASH_WINDOWS_BIOS_ONLY.bat` 即可无损刷回本仓库经典的 V3.0 汉化鸡血版（`TFZH_8M.bin`）。

---

## 一、相对经典 V3.0 的增强与改动

1. **完整保留 100% 稳定的 V3.0 硬件基底（逐字节未动）**
   - 原厂同代 V3.0 IFD + ME（`0x000000..0x7FFFFF`）与 `FV_BB`（`0xD90000..0x1000000`）；
   - **2021/04/30 Realtek UEFI UNDI 网卡驱动**（`8D59EBC8`）：插着网线搭配 Above 4G + ReBAR + CSM Off 正常进系统不卡 `9A`；
   - **完整 `NCT5532D` Super I/O 链路**（`NCT5532DPeiInit` / `SioDxeInit` / `SBPEI`）：BIOS、LibreHardwareMonitor、FanControl 正常读取主板温度与风扇转速；
   - **完整 NVMe 模块组**（`Nvme` + `NvmeSmm` + `NvmeDynamicSetup`）与 E5 v4 较新微码（`0x406F1 rev 0x0B000038`）；
   - **`A134C001` 全动态鸡血与 IA/CLR 独立调压引擎** + **中英文双语界面 & SimSun 16px 全量点阵字库（0 缺字）**。
2. **移植 V6.0 原生 Resizable BAR 引擎（免 `ReBarState.exe`）+ 独立菜单开关**
   - 从官方 `TFV60.bin` 提取原生 `PciBus`（`3C1DE39F-D207-408A-AACC-731CFB7F1DD7`），按 V3.0 的 `IntelSetup`（`6091 B`）与 `Setup`（`83 B`）数据结构完成二进制重定位；
   - **新增独立 BIOS 开关 `显存智取支持 (ReBAR)`**：位于 `高级 → PCI 子系统设置`，紧跟在 `大于 4G 地址解码` 下方，默认 `启用`，变量存于 `Setup+0x20`；只有 `大于 4G 地址解码` 同时开启时 ReBAR 才真正生效；
   - 该开关由原厂未使用的 `BME DMA 缓解`（`BME DMA Mitigation`）选项改造而来，`BME DMA` 现固定为关闭（与改造前默认值一致，无任何行为变化）；
   - 移除外挂 `ReBarDxe`（`A8EE1777-A4F5-4345-9DA4-13742084D31E`），**清 CMOS 或恢复默认设置后无需再运行 `ReBarState.exe`**。
3. **四路默认库同步 V6.0 稳定性优化默认项**
   - 同步写入 FV0 NVAR `StdDefaults`、`9221315B`、`FE612B72`（`$SPF`）与 `ABBCE13D`（`Platform` IFR）：
     - `PCH DMI ASPM = Disabled`（`IntelSetup+0x01B5 = 0`）
     - `PCIe Root Port 1~8 L1 Substates = Disabled`（`IntelSetup+0x0281~0x0288 = 0`）
     - `MemTest = Disable`（`IntelSetup+0x11EF = 0`）
     - `Command Timing = Auto`（`IntelSetup+0x1245 = 0`）
   - 原有 V3.0 开箱默认设置（`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`、`CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C6 report = Disable`、`CSM Support = Disabled`、`Above 4G Decoding = Enabled`）全部完整保留。
4. **主菜单身份标识（BIOS 信息页）**
   - `项目版本` 行：`V3.0-ReBAR-Native`（原为 `HUANANZHI X99`）；
   - `BIOS 厂商` 行：`HUANANZHI`（原为 `不适用`）；
   - 根页面右栏帮助：`BIOS 系统设置主界面。` + `GitHub 项目地址：github.com/snow930/X99-TF-Bilingual-Modded-BIOS`；
   - **首页可见信息**：借用 3 个原厂空占位小标题（subtitle），让首页直接显示版本与项目地址：

     | 位置 | 显示内容 | 实测像素宽度 |
     |---|---:|---:|
     | `BIOS 信息` 小标题 | `BIOS 信息  [V3.0-ReBAR-Native]` | `240 px` |
     | `总内存` 下方 | `GitHub 项目地址：` | `136 px` |
     | 再下一行 | `github.com/snow930/X99-TF-Bilingual-Modded-BIOS` | `376 px` |

   - 主菜单里的 `BIOS 厂商` / `核心版本` / `规范版本` / `项目版本` / `构建日期` **五行“值”是 AMITSE 运行时写入的**（`American Megatrends`、`N/A` 等），静态字符串不会显示，因此版本号改由上述小标题呈现；
   - 左栏可用宽度约 `580 px`，最宽一行仅 `376 px`（余量约 35%），**不会截断**；全部字符命中 `AMITSE` 字形（实测 771 条字符串 **0 缺字**），且不涉及 DMI/SMBIOS 区，前 8 MB 仍与官方逐字节一致。

---

## 二、目录结构与校验值

```text
X99-TF-V3.0-ReBAR-Native/
├─ TFZH_V3R.ROM                     # 16MB 完整镜像（V3.0 稳定基底 + 原生 ReBAR + 稳定性默认项）
├─ TFZH_V3R_8M.bin                  # 对应 8MB BIOS 区镜像（推荐仅刷此区）
├─ FLASH_WINDOWS_V3R_BIOS_ONLY.bat  # Windows 推荐：备份并仅刷写 8MB BIOS 区
├─ FLASH_WINDOWS_V3R_FULL.bat       # Windows 整片：备份并刷写 16MB 完整镜像
├─ WIN11_MCUPDATE_TOGGLE.bat        # Windows 11 24H2/25H2 微软签名微码安全旁路脚本
├─ fpt.exe / fptw64.exe / ...       # 官方 FPT 9.1 刷写工具链
├─ README.md / README_EN.md         # 中英文说明文档
└─ （免工具）                        # 已移植原生 ReBAR，不再需要 ReBarState.exe
```

| 文件 | 大小 (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V3R.ROM`** | 16,777,216 | `b511ef786f544f8506d14c586226c931` |
| **`TFZH_V3R_8M.bin`** | 8,388,608 | `899551df2d40294acea23804e5362d41` |

* `TFZH_V3R.ROM` SHA-256：`2236ced86121db338a216de09d9a893d0486c9799ae2e79af20437532be0f62e`
* `TFZH_V3R_8M.bin` SHA-256：`49117b557fdf8df07ef2e31b5194100e3a982ffcb9242d03389537307b72d3ed`

---

## 三、刷写与使用步骤

1. **刷写 8MB BIOS 区（推荐）**：右键 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) → **以管理员身份运行**，自动备份当前 8MB BIOS 至 `BACKUP_BIOS_PRE_V3R.BIN` 后刷入 `TFZH_V3R_8M.bin`（FPT 提示时按 `Y`）。
2. **清 CMOS / 加载默认值**：刷完重启进 BIOS 执行 **Load Optimized Defaults**（或断电清 CMOS），使原生 ReBAR 及新增 PCIe/内存默认项生效，随后按需在 `Intel 平台设置 → 超频设置` 中重新设置 IA/CLR 负压与倍频。
3. **开启 Win11 微码安全旁路**：如尚未启用，双击运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y`；**无需再运行 `ReBarState.exe`**，重启进系统后用 GPU-Z、HWiNFO、FanControl 验证 ReBAR 与传感器状态即可。
4. **回退经典 V3.0**：运行 `..\V3.0\FLASH_WINDOWS_BIOS_ONLY.bat` 即可无损刷回本仓库经典的 V3.0 汉化鸡血版（`TFZH_8M.bin`）。
