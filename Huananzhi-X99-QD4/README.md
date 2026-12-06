# 华南金牌 HUANANZHI X99-QD4 V1.0（`H81X9903`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、201 路 LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）

基于华南金牌 **X99-QD4 V1.0** 原厂 16 MB 固件 [`bak/QD4V10.bin`](bak/QD4V10.bin)（官网来源：`X99-QD4V1.022-10-10.rar` → <https://www.huananzhi.com/attach/Drive/X99-QDDrive/X99-QD4V1.022-10-10.rar>；`$FID = H81X9903`，BIOS 版本 `5.11` / 日期 `2022-10-10`，SMBIOS Type 2 保留原厂 `HUANANZHI / X99-QD4`）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 隐藏超频菜单解锁 + 移植同源原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 华南金牌 HUANANZHI X99-QD4 V1.0（单路 LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_QD4_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

> **`bak/` 文件夹说明**：本目录 [`bak/QD4V10.bin`](bak/QD4V10.bin) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像（来自官网 `X99-QD4V1.022-10-10.rar`，压缩包内其余文件为 `1.BAT` / `fpt.exe` / `fparts.txt`），供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Huananzhi-X99-QD4/
├─ QD4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ QD4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_QD4_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_QD4_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_QD4.bat / X_QD4_NOBACKUP.bat      # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ QD4V10.bin                       # 原厂 16MB 底包（$FID = H81X9903）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `31c44b0bfae4c8256fb6ff39fd135303` | `59d6f510b05ad67bc3254f5b66c7b9b3a3e245f4f150217b78cd8ceae8d385c9` |
| **`QD4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `b4074768835166d1c75528d96ef70325` | `7bf20972432ffd90efb77bce82f1bb5115b466c8f7f899f2a54c0b6a0d7bc124` |
| [`bak/QD4V10.bin`](bak/QD4V10.bin) | `16,777,216` | 原厂 16MB 底包（`H81X9903`，2022-10-10） | `1b8da14b7968af4f76f35c1204ccd7e5` | `67fb351308197c5a4fa4dd9343b0470ed99a682e7e6e4f18ee060337ea2447c0` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `QD4ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/QD4V10.bin`](bak/QD4V10.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS 静态表 Type 0（`American Megatrends Inc.` / `5.11` / `10/10/2022`）与 Type 2 厂商/型号（`HUANANZHI / X99-QD4`）；`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-X99BIOS (AMI)` / `SnowMod-QD4-11` / `12/06/2026`）、Type 1 产品名（`X99-QD4 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-11`）与首条 Type 11 OEM 串。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 547 / 帮助 127、`Platform` 左栏 4310 / 帮助 862、`AMITSE` 152 条全部汉化；
   - 注入 **918 字形**（103 半角 + 815 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`Offset Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset = 0x1684`、`SA Offset Prefix = 0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入 `A134C001` v5 驱动（`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写入 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压），每路写 `MSR 0x150` 前后均轮询 `bit63 RUN_BUSY`；
   - `MSR 0x610` 采用 `IFR 用户优先 + 220W/250W 兜底 + 300W/350W 钳位`（RMW 保留 `Tau/Clamp`，禁设 `bit 63` Lock，并保证 `PL2 ≥ PL1`），同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock）；
   - `PpmInitialize (3FFCAE95)` 打 3 处最小补丁（`0x1FA0` / `0x3003-0x3004` / `0x32D2-0x32D3`），解除 `MSR 0xCE[29]` 门控导致的 `0x610` 覆写与 `ExitPmAuth` 锁功耗墙（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的芯片长时功耗仍受 145W 熔丝上限约束）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解除 `OverClocking Feature (0x03F0)`（`EqIdVal(0x13D7,0x00)` → `0xFF`）、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`（`SUPPRESS TRUE → FALSE`）的隐藏限制；
   - 本板原厂 `Memory Timings & Voltage Override (0x0081)` 已原生可达，**未插入 15 字节 `EFI_IFR_REF`**，故 `$SPF (FE612B72)` 仅同步 15 项默认值而无需指针平移（无指针偏移风险）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 移除 `0x000306F2 rev 0x0000003D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**（2019-06-18）；
   - 微码区紧凑前移（`0x17C00` 之后全 `0xFF`），`MPDT` 原位保留，`FIT` 同步为 `0xFFE7BBA0 / 0xFFE843A0 / 0xFFE8BFA0` + 1 个空槽（全 `0xFF`）；`FIT[0]` 的 `C_V=0` 原厂约定未改。
6. **原生 `PciBus` Resizable BAR 开箱启用（路径 B：同源移植）**
   - 本板原厂 `PciBus (3C1DE39F)` 与华南 `TF V3.0` / 火神 `PF7` **逐字节相同**，反汇编确认**不含 PCIe ExtCap `0x15` 分支（即无原生 ReBAR）**，故移植 `TF V3R` 已验证的同源原生 `PciBus`（弃用外挂 `ReBarDxe`）；
   - 移植体直接读取本板 `Setup (0x53)` 与 `IntelSetup (0x17CB)`，并将 ReBAR 策略字节**绑定至 `Above 4G Decoding = 0x1E`**：`大于 4G 地址解码 = Enabled` 且 `CSM = Disabled` 时开机自动按显卡可变 BAR 能力重设显存映射；
   - 本板 `Setup`/`Platform` 与 `TF V3.0` 的 IFR 变量映射逐项一致（`Setup 70/70`、`Platform 4742/4742`，0 差异），因此移植无需二次重定位；**BIOS 菜单中无独立 ReBAR 开关属正常设计**，进系统看 GPU-Z `Resizable BAR = Enabled` 即可验证，免 `ReBarState.exe`。
7. **四重默认存储全同步**
   - `FV_NVRAM StdDefaults` + `9221315B` 模板 + `$SPF` + `Setup/Platform IFR` 同步为甜点配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向逻辑 `RAW=1`）、`Above 4G = Enabled`、`CSM = Disabled`、`ACPI Sleep State = Suspend Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`。

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Huananzhi-X99-QD4` 目录放到纯英文短路径下（如 `D:\QD4\`），右键 **`FLASH_WINDOWS_QD4_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_QD4.BIN`、严格校验 `8388608` 字节、保留 `BACKUP_INITIAL_BIOS_8M.BIN`、写入 `QD4ZH_8M.bin` 并执行 `fc /b` 回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_QD4_FULL.bat`** 刷入 `QD4ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_QD4.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调整降压 / 倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR（`Above 4G`）、纯 UEFI（CSM 关闭）、S3 关闭、C2 封装限制均已默认生效，默认负压 `0 mV` 零风险起步；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（**`偏移符号` 必须选 `[-]`，填 `[+]` 无效**）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进，上限 `110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |
| `散热管理 → 双向 PROCHOT#` | `Bidirectional`（已默认） | 保留外部拉低降频保护 |
| `PCH/PCIe → PCH DMI ASPM / 根端口 L1 子状态` | `禁用` / `禁用`（已默认） | 降低延迟与掉卡风险，保证显卡/NVMe 稳定 |

### 第三步：开启 Windows 11 微码安全旁路
- 进入 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）；
- 本版采用**移植同源原生 `PciBus` Resizable BAR**，**无需运行 `ReBarState.exe`**。

### 第四步：验证
- 进系统后 GPU-Z 应显示 `Resizable BAR = Enabled`；`CPU-Z → Mainboard` 的 BIOS 品牌应为 `SnowMod-X99BIOS (AMI)`、版本 `SnowMod-QD4-11`，主板型号仍为 `HUANANZHI X99-QD4`；
- 如需检验全核睿频解锁，用 HWiNFO/AIDA64 观察 E5 v3 全核频率与 `MSR 0x150` 电压偏移是否按菜单设定生效。

---

## 四、回退原厂说明

如需恢复原版固件，可将 [`bak/QD4V10.bin`](bak/QD4V10.bin) 复制到目录并执行 `fptw64.exe -f QD4V10.bin`（16 MB 整片），或使用刷机时自动生成的 `BACKUP_BIOS_PRE_QD4.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_QD4.BIN -bios`（仅 BIOS 区）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。

> 若刷写中途异常，优先用 `FLASH_WINDOWS_QD4_BIOS_ONLY.bat` 重新刷入，或使用 `BACKUP_INITIAL_BIOS_8M.BIN` / `BACKUP_PRE_QD4.BIN` 回滚；不建议在未备份的情况下直接整片覆盖其他型号固件。
