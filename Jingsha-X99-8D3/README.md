# 劲鲨 JINGSHA X99-8D3 双路（`KLX99017`）双语全动态鸡血 + 双路伴随同步 + IA/CLR/SA 调压 + 移植原生 ReBAR 魔改 BIOS 套件

> [!WARNING]
> **当前状态：⚠️ 未实机测试**（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）

基于劲鲨 **X99-8D3** 双路原厂 16 MB 固件 [`bak/X99-8D3.rom`](bak/X99-8D3.rom)（`$FID = KLX99017`，BIOS 日期 `09/10/2019`，SMBIOS Type 2 保留原厂 `X99-D3`）深度定制，实现**中英双语界面 + SimSun 16px 点阵 0 缺字字库 + `A134C001` v5 + `Js8d3MpAll` 双路同步（含 BSP 双路 PCU CSR RAPL 同步）+ 开放 `0x0081` 内存时序（`$SPF` 2,110 处指针 `+15` 平移）+ 移植同源原生 `PciBus` Resizable BAR + 四重默认存储同步调优**。

> **刷写有风险，请务必在刷写前备份原片并核对主板型号为 劲鲨 JINGSHA X99-8D3 双路主板（双路 Dual-Socket LGA2011-3，16 MB SPI Flash）。推荐优先使用 `FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat` 仅刷 8 MB BIOS 区。**

---

## 一、固件目录与校验值

> **`bak/` 文件夹说明**：本目录 [`bak/X99-8D3.rom`](bak/X99-8D3.rom) 即为本次魔改作为基底的原厂 16 MB BIOS 镜像，供前 8 MB IFD/ME 一致性对比与原厂回退使用。

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ JS8D3ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_JS8D3_FULL.bat      # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_JS8D3.bat / X_JS8D3_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                # 双路伴随驱动源码与二进制（A134C001 / Js8d3MpAll）
├─ README.md                           # 本说明文档
└─ bak/
   └─ X99-8D3.rom                       # 原厂 16MB 底包
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `67a6efcde724304e67c9f5b076fa6eaa` | `a20ee82ccf15dfaa01269238ec00256c9a6f70c2c6590d913ba0a220b711c855` |
| **`JS8D3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `01e3f1b586709a8815ee67fed17ce0df` | `4117c7b43c6e761e26dfc4bd2949edc6c4854f5e500db3334696f4b2dc82d768` |
| [`bak/X99-8D3.rom`](bak/X99-8D3.rom) | `16,777,216` | 原厂 16MB 底包 | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |
| [`src/A134C001.efi`](src/A134C001.efi) | `11,264` | Socket 0 主驱动（`A134C001` v5 + PCU CSR） | `ec67691f0385a515a41511326931dbd8` | `c8764c3c80eddc964e49673d814fc25e64d93e92d93375ee34a76e2c9f228365` |
| [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi) | `7,680` | 双路 Socket 1 伴随驱动（AP MSR + BSP CSR） | `e76ddffd2fdec082454768c83646b407` | `dee5a65ece3f1d7984f3f58e59b950db2f2094e9b8d00c05162d146e624cbeef` |

---

## 二、核心架构与魔改特性

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `JS8D3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/X99-8D3.rom`](bak/X99-8D3.rom) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS Type 2 厂商/型号（`X99-D3`），`SnowModBrandDxe` 仅在 `ReadyToBoot` 更新 BIOS Brand/Version（`SnowMod-JS8D3-017`）与 Type 2 Version（`1.0 / SnowMod-JS8D3-017`）。
2. **中英双语界面 + SimSun 16px 点阵字库（0 缺字）**
   - 完整汉化 `AMITSE`、`Setup` 与 `Platform` 核心交互菜单，注入 **909 字形**（103 半角 + 806 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **双路全动态鸡血 + Socket 1 伴随驱动 + 双路 PCU CSR 同步（`A134C001` v5 + [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi)）**
   - 针对本板 `IntelSetup`（总长 **`0x17CB`**，`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F`）注入 Socket 0 主驱动 `A134C001` 与双路 Socket 1 同步驱动 **`Js8d3MpAll`**（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`，绑定 AMI `MP_SERVICES …3D08`）；
   - AP 回调同步 Socket 1 的 `MSR 0x610`、`0x1AD..0x1AF`、`0x620`、`0x194` 及 `MSR 0x150` 三路 `[-]` 负压（`5–110 mV`，SA 先以 `0x80000310` 探测）；BSP 线程分别对 `SocId = 0` 与 `SocId = 1` 同步写入 PCU CSR **`0x0A0040E8 / 0x0A0040EC`**（禁设 `bit 31` Lock），并由 `PpmInitialize` 三处补丁解除 `ExitPmAuth` 覆写与锁死。
4. **移植同源原生 `PciBus` Resizable BAR（绑定 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动）**
   - 原厂 `PciBus` 不含 ExtCap `0x15` ReBAR 分支，已从同源 `Koenao-X99D4M4` 移植原生 `PciBus (3C1DE39F)` 并重定位 `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`；BIOS 中 `Above 4G Decoding` 默认 `Enabled` 且禁用 `CSM`，开箱自动激活原生 ReBAR（免 `ReBarDxe` 与 `ReBarState.exe`）。
5. **全隐藏超频与 `0x0081` 内存时序解锁 + `$SPF` 偏移同步**
   - 解锁 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)`、`XE Ratio Limit (0x0381)`，插入 15 B `REF` 开放 **`Memory Timings & Voltage Override (0x0081)`**，并已对 `$SPF (FE612B72)` 内 **2,110 处**指针精确 `+15` 平移校验。
6. **精准微码清理（保留 `0x406F1` 与 `MPDT`）**
   - 移除 2 份 `0x000306F2` 微码并紧凑前移，保留 `0x000306F0/1`、`0x000406F0` 与 **E5 v4 `0x000406F1 rev 0x0B000021`**（2017-03-01）及 `MPDT`，同步维护 `FIT`。
7. **四重默认存储全同步**
   - 默认配置：`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Above 4G = Enabled`、`CSM = Disabled`、`S3 = Disabled`、`CPU C State = Enabled`、`Package C State limit = C2`、`CPU C3/C6 = Disabled`、`Bi-directional PROCHOT# = Enabled`、`MemTest = Disabled`。

---

## 三、刷写与启用流程

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将 `Jingsha-X99-8D3` 目录放到纯英文短路径下（如 `D:\JS8D3\`），右键 **`FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat`** → **以管理员身份运行**（自动硬件预检、备份 `BACKUP_BIOS_PRE_JS8D3.BIN`、写入 `JS8D3ZH_8M.bin` 并执行 `fc /b` 回读校验，FPT 提示时按 `Y`）。
- **Windows 整片刷写（16 MB）**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_JS8D3_FULL.bat`** 刷入 `JS8D3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 `X_JS8D3.bat` 并按 `Y`。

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
如需恢复原版固件，可将 [`bak/X99-8D3.rom`](bak/X99-8D3.rom) 复制到目录并执行 `fptw64.exe -f X99-8D3.rom`（或使用刷机时自动生成的 `BACKUP_BIOS_PRE_JS8D3.BIN` 执行 `fptw64.exe -f BACKUP_BIOS_PRE_JS8D3.BIN -bios`）；如需恢复 Windows 原版 Intel 微码，再次运行 `WIN11_MCUPDATE_TOGGLE.bat` 按 `R` 即可还原。
