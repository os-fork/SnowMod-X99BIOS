# 华南金牌 HUANANZHI X99-F8 V5.0（`G3X99916`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、202 路 LZMA 流、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机上电反馈）

基于华南金牌 **X99-F8 V5.0** 原厂 16 MB 固件 [`bak/99F8V50.bin`](bak/99F8V50.bin)（`$FID = G3X99916`，SMBIOS Type 2 保留原厂 `HUANANZHI / X99-F8 GAMING`）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 隐藏超频菜单解锁 + 移植同源原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步 + SnowMod 品牌印记**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 华南金牌 HUANANZHI X99-F8 V5.0（单路 LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_F8V50_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

```text
Huananzhi-X99-F8-V5.0/
├─ F8ZH_V50_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ F8ZH_V50.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_F8V50_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_F8V50_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_F8V50.bat / X_F8V50_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ 99F8V50.bin                       # 原厂 16MB 底包（$FID = G3X99916）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`F8ZH_V50_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `692215e6c36ddffbcd5b9b98879c7053` | `eb4f4d882af55fa4f9f2d4c002e25f4702863c59604c302ea5926d72e37c2ba7` |
| **`F8ZH_V50.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `b891d1c458adf7e1ffa34d281aaaf808` | `0a22652157652299728c94db508e0ff4b98f485e39f6cbb732e4139fb414d9e5` |
| [`bak/99F8V50.bin`](bak/99F8V50.bin) | `16,777,216` | 原厂 16MB 底包（`G3X99916`） | `0779c56835c60a7ba796efcf933a6124` | `b4ff1c496cec146c2c1dfd191759e81f6c377eb6f4e904d7d098a2725f93c44f` |

---

## 二、核心架构与魔改特性

1. **原厂基底与品牌印记（IFD / ME / SMBIOS / Logo）**
   - `F8ZH_V50.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/99F8V50.bin`](bak/99F8V50.bin) 逐字节一致（`[:0x800000]` SHA-256 = `8cd381afd7f950487aa63fe9ede608f3c95430ae275e73352e274571a5cd425a`）；
   - `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 替换为 `1200×900 8bpp` 线性灰度 SnowMod Logo；
   - `SnowModBrandDxe` (`5A90D301`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99F8-V50` / `12/05/2026`）、Type 1（`X99-F8 (SnowMod-X99BIOS)`）、Type 2 Version（`V5.0 / SnowMod-X99F8-V50`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂厂商与型号（`HUANANZHI / X99-F8 GAMING`）**。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 `542` / 帮助 `127`、`Platform` 左栏 `4035` / 帮助 `862`、`AMITSE` `139` 条全部汉化；
   - 从零构建 **906 字形**（103 半角 + 803 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入单路 `A134C001` v5 驱动（`DEPEX = 665E3FF6... AND 0067835F...`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压），写前后轮询 `MSR 0x150[63] RUN_BUSY`；
   - `MSR 0x610` 采用 `IFR 用户优先 + 220W/250W 兜底 + 300W/350W 钳位`（动态 `0x606[3:0]` 换算 + RMW 保留 `Tau/Clamp`，禁设 `bit 63` Lock，保证 `PL2 >= PL1`），同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock）；
   - `PpmInitialize (3FFCAE95)` 完成三点补丁（`0x1F9B`/`0x2FFF`/`0x32C6`），解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 `E5-2696 v3` 等 `MSR 0xCE[29]==0` 芯片仍受 `pcode` 145W 物理熔丝约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)` 等隐藏限制；
   - 原厂 `Memory Timings & Voltage Override (0x0081)` 已开放，未插入 15 字节 `EFI_IFR_REF`，`$SPF (FE612B72)` 仅同步 18 项默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4，保留 `MPDT`）**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，`MPDT` 完整保留并同步维护 `FIT`（保持 `C_V=0`）。
6. **原生 `PciBus` Resizable BAR 开箱启用（路径 B：同源移植与重定位）**
   - 从同源 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 移植原生 ReBAR `PciBus (3C1DE39F)` 并重定位 `PE+0xE710: mov al, byte ptr [rsi + 0x1e]`，将 ReBAR 开关直接绑定至本板 `Above 4G Decoding (Setup+0x1E)`，默认开启且禁用 `CSM`，免 `ReBarState.exe`。
7. **四重默认存储全同步**
   - `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR` 同步甜点配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向 `raw=1`）、`Above 4G = Enabled`、`CSM = Disabled`、`ACPI Sleep State = Suspend Disabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe L1 Substates = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`、`IA/CLR/SA Offset Prefix = [-]`。

---

## 三、刷写、调优与回退说明

1. **Windows 推荐刷写（仅 8 MB BIOS 区）**：将目录放入纯英文短路径，右键以管理员身份运行 **`FLASH_WINDOWS_F8V50_BIOS_ONLY.bat`**（自动硬件预检 + 备份 `8388608` 字节 + `-bios` 刷写 + `fc /b` 回读校验）。整片刷写可用 `FLASH_WINDOWS_F8V50_FULL.bat`，DOS 下可用 `X_F8V50.bat`。
2. **清 CMOS 与负压起步建议**：刷写完成后重启并清 CMOS（或进 BIOS 按 `F3` 加载优化默认并按 `F4` 保存）。进入 `Intel 平台设置 → 超频设置` 调压时**`偏移符号` 必须选 `[-]`**，建议 Core 从 `-40 ~ -50 mV`、CLR 从 `-35 mV` 起步逐级测试稳定性（`5..110 mV`）。
3. **Win11 24H2/25H2 微码旁路**：进系统后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用（按 `R` 可无损恢复）。
4. **回退原厂**：复制 [`bak/99F8V50.bin`](bak/99F8V50.bin) 执行 `fptw64.exe -f 99F8V50.bin` 或刷回自动生成的 `BACKUP_BIOS_PRE_F8V50.BIN -bios`。
