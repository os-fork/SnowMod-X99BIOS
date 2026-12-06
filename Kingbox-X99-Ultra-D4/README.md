# 黑金刚 KINGBOX X99 Ultra D4（`X9UD4001`）双语全动态鸡血 + IA/CLR/SA 独立调压 + 原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、233 路 LZMA 流、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机上电反馈）

> [!IMPORTANT]
> **镜像形态说明（8 MB 纯 BIOS Region）**：本套件基于实机提取的 **8 MB 纯 BIOS Region** 原厂底包 [`bak/X9UD4001_8M.rom`](bak/X9UD4001_8M.rom)（`$FID = X9UD4001`，不含 IFD/ME/GbE），因此**仅提供 `KBUD4ZH_8M.bin` 与 `-bios` 刷写脚本**，未伪造 16 MB 整片镜像。

基于黑金刚 **X99 Ultra D4** 原厂底包深度定制（SMBIOS Type 2 保留原厂 `KINGBOX / X99Ultra-D4`），实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 全动态鸡血与 IA/CLR/SA 负压 + PCU CSR RAPL 同步 + 隐藏超频菜单解锁（含防灰显） + 原生 `PciBus` Resizable BAR 开箱启用 + 四重默认存储同步 + SnowMod 品牌印记**。

---

## 一、固件目录与校验值

```text
Kingbox-X99-Ultra-D4/
├─ KBUD4ZH_8M.bin                       # 魔改 8MB 纯 BIOS 区（Windows/DOS -bios 刷写）
├─ FLASH_WINDOWS_KBUD4_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ X_KBUD4_BIOS_ONLY.bat                # DOS：备份 + fpt -f KBUD4ZH_8M.bin -bios
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ X9UD4001_8M.rom                   # 原厂 8MB BIOS Region 提取底包（$FID = X9UD4001）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`KBUD4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS Region（`fptw64 -bios` 刷写） | `697b607e1fde5b31010a348d206e99c9` | `7f5ac2679d88e449cab25d5630d547ffb4147d42d681f458fb6fd5c29273e182` |
| [`bak/X9UD4001_8M.rom`](bak/X9UD4001_8M.rom) | `8,388,608` | 原厂 8MB BIOS Region 底包（`X9UD4001`） | `0cd41b5083bc3debed910be681eaaa1b` | `b062c5dd550a6f5440ca9e70a1a8e8d4e89aecaa321c128543b6856b548c3b62` |

---

## 二、核心架构与魔改特性

1. **原厂基底保留与 SnowMod 三层品牌印记**
   - 完整保留原厂静态 SMBIOS (`DAF4BF89`)、SIO 监控 (`GenericSio` / `SioDxeInit` / `NCT5532DPeiInit`) 与原生 `PciBus`；
   - `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 将 `brand_logo.bmp` 等比超采样重渲染为匹配原厂规格的 **`1920×1080 24bpp BI_RGB`** 纯黑底 SnowMod 图形 Logo；
   - `SnowModBrandDxe` (`5A90D301`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99UD4-V10` / `12/05/2026`）、Type 1（`Kingbox X99 Ultra D4 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-X99UD4-V10`）与首条 Type 11 OEM 串，**保留 Type 2 原厂厂商与型号（`KINGBOX / X99Ultra-D4`）**。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - `Setup` 左栏 `679` / 帮助 `155`、`Platform` 左栏 `4310` / 帮助 `868`、`AMITSE` `161` 条全部汉化；
   - 从零构建 **917 字形**（103 半角 + 814 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17EC`**，`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset/Prefix = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset/Prefix = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`、`Uncore(SA) Voltage Offset/Prefix = 0x16A5/0x16A7`、`PL1 = 0x13D6`、`PL2 = 0x13DD`）注入单路 `A134C001` v5 驱动（标准双 GUID DEPEX：`665E3FF6... AND 0067835F...`）；
   - 支持 IA / CLR / SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`），`RUN_BUSY` 轮询；`MSR 0x610` 与 PCU CSR `0x0A0040E8/EC` RMW（220W/250W 兜底 + 300W/350W 钳位，禁设 Lock）+ `PpmInitialize` 三点补丁（零售 E5 v3 仍受 `pcode` 熔丝上限约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（含防灰显）与原厂原生 ReBAR**
   - 同步解除 `OverClocking Feature (0x03F0)` 外层 `SuppressIf (0x13FD==0)` 与内层 `GrayOutIf (0x13FC==1)`，并解锁 `Page Policy`、`Memory Training`、`XE Ratio Limit`；`Form 0x0081` 原厂已开放，`$SPF (FE612B72)` 仅同步 20 项默认值，无需指针平移；
   - 原厂 `PciBus (3C1DE39F)` 已内置原生 ExtCap `0x15` ReBAR（`@0xD736` 读取 `Setup[0x48]/[0x49]`），保持 `PciBus` 零改动，默认开启 `Above 4G` + `Re-Size BAR Support` 并禁用 `CSM`。
5. **精准微码清理与四重默认同步**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1`、`0x0406F0` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**、`MPDT` 与 `FIT`（保持 `C_V=0`）；
   - 同步 `FV[0]` + `FV[1]` `StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`：特别将**反向逻辑 `Overclocking Lock (0x13FD)` 由原厂 `0` 修正为 `1 (Disabled)`**，其余甜点值（C2、C3/C6 关、ASPM/L1 关、`Above 4G/ReBAR` 开、CSM 关、四路 Prefix=`[-]`）全部对齐。

---

## 三、刷写与回退说明

1. **Windows 刷写**：以管理员身份运行 **`FLASH_WINDOWS_KBUD4_BIOS_ONLY.bat`**（强制校验 `8388608` 字节后通过 `fptw64 -bios` 刷写并 `fc /b` 回读校验）。DOS 下可用 `X_KBUD4_BIOS_ONLY.bat`。
2. **清 CMOS 与调压**：刷后清 CMOS 或 BIOS 内 `F3` 载入优化默认 + `F4` 保存。调压时 **`偏移符号` 必须选 `[-]`**，建议 Core `-40 mV` 起步逐级加压验证。
3. **Win11 旁路与回退**：系统内按需运行 `WIN11_MCUPDATE_TOGGLE.bat`；回退原厂可执行 `fptw64.exe -f bak\X9UD4001_8M.rom -bios` 或刷回 `BACKUP_BIOS_PRE_KBUD4.BIN`。
