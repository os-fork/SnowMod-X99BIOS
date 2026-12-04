# 科脑 KOENAO X99-D3M4（`X99M4005`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 内存时序解锁 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）

基于科脑 **X99-D3M4** 原厂 16 MB 固件 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin)（`$FID = X99M4005`，BIOS 版本 `5.11` / 日期 `03/06/2024`，保留原厂 `DAF4BF89` SMBIOS 主板厂商/型号）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 开放 `0x0081` 内存时序（含 `$SPF` 2,187 处指针 `+15` 精确平移）+ 原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 科脑 KOENAO X99-D3M4（单路 LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_D3M4_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

> **`bak/` 文件夹说明**：本目录 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Koenao-X99-D3M4/
├─ D3M4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ D3M4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_D3M4_BIOS_ONLY.bat # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_D3M4_FULL.bat      # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_D3M4.bat / X_D3M4_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ X99D3M4_dump.bin                       # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3M4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `ecb464b15e0ae304a8e18a44a2d0e8bd` | `37fec480c3257da5e14b9514e7dd821431063412f941f1492806af3db570d5dd` |
| **`D3M4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `e659bc0f603f6b27fd4366b5d1b75cd5` | `a546d2252e6096d530ccfbf3da1769a2b8f5a4faabfbd08cd713a5ef15289f59` |
| [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) | `16,777,216` | 原厂 16MB 底包 | `74ba47493916b43838b174c2ddf3d645` | `86346ab4ebef455070440ef825da928e86d43068c386c799ae9fe3e5e1edceff` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `D3M4ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号，`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-D3M4-005`）与 Type 2 Version。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **888 字形**（103 半角 + 785 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CA`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA / CLR / SA 三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进），`MSR 0x610` 与 PCU CSR **`0x0A0040E8 / 0x0A0040EC`** 同步 RMW（禁设 Lock）并对 `PpmInitialize (3FFCAE95)` 打 3 处防覆写/防锁死补丁（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`；
   - 在 `Platform` IFR 插入 15 B `EFI_IFR_REF` 开放原厂不可达的 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `AMITSE $SPF (FE612B72)` 内 **2,187 处** `Platform` IFR 指针精确执行 `+15` 平移校验（单调递增且 100% 命中合法 opcode 边界）。
5. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 仅移除末条 `0x000306F2` 微码并同步更新 `FIT`，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000036`**（2019-03-02）及 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 保留原厂已具备 ExtCap `0x15` 的原生 `PciBus (3C1DE39F)`（绑定 `Setup(0x55)`/`IntelSetup(0x17CA)`），默认启用 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Koenao-X99-D3M4` 目录放到纯英文短路径下（如 `D:\D3M4\`），右键 **`FLASH_WINDOWS_D3M4_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_D3M4.BIN`、写入 `D3M4ZH_8M.bin` 并执行 `fc /b` 回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_D3M4_FULL.bat`** 刷入 `D3M4ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_D3M4.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压 / 倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR（`Above 4G`）、纯 UEFI、C2 封装限制均已默认生效，默认负压 `0 mV` 零风险起步；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（**`偏移符号` 必须选 `[-]`，填 `[+]` 无效**）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**。

---

## 四、回退原厂说明
如需恢复原版固件，可将 [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) 复制到目录并执行 `fptw64.exe -f X99D3M4_dump.bin`（或使用刷机时自动生成的 `BACKUP_BIOS_PRE_D3M4.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_D3M4.BIN -bios`）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。
