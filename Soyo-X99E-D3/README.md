# 梅捷 SOYO SY-X99E-D3（`X9P31003`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、224 路 LZMA 流、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机上电反馈）

基于梅捷 **SOYO SY-X99E-D3** 原厂 16 MB 固件 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin)（`$FID = X9P31003`，2025-03-26，SMBIOS Type 2 保留原厂 `SOYO / X99E-D3`）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 隐藏超频菜单解锁 + 原厂原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步 + SnowMod 品牌印记**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 梅捷 SOYO SY-X99E-D3（单路 LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

> **原版默认版（`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`）**：完整保留全部魔改功能（双语界面 + SimSun 16px 字库、`A134C001` v5 三路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。运行刷写脚本时可交互选择 `[1]`（甜点默认版）或 `[2]`（原版默认版）。

---

## 一、固件目录与校验值

```text
Soyo-X99E-D3/
├─ X99ED3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99ED3ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ X99ED3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X99ED3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_X99ED3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99ED3.bat / X_X99ED3_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # 本说明文档
└─ bak/
   └─ x9p31003-soyo.bin                  # 原厂 16MB 底包（$FID = X9P31003）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99ED3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `b39c2172d3f1642ac8a377a98ca045b8` | `125584666da7cb2ceda8d574f3dcacd1325d91fa50a6c6ba7fb4891ef74ee001` |
| **`X99ED3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `34026ec028a0ff9c4236100a0cbf5180` | `0b8f6b169dcf641452ce850e1730857379b67a8ca397bbf9e50af0135b605fba` |
| **`X99ED3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `5b21e512afdfd850fd6738598490e383` | `369687f117f1787f18ebc6c458b40f82b052b090f6e640f763d998a825e8db64` |
| **`X99ED3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `9bc7d5d574580c6cf38f4e14b8217e3d` | `ba1e8791417fe129d38d7fd9f34f2c7d57b120188bb8951b316ca6257432a3e8` |
| [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) | `16,777,216` | 原厂 16MB 底包（`X9P31003`） | `4a66901b28c128bcf01f101aa4f6b512` | `0c761eecdaf4fa87e0d4ab1466806aed67810b07bc911cc0f922e2d8804a8aac` |

---

## 二、核心架构与魔改特性

1. **原厂基底与品牌印记（IFD / ME / SMBIOS / Logo）**
   - `X99ED3ZH.ROM` 与 `X99ED3ZH_DEF.ROM` 的前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) 逐字节一致（`[:0x800000]` SHA-256 = `ed834428b83787ed16ba1f7fb4e36246fa6ba873e77d94969a9482b6954ed533`）；
   - `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 替换为 `1920×1080 8bpp` 线性灰度 SnowMod Logo；
   - `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99ED3-V10` / `12/07/2026`）、Type 1（`SY-X99E-D3 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-X99ED3-V10`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂厂商与型号（`SOYO / X99E-D3`）**。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 左栏精简中文，右栏帮助首行保留 `[Original English]`；`Setup` 左栏 `674` / 帮助 `150`、`Platform` 左栏 `4043` / 帮助 `833`、`AMITSE` `161` 条全部汉化；
   - 从零构建 **907 字形**（103 半角 + 804 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`CLR Min Ratio = 0x17A7`、`Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`、`PL1 = 0x13B5`、`PL2 = 0x13BC`）注入单路 `A134C001` v5 驱动（`11,866 B`，`DEPEX = 665E3FF6... AND 0067835F...`）；
   - 支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁 `+` 正压），写前后轮询 `MSR 0x150[63] RUN_BUSY`；
   - `MSR 0x610` 采用 `IFR 用户优先 + 220W/250W 兜底 + 300W/350W 钳位`（动态 `0x606[3:0]` 换算 + RMW 保留 `Tau/Clamp`，禁设 `bit 63` Lock，保证 `PL2 >= PL1`），同步 RMW 写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock）；
   - `PpmInitialize (3FFCAE95)` 完成三点补丁（`0x1F93`/`0x2FF7`/`0x32BE`），解除 `MSR 0xCE[29]` 覆写与 `ExitPmAuth` 锁死（零售 Xeon E5 v3 等 `MSR 0xCE[29]==0` 芯片仍受 `pcode` 硅片熔丝约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`、`SOCKET RAPL Config (0x03C0)` 与 `CPU C State` 隐藏限制；
   - 原厂 `Memory Timings & Voltage Override (0x0081)` 已开放，未插入 15 字节 `EFI_IFR_REF`。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4，保留 `MPDT`）**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，`MPDT` 完整保留并同步维护 `FIT`（保持 `C_V=0`）。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   - 原厂 `PciBus (3C1DE39F)` 已原生支持 PCIe ExtCap `0x15`，分别读取 `Setup[0x47]`（`Above 4G Decoding`）与 `Setup[0x48]`（`Re-Size BAR Support`）；默认已双双开启并关闭 `CSM`，清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步**
   - `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72，含 ndef>0 尾部 DefaultId=0/1)` + `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）同步甜点配置：`Above 4G = Enabled`、`Re-Size BAR = Enabled`、`CSM = Disabled`、`Storage/Video/Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`（反向 `raw=1`）、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe L1 Substates (RP1..8) = Disabled`、`MemTest = Disabled`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Enabled`、`IA/CLR/SA Offset Prefix = [-]`。

---

## 三、刷写、调优与回退说明

1. **Windows 推荐刷写（仅 8 MB BIOS 区）**：将目录放入纯英文短路径，右键以管理员身份运行 **`FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat`**（支持 `[1]` 甜点版 / `[2]` `_DEF` 原版默认版选择 + 硬件预检 + 备份 `8388608` 字节 + `-bios` 刷写 + `fc /b` 回读校验）。整片刷写可用 `FLASH_WINDOWS_X99ED3_FULL.bat`，DOS 下可用 `X_X99ED3.bat`。
2. **清 CMOS 与负压起步建议**：刷写完成后重启并清 CMOS（或进 BIOS 按 `F3` 加载优化默认并按 `F4` 保存）。进入 `Intel 平台设置 → 超频设置` 调压时**`偏移符号` 必须选 `[-]`**，建议 Core 从 `-40 ~ -50 mV`、CLR 从 `-35 mV` 起步逐级测试稳定性（`5..110 mV`）。
3. **Win11 24H2/25H2 微码旁路**：进系统后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 `Y` 启用（按 `R` 可无损恢复）。
4. **回退原厂**：复制 [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) 执行 `fptw64.exe -f x9p31003-soyo.bin` 或刷回自动生成的 `BACKUP_BIOS_PRE_X99ED3.BIN -bios`。
