# 华南金牌 X99-TF V3.0（定制版 BIOS）

> **适用主板**：HUANANZHI X99-TF V3.0 JX（16 MB SPI Flash，如 W25Q128；社区反馈华南 X99-8M 亦可正常使用，跨型号请务必先备份）  
> **验证状态**：✅ 已实机验证  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-TF-V3.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3.0-JX/X99-TF-V3.0-flash-kit.zip) ｜ [推荐：V3R 原生 ReBAR 版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) ｜ [English](README_EN.md)

基于华南金牌官方 BIOS `TFV30JX.bin`（2022-09-16）深度定制的经典稳定分支。集成了中英双语界面、动态 E5 v3 全核鸡血、IA 与 CLR 双路独立负压调节、Resizable BAR 支持以及 Win11 微码安全旁路脚本（如需免 `ReBarState.exe` 的原生 ReBAR 体验，推荐使用同底座的 [V3R 原生 ReBAR 版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)）。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血（支持菜单限频）**：开机自动解锁全核最高睿频（默认 `0` 满血，也可在 BIOS 内手动限频降温），智能放宽功耗墙；更换 E5 v4 时自动跳过倍频解锁，无需重刷。
- **两路独立负压调节**：支持处理器核心（IA）与环形总线（CLR）两路独立负压降压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步），配合 `C2` 封顶策略显著降低待机掉压冻屏风险。
- **支持 Resizable BAR（外挂 `ReBarDxe`）**：默认关闭 CSM 并开启 `Above 4G Decoding`，清 CMOS 后在 Windows 运行一次 `ReBarState.exe` 输入 `32` 即可开启大显存智取。
- **中英双语界面 + 0 缺字点阵**：左栏精简中文，右栏保留 `[Original English Name]` 对照与 `[本固件]` 生效提示；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
- **Win11 微码安全旁路**：附带 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原生 WHQL 签名方案替换系统微码 DLL，彻底规避 Win11 24H2/25H2 删微码蓝屏修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与芯片容量**：本固件基于 `X99-TF V3.0 JX`（16 MB SPI Flash）制作并实机验证（B站评论区反馈华南 `X99-8M` 刷入也可正常使用，但跨型号仍有风险，刷前务必先做好备份）。
> 2. **刷写时请在 `[1]` 甜点默认版 与 `[2]` 原版默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点默认版**（`TFZH_8M.bin` / `TFZH.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C2 封装限制（关 C6）、纯 UEFI（关 CSM）与 `Above 4G`，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 原版默认版**（`TFZH_DEF_8M.bin` / `TFZH_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
>    - **`[3]` 可选 `v5` 试验版（`TFZH_V5_8M.bin` / `TFZH_V5.ROM`，⚠️ v5 暂未实机测试）**：在主版基础上升级 `A134C001` v5（支持 IA / CLR / SA 三路 `[-]` 负压 `5–110 mV` + IFR PL1/PL2 & PCU CSR `0x0A0040E8/EC` 同步，完整保留原厂 `PpmInitialize`）；默认稳妥推荐仍为已实机验证的 `[1]` 主版。
> 3. **优先使用仅刷 8MB BIOS 区脚本**：强烈建议优先运行 [`FLASH_WINDOWS_BIOS_ONLY.bat`](FLASH_WINDOWS_BIOS_ONLY.bat)（仅刷后 8MB BIOS 区并备份 `BACKUP_BIOS.BIN`）；若确定需要 16MB 整片写入（如遇到某些原厂配置同步需求，且无 ME 锁），可使用 [`FLASH_WINDOWS.bat`](FLASH_WINDOWS.bat)（会备份为 `BACKUP.BIN`）。遇到 ME 锁报错时请直接改用 8MB BIOS-only 脚本。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐）**：将套件放入**纯英文短路径**（如 `D:\X99_TF\`），右键 [`FLASH_WINDOWS_BIOS_ONLY.bat`](FLASH_WINDOWS_BIOS_ONLY.bat) → **以管理员身份运行**（备份当前 8MB BIOS 至 `BACKUP_BIOS.BIN` 后刷入 `TFZH_8M.bin`；若用 [`FLASH_WINDOWS.bat`](FLASH_WINDOWS.bat) 则整片备份至 `BACKUP.BIN` 并刷入 `TFZH.ROM`），FPT 工具提示确认时按 `Y`。
2. **DOS 方式**：将文件复制到 FreeDOS 启动 U 盘根目录，启动后运行 `X_ZH.bat` 并按 `Y`。

### 第二步：清 CMOS 并调节甜点参数

1. 刷写完成后关机拔电源线，扣下主板纽扣电池静置 15 秒（或短接 `CLR_CMOS` 跳线）再装回开机，或进 BIOS 执行 **`Load Optimized Defaults`** 并保存。
2. 此时鸡血总开关、`Above 4G`、`CSM Off` 与 `C2` 封顶策略已生效，按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（以下为 E5-2696 v3 + 128GB 内存参考）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频` | `0`（自动 `38x`）或 `36` | `0` 自动解锁 3.8 GHz 满血；长时 AVX 满载若需降温静音可填 `36` |
| `超频设置 → 处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步做稳定性测试，逐步探至 `-60 ~ -70 mV` |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0`=30） | 128GB 四通道高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 配合大内存建议保持 `-35 ~ -45 mV`，避免缓存降压过深报 WHEA |
| `CPU C 状态控制 → CPU C 状态` | `启用`（已默认） | 保持开启以激活最高 `38x` 睿频桶 |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` | `C2 状态` / `禁用`（已默认） | 大幅负压下防止待机或轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必注意符号：`偏移符号` 必须选 `[-]`（负压降压）！**  
> 本版 `A134C001` 引擎仅处理负偏移（`20–110 mV`，`5 mV` 步进），若 `偏移符号` 保持在 `[+]`，对应的电压调节将不会生效。

### 第三步：开启 Win11 微码安全旁路与启用 ReBAR

1. 进入 Windows 后，双击运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)，按 `Y` 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会陷入开机蓝屏修复循环）。
2. **启用 ReBAR**：由于本版采用外挂 `ReBarDxe`，若刚清过 CMOS，请右键以管理员身份运行 **`ReBarState.exe`**，输入 **`32`** 回车写入 ReBAR 变量。
3. **重启电脑**，打开 HWiNFO / CPU-Z / GPU-Z 确认全核倍频、负压及 Resizable BAR 均已生效。

---

## ❓ 常见问题与回退

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧显卡，请在刷写脚本中选择 `[2]` 原版默认版（`TFZH_DEF_8M.bin` / `TFZH_DEF.ROM`），或先换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请按以下顺序检查：
1. 每次清 CMOS 后 NVRAM 变量都会重置，**必须重新以管理员身份运行一次 `ReBarState.exe` 并输入 `32` 回车，然后重启**；
2. 检查 BIOS 中 `Above 4G Decoding` 是否启用、`CSM` 是否禁用；
3. 检查系统盘是否为 GPT + 纯 UEFI 启动，且显卡与驱动支持 ReBAR。（若不想每次清 CMOS 都跑 `ReBarState.exe`，可直接换用 [V3R 原生 ReBAR 版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)。）

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前备份**：在管理员终端执行（若使用 8MB 脚本备份）：
  ```bat
  fptw64.exe -f BACKUP_BIOS.BIN -bios
  ```
  （若此前是用 `FLASH_WINDOWS.bat` 整片刷写，对应的备份文件为 `BACKUP.BIN`，可执行 `fptw64.exe -f BACKUP.BIN`）。
- **回退到官方原厂底包**：使用本目录下的官方原厂镜像 [`bak/TFV30JX.bin`](bak/TFV30JX.bin)，将其复制覆盖根目录或直接执行：
  ```bat
  fptw64.exe -f bak\TFV30JX.bin
  ```
- **还原 Windows 原版 Intel 微码**：运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可一键无损恢复。

---

## 📸 实机效果图

![主菜单实机效果图](screenshots/01-main-menu.jpg)  
*主菜单（Main）：BIOS 信息、131072 MB 内存与双语界面，右栏置顶 `[System Language]` 英文对照*

<details>
<summary>📷 点击展开：更多 BIOS 设置界面实机图（共 6 张）</summary>

| | |
| :---: | :---: |
| ![高级菜单](screenshots/02-advanced-menu.jpg)<br>**高级（Advanced）**：ACPI、监控芯片、PCI、CSM、NVMe 等完整汉化 | ![Intel 平台设置](screenshots/03-intel-platform-setup.jpg)<br>**Intel 平台设置**：原 `IntelRCSetup` 统一精译与超频总开关入口 |
| ![核心最大超频倍频](screenshots/04-core-max-oc-ratio.jpg)<br>**核心最大超频倍频**：右栏 `[Core Max OC Ratio]` 与 `[本固件]` 生效说明 | ![核心电压偏移](screenshots/05-core-voltage-offset.jpg)<br>**核心电压偏移**：IA 核心独立负压（示例 `-65 mV`）与生效范围说明 |
| ![PCI 子系统设置](screenshots/06-pci-above-4g-rebar.jpg)<br>**PCI 子系统设置**：`Above 4G Decoding` 默认启用，支持大显存与 ReBAR | ![CSM 兼容性配置](screenshots/07-csm-boot-option-filter.jpg)<br>**CSM 兼容性配置**：`启动项过滤` 弹出选单与右栏帮助 0 缺字显示 |

</details>

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **只改 BIOS 区模块**：Flash Descriptor、ME、DMI/机型信息、开机 LOGO 与 FV3 卷均与官方原片逐字节一致（FV3 原生不含 `0x306F2` 微码，POST 阶段天然保持 `MSR 0x8B = 0`）。
2. **专业术语精修 UI + 官方原版全量 Help 汉译精校**：
   - **左栏精简专业中文**：基于官方 `TFV30JX.bin` 英文原版逐项汉化，按硬件架构准确区分 `环形总线 (CLR/Ring)` 与 `非核心/系统代理 (Uncore)`、将 `IntelRCSetup` 统一译为 `Intel 平台设置`，常用缩写（`PCIe / USB / SATA / DDR3 / CSM / PCH / NVMe / RAPL` 等）保持简洁规范，避免超宽折行与截断；
   - **右栏 Help 全量汉译与英文对照**：右栏帮助信息基于官方原版英文全量精译，首行自动置顶 `[Original English Name]` 便于随时查阅原厂英文术语；并在核心超频、IA/CLR 调压、功耗墙及 C-State 等关键项中补充 `[本固件]` 实际生效范围与操作说明；
   - **原生点阵字库完整覆盖**：内置同源 `SimSun 16px` 1bpp 点阵字库（共 `958` 个字形：`103` 窄 + `855` 宽），完整覆盖全部菜单、帮助信息与右下角快捷键提示，实机显示清晰锐利、全固件 **0 缺字**。
3. **`A134C001` 全动态菜单联动引擎**（替代原厂固定不可调的 `XFModE5-30Dxe`）：
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x161E`，本版已设为默认 `启用`）；设为 `禁用` 时一键跳过全部电压与鸡血修改。
   - **IA / CLR 独立负压调节**：动态读取 `核心电压偏移`（`Core Voltage Offset`，`0x1644/0x1646`）与 `环形总线电压偏移`（`CLR Voltage Offset`，`0x167F/0x1681`），独立写入 `MSR 0x150` Plane 0 / Plane 2（仅处理负偏移 `20–110 mV`，`5 mV` 步进，默认 `0 mV` 不调压）。
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测；仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行鸡血解锁（更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压）。
   - **全核倍频与菜单动态联动**：自动从硬件熔丝（`0x1AD` / OC Mailbox `0x80000001`）读取单核最高睿频（如 E5-2696 v3 自动识别为 `38x`）；当 `核心最大超频倍频`（`Core Max OC Ratio`，`0x1640`）保持默认 `0` 时自动满血 `38x`，若手动填入 `12–38`（如 `36`）则按菜单值精确限频并广播至 `MSR 0x1AD / 0x1AE / 0x1AF`。
   - **Ring / Uncore 倍频动态联动**：自动识别最大 Ring 倍频（E5-2696 v3 为 `30x`），联动 `环形总线最大倍频`（`CLR Max OC Ratio`，`0x167B`，默认 `0`=自动 `30x`）与 `环形总线最小倍频`（`CLR Min Ratio`，`0x17A7`，默认 `12x` 动态节能），写入 `MSR 0x620`。
   - **智能解锁功耗墙 (`MSR 0x610`)**：未锁定时自动将低于甜点线的默认 TDP（如 `145W`）平滑放宽至 `PL1 = 220W / PL2 = 250W`，同时保留用户在 `SOCKET RAPL Config` 中设定的更高值或主动锁定限制；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **开箱即用默认值**（同步写入 FV0 NVAR、`9221315B`、`FE612B72` SPF 与 `IntelSetup` IFR）：
   - `OverClocking Feature = Enabled`（默认开启总开关，默认负压 `0 mV` 零风险）
   - `Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`，允许激活最高 `38x` 睿频桶）
   - `Package C State limit = C2 state`（`0x006C = 1`，防止深睡掉压冻屏）
   - `CPU C6 report = Disable`（`0x006E = 0`；`CPU C3 report` 原生默认亦为 `Disable`）
   - `CSM Support = Disabled`（纯 UEFI 引导）
   - `Above 4G Decoding = Enabled`（支持大显存与 ReBAR）
   - `ACPI Sleep State (S3) = Disabled`（保持原厂默认关闭，防止 S3 唤醒丢失 MSR 状态）
5. **Windows 11 24H2 / 25H2 安全微码旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 采用同目录微软原生 WHQL 内核签名的 `mcupdate_AuthenticAMD.dll` 原位覆盖 `mcupdate_GenuineIntel.dll`（双备份至 `System32` 与 `bak\`，并还原 `TrustedInstaller` 权限），100% 规避 Win11 24H2/25H2 直接删/改名微码 DLL 导致的开机蓝屏修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
flash_kit/
├─ TFZH.ROM                      # 16MB 主镜像（全动态鸡血 + 双语 + IA/CLR 调压 + ReBAR）
├─ TFZH_DEF.ROM                  # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ TFZH_8M.bin                   # 对应 8MB BIOS 区镜像（供 -bios 区单独刷写）
├─ TFZH_DEF_8M.bin               # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ TFZH_V5.ROM                   # 可选 v5 试验版 16MB（IA/CLR/SA 三路负压 + PCU CSR，⚠️ 暂未实机测试）
├─ TFZH_V5_8M.bin                # 可选 v5 试验版 8MB（IA/CLR/SA 三路负压 + PCU CSR，⚠️ 暂未实机测试）
├─ WIN11_MCUPDATE_TOGGLE.bat     # Windows 11 24H2/25H2 安全微码旁路一键开关（双击自动提权）
├─ ReBarState.exe                # ReBAR 启用工具（Windows 管理员运行）
├─ FLASH_WINDOWS.bat             # Windows：自动提权 + 备份 BACKUP.BIN + 16MB 整片刷写
├─ FLASH_WINDOWS_BIOS_ONLY.bat   # Windows：仅备份并刷写 8MB BIOS 区
├─ X_ZH.bat / X_ZH_NOBACKUP.bat  # DOS：整片刷写脚本
├─ fpt.exe / fptw64.exe / ...    # 官方 DOS / Windows FPT 刷写工具链
├─ README.md / README_EN.md      # 中英文说明文档
├─ screenshots/                  # 实机 BIOS 界面效果图（7 张）
└─ bak/
   ├─ TFV30JX.bin                                                            # 官方原厂 BIOS
   └─ TFV30JX_ZH-BILINGUAL-TURBO-VOLT-CLR-REBAR-CSMOFF-4GON-C2-C6OFF.rom     # 当前主镜像 TFZH.ROM 归档副本
   ├─ TFZH_DEF.ROM                                                           # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
```

| 文件 | 大小 (Bytes) | MD5 |
|---|---:|---|
| **`TFZH.ROM`** | 16,777,216 | `bfda87ca88a8f2bfe22ef8b454990b5b` |
| **`TFZH_DEF.ROM`** | 16,777,216 | `b122e94da151dda88cccb36138896625` |
| **`TFZH_8M.bin`** | 8,388,608 | `41538dc7688430985ce194a15798979b` |
| **`TFZH_DEF_8M.bin`** | 8,388,608 | `414330df1fd92a5550525612ff50ff86` |
| **`TFZH_V5.ROM`** | 16,777,216 | `778fb330fc6521f78b9963f69a43149f` |
| **`TFZH_V5_8M.bin`** | 8,388,608 | `3622b780a8fec433f8d752ad30687863` |
| `bak/TFV30JX.bin` | 16,777,216 | `e874c4531a47c5202b715ea670d763e2` |
| `bak/TFV30JX_ZH-BILINGUAL-TURBO-VOLT-CLR-REBAR-CSMOFF-4GON-C2-C6OFF.rom` | 16,777,216 | `20a7af3eff4775b64788c8e448e4d8a0` |

* `TFZH.ROM` SHA-256：`caa5645263f59b6719a0e71a2b379bf6c8bf5e7763656d7bffab67dd3cfe71c9`
* `TFZH_8M.bin` SHA-256：`fe3958f0aab7b977b05c35952c0d8016bebbfff7f348b67c647011c30ceca3d0`
* `TFZH_DEF_8M.bin` SHA-256：`9bc4dab23f2e1a19c7e2e3db4c64ca9e756ddf20496e9fd8bed8322e14567166`
* `TFZH_DEF.ROM` SHA-256：`7a12a60b462d047b577bee9254fed49a42d6400cdd1e8496895cf618026722c7`
* `TFZH_V5.ROM` SHA-256：`053101c0a3f5f3c7b0d67e4fba95c200cc68f19c8a6b3cc39722b2ecd57622a4`（⚠️ v5 试验版，暂未实机测试）
* `TFZH_V5_8M.bin` SHA-256：`948e1f4181fb4712b32ceab0966be12a5e6ff75ee96866ed4b1843dbe36150eb`（⚠️ v5 试验版，暂未实机测试）

</details>
