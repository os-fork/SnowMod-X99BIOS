# 昂迅 ANGXUN X99-P8D3（`XP8D3005`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）

基于昂迅 **X99-P8D3 V2.2** 原厂 16 MB 固件 [`bak/XP8D3005.bin`](bak/XP8D3005.bin)（`$FID = XP8D3005`，BIOS 版本 `5.11` / 日期 `12/30/2025`，SMBIOS Type 2 保留原厂 `INTEL / X99-P8D3`）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 隐藏超频菜单解锁 + 原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 昂迅 ANGXUN X99-P8D3 V2.2（单路 LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_P8D3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

> **`bak/` 文件夹说明**：本目录 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Angxun-X99-P8D3/
├─ P8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ P8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_P8D3_BIOS_ONLY.bat # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_P8D3_FULL.bat      # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_P8D3.bat / X_P8D3_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ XP8D3005.bin                       # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`P8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `d6019df98105438a18302901ed429674` | `a817b1331798f097d0934735e925e84eb35441c1020a79dbf0b73b69abad3da1` |
| **`P8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `3d7360f975649f12a8cec2d7af275c83` | `3bd701e39231fee5335231950ea48d66e23d8e375568fc1d93adcf4f485a2f4e` |
| [`bak/XP8D3005.bin`](bak/XP8D3005.bin) | `16,777,216` | 原厂 16MB 底包 | `f666507631f119714137c350bc4424aa` | `7c9a455b1d6bfa08dc1916165cc41c512c2bf8dc9ad144f584f3bdf751fe978f` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `P8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`INTEL / X99-P8D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-XP8D3-005`）与 Type 2 Version。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **919 字形**（103 半角 + 816 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压，带 `RUN_BUSY` 轮询与 `DL == 0` 校验）；
   - `MSR 0x610` 采用 `IFR 用户优先 + 220W/250W 兜底 + 300W/350W 钳位`（禁设 `bit 63` Lock），并同步 RMW 写入 Uncore PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），同时对 `PpmInitialize (3FFCAE95)` 实施 3 处字节补丁解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 阶段 `0x0A0040EC[31]` 无条件锁死（注：零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片内部 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解除 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的隐藏限制；本板原厂已直接开放 `Memory Timings & Voltage Override (0x0081)`，保持原生可达（`$SPF` 仅同步 16 项默认值，无需指针平移）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 从 `17088572` 微码区移除 `0x000306F2`，保留 `0x000306F1`、`0x000406F0` 与 **Broadwell-EP E5 v4 `0x000406F1 rev 0x0B000038`**（2019-06-18），同步维护 `FIT` 与 `MPDT`。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 原厂 `PciBus (3C1DE39F)` 已原生支持 PCIe ExtCap `0x15` 并重定位至本板 `Setup (0x7E)` / `IntelSetup (0x17CB)`，无需移植或 `ReBarDxe`；已四重默认开启 `Above 4G` / `Re-Size BAR Support` 并禁用 `CSM`。
7. **四重默认存储全同步**
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Angxun-X99-P8D3` 目录放到纯英文短路径下（如 `D:\P8D3\`），右键 **`FLASH_WINDOWS_P8D3_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_P8D3.BIN`、写入 `P8D3ZH_8M.bin` 并执行 `fc /b` 回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_P8D3_FULL.bat`** 刷入 `P8D3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_P8D3.bat` 并按 `Y`。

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
如需恢复原版固件，可将 [`bak/XP8D3005.bin`](bak/XP8D3005.bin) 复制到目录并执行 `fptw64.exe -f XP8D3005.bin`（或使用刷机时自动生成的 `BACKUP_BIOS_PRE_P8D3.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_P8D3.BIN -bios`）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。
