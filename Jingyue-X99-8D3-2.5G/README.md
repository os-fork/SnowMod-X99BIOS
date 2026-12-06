# 精粤 X99-8D3/2.5G 双路魔改 BIOS 刷写套件

> **说明**：基于精粤官方 **X99-8D3/2.5G（$FID `J9984301`，日期 `2024-09-20`）** 原厂 16 MB 固件 [`bak/J9984301.bin`](bak/J9984301.bin) 按例深度定制。⚠️ **当前状态为构建期全量结构与校验通过、待实机上机验证**，建议刷写前自备编程器或保留原厂镜像应急。

## 本版特性与改动

1. **双路全核睿频解锁 + 独立负压降压（`A134C001` + `J8d3MpAll`）**
   - 移植并重编译偏移适配 `J9984301`（`IntelSetup` 长度 `0x17C5`，`OverClocking Feature` 偏移 `0x1619`，Core 偏移 `0x163F`/`0x1641`，CLR 偏移 `0x167A`/`0x167C`）的超频解锁驱动 `A134C001` 与双路 Socket 1 同步伴随驱动 [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi)。
   - 在主板固件使用的 `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（兼容回退 `…3C08`）上同步双路 Socket 0 / Socket 1 的 MSR `0x610`（PL1/PL2）、`0x1AD..0x1AF`（倍频墙）、`0x620`（Ring 倍频）、`0x194` 与 Core/CLR OC Mailbox 负压设置。
   - **已移除 `0x000306F2`（Haswell-EP）微码并同步更新 FIT 表**（保留 `0x406F1 rev 0x0B00002E`、`0x406F0`、`0x306F1`、`0x306F0`）；Windows 11 用户若需屏蔽系统热加载微码可配合 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)。
2. **原生 Resizable BAR + 纯 UEFI 开箱即用（免工具）**
   - 经反汇编确认原厂 `PciBus`（`3C1DE39F`）已原生内置 PCIe Ext Cap `0x15`（读取 `Setup+0x34` Above 4G 与 `Setup+0x35` Re-Size BAR Support），无需注入额外 `ReBarDxe` 或在系统下运行工具。
   - 默认值四路全同步（`FV_NVRAM` + `StdDefaults/9221315B` + `AMITSE $SPF` + `Setup`/`Platform` IFR）：**Above 4G Decoding = Enabled**、**Re-Size BAR Support = Enabled**、**CSM Support = Disabled**。
3. **全中文/双语界面 + SimSun 16px 字库（0 缺字）**
   - 完整汉化 `AMITSE`（150 条）、`Setup`（836 条）与 `Platform`（5,852 条），保留并汉化精粤 X99-8D3/2.5G 专有菜单项（NCT5532D Super IO 智能风扇、新启动项策略、RTC 定时唤醒、PCH 断电后状态、双 2.5G 板载网卡 1/2 控制等）。
   - 向 `AMITSE` 注入合并自仓库全系 ROM 的 SimSun 16px 点阵字库（103 个半角 + 802 个全角字模，全串 0 缺字），并同步修正 `.rsrc` 与 `.reloc` PE 节表。
4. **解锁原厂隐藏菜单并优化默认能效/稳定性**
   - 解除 `Platform` 内 3 处 `SUPPRESS_IF` 隐藏限制：**OverClocking REF**、**Page Policy & Memory Training**、**XE Ratio Limit**。
   - 默认电源/超频策略：**Package C State limit = C2**、**CPU C3 report = Disabled**、**CPU C6 report = Disabled**、**Overclocking Lock = Disabled（允许解锁）**、**OverClocking Feature = Enabled**。
5. **前 8 MB 原厂结构零改动**
   - `8D3ZH.ROM` 前 8 MB（IFD / ME 区域 `0x000000..0x7FFFFF`）与 [`bak/J9984301.bin`](bak/J9984301.bin) 逐字节一致。

## 文件清单与校验信息

| 文件 | 大小（字节） | MD5 | SHA-256 | 说明 |
| :--- | ---: | :--- | :--- | :--- |
| [`8D3ZH.ROM`](8D3ZH.ROM) | `16,777,216` | `6d8a5b1af3d538c47c618f2ae7623bbc` | `ee031e75213196b027058d9ca62ae0e443d214f6e52dca3bfd7a644a7c62b600` | 完整 16 MB 魔改镜像（编程器 / DOS 全片刷写） |
| [`8D3ZH_8M.bin`](8D3ZH_8M.bin) | `8,388,608` | `215e8ca80ab742e8b5b9608622db852e` | `1244fda4b80221f948d7246981ba08cd424a7b820383dbf9da24554d94508a69` | 后 8 MB 纯 BIOS 区域镜像（Windows 下推荐 `-bios`） |
| [`bak/J9984301.bin`](bak/J9984301.bin) | `16,777,216` | `e824f4e33f5718364b96df0311179707` | `8ec1eb8f3868b6058e61ad06cf05fde2f40a7adde92aa0b84d4a8757d8f5a07e` | 精粤原厂 `J9984301`（2024-09-20）备份镜像 |
| [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) | `6,656` | `ef47a028c8ddaa62dfd982e475455942` | `efb76ad3972445cf3082ebe0f127dc9a1c94beb8623c84e407149b51bc9e955e` | 双路 Socket 1 同步驱动（PE 校验和 `0x0000708D`） |

配套脚本与工具：
- [`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat)：**Windows 管理员推荐**（先备份原厂 BIOS，再通过 `fptw64.exe -bios` 仅刷入 `8D3ZH_8M.bin`，不触碰 ME/IFD）。
- [`FLASH_WINDOWS_8D3_FULL.bat`](FLASH_WINDOWS_8D3_FULL.bat)：Windows 下刷写完整 16 MB `8D3ZH.ROM`（仅在 ME/IFD 解锁时适用，通常优先选 `_BIOS_ONLY`）。
- [`X_8D3.bat`](X_8D3.bat) / [`X_8D3_NOBACKUP.bat`](X_8D3_NOBACKUP.bat)：DOS / FreeDOS 下使用精粤原版 `fpt.exe` + `fparts.txt` 刷写 16 MB `8D3ZH.ROM`。
- [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)：Windows 11 一键禁用/恢复系统级 `mcupdate_GenuineIntel.dll`（供 `0x306F2` Haswell-EP 处理器鸡血调试使用）。

## 推荐 BIOS 调优参数

| 菜单路径 | 设置项 | 本版默认值 | 说明 / 建议范围 |
| :--- | :--- | :--- | :--- |
| Advanced / PCI Subsystem | Above 4G Decoding | **Enabled** | 已默认开启，支撑大显存显卡与原生 ReBAR |
| Advanced / PCI Subsystem | Re-Size BAR Support | **Enabled** | 原生 PciBus 支持，开箱生效 |
| Boot / CSM Configuration | CSM Support | **Disabled** | 纯 UEFI 引导，避免 CSM 冲突导致 ReBAR 失效 |
| IntelRCSetup / Power & Perf | Package C State limit | **C2 state** | 兼顾空载节能与降压全核鸡血轻载稳定性 |
| IntelRCSetup / Power & Perf | CPU C3 / C6 report | **Disabled** | 抑制深度负压轻载切入 C6 掉压重启 |
| IntelRCSetup / OverClocking | Overclocking Lock | **Disabled** | 原厂反向逻辑已修正为默认允许动态解锁 |
| IntelRCSetup / OverClocking | OverClocking Feature | **Enabled** | `A134C001` / `J8d3MpAll` 总开关；禁用即可一键旁路 |
| IntelRCSetup / OverClocking | Core / CLR Voltage Offset | `0`（`-` 符号） | 可按体质设置 `-20` 至 `-110 mV`（需同时将偏移符号设为 `-`） |

## 应急回滚

1. 若刷新后仍可进系统或进 DOS，可直接用原厂备份 [`bak/J9984301.bin`](bak/J9984301.bin) 刷回（`fptw64.exe -bios -f ...` 对应截取后 8 MB，或 DOS 下 `fpt.exe -f bak\J9984301.bin` 全片恢复）。
2. 若刷写后因降压过度无法自检，可先执行 **CMOS 清零（Clear CMOS）** 恢复默认零偏移设置；如需要完全退回原厂固件，可使用 CH341A 等编程器读取主板 SPI Flash 并烧录 16 MB [`bak/J9984301.bin`](bak/J9984301.bin)。
3. 如仅怀疑鸡血超频与双路驱动兼容性，可在 BIOS 中将 `OverClocking Feature` 设为 `Disabled`，`J8d3MpAll` 与 `A134C001` 会直接旁路写入；或通过 EFI 变量 `J8d3Dig` / `J8d3Log`（GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）查看启动期两路 MSR 执行状态。
