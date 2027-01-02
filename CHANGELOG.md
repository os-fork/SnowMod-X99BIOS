# 更新记录（Changelog）

- Windows 套件 v6.5 新增本地兼容性报告、按 C 复制和独立只读检测，GUI 使用相同的 JSON 格式。不自动上传。

- Windows 套件 v6.4 新增独立整片备份、IFD 布局检查、从 ROM 提取 BIOS、精简打包和独立 FPT 候选库。

- Windows 套件 v6.3 统一为 FLASH_WINDOWS.bat 和 board.json，支持按文件选择、分次备份与回读校验。EFI 仅提供 P8D3 实验性构建。

> English version: [CHANGELOG_EN.md](CHANGELOG_EN.md) ｜ 官网门户：[更新公告 ↗](https://snow930.github.io/changelog/) ｜ 固件基线：[全仓收敛审计矩阵](docs/CONVERGENCE_MATRIX.md)

由于本仓库各主板的一键刷写套件（`*-flash-kit.zip`）会在对应 Release Tag 下就地更新，本文件按时间倒序记录各阶段的**新增主板**、**核心固件修复与改进**、**验证状态变化**，以及**老用户是否需要重刷**的建议。

---

## 2027-01-02

### 🛠️ 刷写套件支持 `compatible_fids` 并登记昂迅 `Angxun-X99-XD3` V2.2（`X9XD3004`）

> **是否需要重刷**：本次为刷写套件兼容性与元数据更新，**不涉及 BIOS 镜像改动，无需重刷**。

* **刷写套件新增可选字段 `compatible_fids` / `compatibleFids`**（`common/boards.json` → `tools/board_metadata.py` → `tools/flash_kit.py` → `common/flash-core.ps1` / `common/flash-menu.ps1`）：
  * `tools/board_metadata.py` 强制校验格式合法、无重复、不含主板自身主 `fid`，且不得与其他主板的主 `fid` 或 `compatible_fids` 冲突；
  * `common/flash-core.ps1` 的 `Confirm-BoardId` 新增 `-AllowCompatible`：**仅放行本机备份与恢复备份**（8 MiB BIOS 区备份/恢复及整片备份），**待刷目标镜像仍严格校验主 `fid`**（不匹配继续红色高风险告警）；
  * `common/flash-menu.ps1` 顶栏显示 `(兼容: ...)`，全仓适用的 `一键刷写BIOS.bat` 已同步重生成，并补齐 `tools/test_board_metadata.py`、`tools/test_kits.py`、`tools/test_flash.ps1` 回归测试。
* **[昂迅 X99-XD3](Angxun-X99-XD3/README.md) 登记兼容批次 `V2.2`（`$FID = X9XD3004`，`2026-12-14`）**：经整片逐模块核验，其前 8 MB IFD/ME（`b5c3cc2c...2e5e46fe`）、FIT/微码表、`NCT5532D` Super-I/O 及全部硬件驱动与 `V2.11`（`X9XD3003`）逐字节一致；已登记至 `compatible_fids` 并同步更新 `expected_product_regex`、`pcb_check_note` 与双语说明。

### 🧱 元数据 SSOT 收敛、`board_metadata` 校验门禁与预检对齐

> **是否需要重刷**：本次为构建/校验工具链与预检元数据重构，**不涉及 BIOS 镜像改动，无需重刷**。

* **`common/boards.json` 收敛为 `flash_precheck` 唯一事实来源（SSOT）**：移除 `tools/board_pipeline.py` 中硬编码的板卡预检副本表（净删 900+ 行），顶层 `sockets`、`shared_fid_groups` 与 `shared_fid_siblings` 改为由 `sync-manifest` 自动派生（同步规范化 `Huananzhi-X99-QD4-V1.0/V3.0`、`Jingyue-X99-TITANIUM-D3/D4-V1.21`、`Jingyue-X99M-H-D3`、`Koenao-X99-Turbo-V1.31`、`TG-X99G581` 的 `sharedFidSiblings` 排序）。
* **新增 `tools/board_metadata.py` 全入口强制校验与 `precheck_reviewed` 门禁**：在 `sync-manifest`、`verify-all`、`flash_kit.py`、`--register` 及 `.github/workflows/check-hardware.yml` CI 强制执行，新板骨架默认 `precheck_reviewed: false`；补齐 `tools/test_board_metadata.py` 与相关回归测试，并归一化 `tools/test_flash.ps1` 的 ACL 测试夹具。
* **预检规则对齐**：同步 `Koenao-X99E3-V1.4`（补充 `KLX99114` 跨刷拦截与科脑 `X99E V1.3` 同源说明）和 `TG-X99G581`（补充 `X99H671|H671` 匹配正则与同源说明）至 `common/boards.json`、`board.json` 与 `manifest.json`。

### 📝 社区文档补充：科脑 `Koenao-X99-D3M4` 套牌机型与 4 槽内存提示（PR #90）

* **[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**：根据 [PR #90](https://github.com/snow930/SnowMod-X99BIOS/pull/90) 补充铭穗 `MSEOI X99M-V5-PLUS-D3` 套牌/换牌提示与跨固件 4 槽内存兼容性排查建议（保留原版 `X99-D3M4` `4×4GB` 正常实测记录，并强调严禁跨刷 DDR4 板型）。仅文档更新，无需重刷。

### 🔧 零挪动重建加固昂迅 `Angxun-X99-XD3`（`FV_MAIN` 原地 `PAD (0xF0)` + 防混刷规则 + 文档同步）

> **是否需要重刷**：此前刷入本次零挪动重建之前任意历史构建（包括旧版 `v5.5` 与 `2027-01-02` 早期 `v5.6 RC9`）并遇到「进不去 BIOS / 每次重启需清 CMOS」的 `X99-XD3`（`$FID = X9XD3003`）用户**建议重刷本版**（老显卡 / MBR 盘务必选 `_DEF`）；当前稳定运行的用户按需更新。

* **[昂迅 X99-XD3](Angxun-X99-XD3/README.md)**（`V2.11`，单路 DDR3，C612 SPS `PCHSTRP0 = 0x41209783`，`$FID = X9XD3003`，`2026-05-07`，`NCT5532D`，16 MB SPI）：
  * 基于 `原厂底包/X9XD3003_ZH_16M.bin` 采用 **`FV_MAIN` 零挪动原地 `PAD (0xF0)`** 重建甜点预设版（`XD3ZH_8M.bin` / `XD3ZH.ROM`）与 `_DEF` 版（`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`），7 个替换/移除槽位原位填等长 `PAD (0xF0)`、更新模块追加至原厂末尾（16 MB ROM 偏移 `0xBD44F8`，8 MB 镜像内 `0x3D44F8`），修复历史构建 209 个未改动原厂模块移位问题（另移除 1 个原厂 Logo 槽位；现 `moved_unchanged = 0`、`gaps = 0`、剩余空闲 `1.34 MB`）；保留全部 `v5.6 RC9` 驱动（`A134C001 v5.6 RC9`、`A134S3Pei v5.6`、`SnowModGopLogoDxe` v2、`SnowModBrandDxe`）与四重默认配置；
  * 在 `tools/board_pipeline.py`、`common/boards.json`、`Angxun-X99-XD3/board.json` 补齐 `Angxun-X99-XD3` 批次说明与防混刷正则（拦截 `X99-XD4`、`X99-DS3`/`DS4`、`X99-QD3`、双路 `DD31`/`DD41`/`2D3`、`P3`/`P8D3`/`DM3` 等非 `X9XD3003` 变体）；
  * 清理中英文 `README` 错字（`本机本机备份`、`按需开启 按需开启`、列表缩进）、过时 `v5.5`/`v5.1` 及 `20–110 mV` 旧描述并同步四端 MD5/SHA-256。

### ✅ 社区实测同步：科脑 ZX-X99D4M4 V1.11（X99M4003）

* [主板说明](Koenao-ZX-X99D4M4-V1.11/README.md)：[官网 Waline #64](https://snow930.github.io/boards/koenao-zx-x99d4m4-v1-11/#checkin)（2027-01-02）：E5-2680 v4 / 32 GB DDR4 / RX580，甜点预设版正常点亮、跑分正常、GPU-Z ReBAR 已开启；具体镜像及刷写方式、v3 全核鸡血和三路负压尚未验证。
* 本次仅更新验证状态及记录，不涉及 BIOS 镜像改动，无需重刷。

### ✨ 新增 3 款主板（定制静态 `brand_logo.bmp`）+ 1 款去重兼容补注（全仓扩至 117 款）

> **是否需要重刷**：本次为新增主板与精粤 `X99M-PLUS D3/D4 V4.1` 去重兼容元数据更新；老主板用户**无需重刷**。

* **新增 [`Aigo-X99M-D3`](Aigo-X99M-D3/README.md)**（`$FID = A99M4301`，`2023-11-21`，DDR3，非 C612 8 系桥 `ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，原厂原生 ReBAR，全套 `SnowMod v5.6` + `Form 0x0081` + `$SPF` + 定制 `brand_logo.bmp` + `907` 字形）。
* **新增 [`Huananzhi-X99-AD4-V2.0`](Huananzhi-X99-AD4-V2.0/README.md)**（`X99-AD4 V2.0/V2.2`，`$FID = X9AD4008`，`2022-12-08`，DDR4，正统 C612 `SPS 3.1.3.72`，`ALC897`，同源移植 `AD4 V2.3` 原生 ReBAR 并反汇编重定位 `Setup 0x7E→0x7D` / `IntelSetup 0x17EC→0x17CB` / 33 处偏移，全套 `SnowMod v5.6` + `Form 0x0081` + `$SPF` + 定制 `brand_logo.bmp` + `922` 字形）。
* **新增 [`Koenao-X99Z-V102-C612RD25`](Koenao-X99Z-V102-C612RD25/README.md)**（`$FID = C612RD25`，`2023-07-14`，实测为非 C612 8 系桥 `ME 9.1.37.1002`，`PCHSTRP0 = 0x8020D783`，与旧版 `C612RD24R` 前 8MB 差异 `45,440 B` 严禁混刷；已移除外挂 `ReBarDxe` `A8EE1777` 并同源移植原生 ReBAR `PciBus`，全套 `SnowMod v5.6` + 定制 `brand_logo.bmp` + `904` 字形）。
* **去重补注 [`Jingyue-X99M-PLUS-D4-V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README.md)**：夸克备份 `X99M PLUS D3(V4.1)主板BIOS文件(1).rar`（`JGINYUE_X99M.bin`，MD5 `1F7E630B4FFB5C9D8C18561857261495`，`2022-06-15`）与 `D4-V4.1` 原厂底包 **100% 逐字节相同**；不重复建板，已将 `expectedMemory` 放宽为 `ANY` 并补齐 `D3-V4.1` / `D4-V4.1` 批次对照说明。
* **待补齐**：超微 `Supermicro X10DAi`（官方 `X10DAi1.A04.zip` 需登录 Supermicro.com 账号下载，待提供原厂底包后立即补齐）。

### 🚀 全仓推广 SnowMod `v5.6`（RC9）与统一新版极简 `SnowMod` 开机 Logo（113 款主板；全仓 114 款）

> **是否需要重刷**：日常不禁用 SVID 且对旧 Logo 无偏好的玩家**无需急于重刷**；需要 SVID PowerCut 冷启一次生效、P1 延迟复位加固或新版开机 Logo 的用户可按需更新（老显卡 / MBR 盘务必选 `_DEF`）。

* **RC9 驱动与帮助文本推广（111 款标准板 + 2 款仅编程器板；`Gigabyte-GA-X99-UD4-V1.0` 保持 `v5.5` 不动）**：
  * 针对 Haswell-EP（`0x306F2`）断电冷启禁用 SVID 返回 `CC=0x07`（`OC_MB_REBOOT_REQUIRED`）的硬件行为，新增 `SmSvidRst` 1 字节 NV 防死循环守卫（写后回读核验）与单次自动 Warm Reset，第 2 启立即清零并置位 `DIAG_SVID_RST = 0x00040000`；`A134S3Pei.c` 保持零复位。
  * 修复复核发现的 P1 边界：`gPendingSvidReset = 1` 延迟复位分支同步跳过 boot 1 `OC_LOCK` 写入，并在 `FinishPerf` 中独立注册 `OnPerfEndDxe`（即使 `OnPerfReady` 注册失败仍可触发复位），补齐 `tools/test_v56.py` 回归断言。
  * 同步更新 `[SVID Support]` / `[SVID Control Enable]` BIOS 右上角帮助文本与诊断脚本 `0x00040000` 解码；`Huananzhi-X99-TF-V7.0` 定点回收内部空闲 PAD `[208]`/`[211]`（零原厂模块搬移）；`ASRock-X99-Extreme3`（`0x17C7`、`OFF_CLR_MIN_RATIO=0x17B5`）尾部原地更新 `A134C001`，裸 `_FIT_` 表逐字节不变。
  * 实机验证：华南 `X99-TF V3.0 + E5-2696 v3` 断电冷启一次进系统 `TFV30A134Dg = 0x00041BAE`（详见 [docs/v5.6.md](docs/v5.6.md) 与 [收敛矩阵](docs/CONVERGENCE_MATRIX.md)）。
* **统一新版极简 `SnowMod` 开机 Logo（110 款标准板）**：
  * 基于 `brand_logo.bmp`（`1200×900` 8bpp 灰度）无损居中裁切为 `492×400` 更新 `common/src/snowmod_logo_492x400.h`，全量重编替换 **77 款 `SnowModGopLogoDxe`**（`LZMA-FFS = 26,319 B`）与 **33 款静态 `492×400` BMP** 主板；保留 `PASN-X99-I9T-V1.3-GUI`、`Supermicro-X10DRi`、`ASRock-X99-Extreme3`、`Gigabyte-GA-X99-UD4-V1.0` 原厂 Logo。
* **元数据修正**：同步更新 `ASRock-X99-Extreme3/README.md` 与 `common/boards.json` 中残留的 `v5.5` 品牌版本标注，并同步 `manifest.json`（含 `SnowMod-X99-Safe-Flasher` 索引）。

### ✨ 新增主板：劲鲨 `Jingsha-X99SE-D3`（`X94TP001` / 非 C612 `ME 9.1.40.1000`，全仓扩至 114 款）

* 响应 [Discussion #89](https://github.com/snow930/SnowMod-X99BIOS/discussions/89)（`@Meeguru`）适配 [劲鲨 `X99SE_D3 V1.0`](Jingsha-X99SE-D3/README.md)（单路双通道 4 槽 DDR3，`$FID = X94TP001`，SMBIOS `JIKE / X99SE_D3 / V1.0`，`10/08/2026`，非 C612 `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，`NCT5532D`，16 MB SPI）。
* 登记 `SHARED_FID_GROUPS["X94TP001"]` 跨刷防护提示：**严禁与同 `$FID` 但为正统 C612（`SPS 3.1.3.72`）的华南 `X99-4MT PLUS V1.0` 混刷**。
* 采用 `SnowMod v5.6` 全套工艺（精准清除 `0x306F2` + 维护 `FIT`/`MPDT`、纯净 `FV[0]` 单条 `StdDefaults`、`A134C001 v5.6` + `PpmInitialize` 3 补丁 + `A134S3Pei v5.6`、保留原厂原生 ReBAR `PciBus`、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3`、全 23 项四重默认同步 + `_DEF` 伴随版、`SimSun 16px` 924 字形 0 缺字、三层品牌印记 + `SnowModGopLogoDxe`）。

---

## 2027-01-01

### 🚀 全仓统一升级至 SnowMod `v5.6`（RC7）：110 款标准板 + 2 款仅编程器板

> **是否需要重刷**：当前在 `v5.5` 上稳定运行且无问题的玩家**无需重刷**；需要 `SmPwrSnap v2` 遥测、`SmPerfMode` 性能模式切换、16-bit `Tau` 修复或遇到不锁倍频 CPU `OC_LOCK` 点不亮问题的用户建议更新（老显卡 / MBR 盘务必选 `_DEF`）。

* **全仓驱动栈统一升级至 `v5.6`（RC7，构建日期 `01/01/2027`）**：
  * **110 款标准主板**（224 份 `*_8M.bin` 与对应 16 MB `*.ROM`，含 12 款双路 `*MpAll` 与 `HSGM-X99-PF7` / `Huananzhi-X99-T8-V7.0` 多变体板）全部从 `common/src/` 重编译注入 `A134C001 v5.6`、`A134S3Pei v5.6`、`X99MpAll v5.6`（双路）与 `SnowModBrandDxe v5.6`；同步刷新 5 个含 `src/*.efi` 目录。
  * **2 款仅编程器主板同步升级**：[超微 `Supermicro-X10DRi`](Supermicro-X10DRi/README.md)（`0x17CA` 双路，`A134C001` + `SmX10MpAll` + `A134S3Pei` + `Brand`）与 [华擎 `ASRock-X99-Extreme3`](ASRock-X99-Extreme3/README.md)（`0x17C7` 实证 IFR 偏移，零挪动 `PAD (0xF0)` + 尾空闲区追加，严格锁死 `0xDF0000` 裸 `_FIT_` 表原字节不变）。
  * **1 款专项保留**：[技嘉 `Gigabyte-GA-X99-UD4-V1.0`](Gigabyte-GA-X99-UD4-V1.0/README.md)（`0x17CD` 非标 14 MB 布局，无标准 Intel OC 字段）继续保留现有 M.I.T. 专用 `v5.5` 镜像不动。
* **核心改进（详见 [docs/v5.6.md](docs/v5.6.md)）**：
  * `SmPwrSnap` 升级至 **v2（168 字节，前 88 字节兼容 v1）**，无条件注册 `EndOfDxe` 回调完成只读 `MSR 0x601/0x610` 与 PCU CSR（`0x0A0040E8`/`EC`）四阶段采样与漂移掩码记录；
  * `A134C001` 与 `A134S3Pei` 统一修复 `OFF_PL1_TIME_WIN`（`Tau`）16-bit 读宽与越界校验，S3 唤醒 CSR 写入条件放宽为 `e8 != 0xFFFFFFFFU`；
  * 全部保持原有四重默认（`C0/C1`、`PL1 Auto / Tau 56s`、`Core -30 mV / CLR -20 mV / SA 0 mV`）、`PpmInitialize` 策略（7 款兼容板继续保留原厂）、`IFD/ME` 字节一致及 `_DEF` 伴随版一致性；
  * 刷写套件打包工具 `tools/flash_kit.py` 的 `STAGE_TOOLS` 新增纳入 `性能模式切换.bat` 与 `分线程测试.bat`。

---

## 2026-12-31

### ✅ 社区实测同步：劲鲨 `Jingsha-X99-D8I-PLUS`（`X99-D8I` 实测 `v5.5` 8MB 完美使用）

> **是否需要重刷**：本次仅更新验证记录与文档笔误，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

* **[劲鲨 JINGSHA X99-D8I+ / X99-D8I](Jingsha-X99-D8I-PLUS/README.md)**（`$FID = X99-D007`）：QQ 群友 **2698v3-劲鲨d8i** 实机反馈，在 **劲鲨 X99-D8I** 主板（`E5-2698 v3`）上先用编程器写回原版 BIOS，再刷入网站最新 `v5.5` 8 MB 定制镜像后完美使用，进一步验证 `X99-D8I` 与 `X99-D8I+` 同底包通用及 `v5.5` 稳定性；同步清除根 README 与子 README 中残留的“v5.4 待实机反馈”标注，并修正子 README 中旧版 `v5.4` 修复记录标题与 `C2` / `0 mV` 历史笔误。

### 🔧 升级科脑 `Koenao-X99D4M4`（`V1.13 / X99M4004`）至 `v5.6`（修复 E5-1650 v3 `OC_LOCK` 点不亮）

> **是否需要重刷**：使用 **E5-1650 v3** 等不锁倍频 CPU 且刷旧版 v5.5 点不亮的用户**建议重刷**（老显卡 / MBR 盘务必选 `_DEF`）；当前已稳定运行的用户无需折腾。

* **[科脑 KOENAO X99D4M4](Koenao-X99D4M4/README.md)**（`ZX-X99D4M4 V1.13` / `$FID = X99M4004`，16 MB SPI）：
  * 将甜点预设版（`D4M4ZH_8M.bin` / `D4M4ZH.ROM`）与 `_DEF` 版（`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`）统一升级至 **`v5.6`**（`A134C001 v5.6` + `A134S3Pei v5.6` + `SnowModBrandDxe v5.6`，`SnowMod-D4M4-v5.6`，`12/31/2026`）；
  * 彻底移除旧版 v5.5 在已置位 `MSR 0x194[20]`（`OC_LOCK`）时强行清锁的 `btr + wrmsr 0x194` 分支（改为记录 `DIAG_OC_SKIPPED = 0x10000` 安全退出），解决原厂 `PpmInitialize` 在 `ocBins == 7` 下触发 `#GP(0)` 死机点不亮问题；新增纯内存 `SmPerfSnap` / `SmPwrSnap` 与 `EndOfDxe` 诊断快照；
  * 逐字节保留原厂 `IFD/ME`、原厂未改动 `PpmInitialize (3FFCAE95)` 与原厂原生 Resizable BAR `PciBus`，全部默认预设与双语汉化保持不变；同步修正 README 中遗留的 `C2` / `S3` / `v5.5` 描述。

### 🔧 重建加固科脑 `Koenao-X99-D3M4`（`FV_MAIN` 零挪动 `PAD (0xF0)` + 原厂 `PpmInitialize` + `v5.6`）

> **是否需要重刷**：此前遇到黑屏、过自检不亮屏或重启关机问题的 `X99-D3M4`（`$FID = X99M4005`）用户建议重刷（老卡 / MBR 盘务必选 `_DEF`）；当前稳定运行的用户无需折腾。

* **[科脑 KOENAO X99-D3M4](Koenao-X99-D3M4/README.md)**（`$FID = X99M4005`，DDR3，8 系桥 `PCHSTRP0 = 0x0020D783`，16 MB SPI）：
  * 基于 `bak/X99D3M4_dump.bin` 改用 **`FV_MAIN` 零挪动原地 `PAD (0xF0)`** 封装重建（全部未改动原厂模块 `0` 移位，修复旧版 193 个模块移位隐患），甜点预设版 `D3M4ZH_*` 与 `_DEF` 版 `D3M4ZH_DEF_*` 同步重建；
  * **保留原厂未改动 `PpmInitialize (3FFCAE95)`**（原位 `0x0C3B80`，15,008 B，并加入 `ORIG_PPM_BOARDS`），与同源 `D4M4 V1.11/V1.13` 保持一致；
  * 升级 `A134C001` / `A134S3Pei` / `SnowModBrandDxe` 至 **`v5.6`**（`SnowMod-D3M4-v5.6`，`SmPerfSnap` + `SmPwrSnap` + `1AF[63]`/`OC_LOCK` 加固）；重算补齐 `GraphicsConsole (43E7ABDD)` 与 `CsmVideo (29CF55F8)` 的 PE `CheckSum`；
  * 补齐 `board.json` 批次防呆（防与 8 MB `ZX-X99D3M V1.21` `99D3M006` 或 DDR4 `D4M4` `X99M4003`/`X99M4004` 混刷），修正 README 中遗留的 `C2` 描述为 `C0/C1`。

### 🔧 纠偏 `Jingsha-X99-8D3`（烈焰战神 / PCB `X99 V1.0Y`，`KLX99017`）为单路 8 槽 DDR3 并升级至 `v5.6`

> **说明**：经核对社区提供的 `劲鲨X99-8D3烈焰战神YBIOS.rom`（与仓库 `bak/X99-8D3.rom` 除运行态 NVRAM 外逐字节一致）及实拍 PCB 丝印 `X99 V1.0Y`，确认该板实为**单路 8 槽 DDR3 大板**，并非双路。

* **单路纠偏与防混刷加固**：`common/boards.json` / `board.json` / `tools/board_pipeline.py` 将 `sockets` 修正为 `1`，补充防混刷规则（`danger_bios_date: "2023-04-21"` 硬拦截 2023 新版 `X99 V1.0` `$FID=KLX99018`，严禁与 `X99-D8I-PLUS` 单路 `$FID=X99-D007` 或其他 `X99-D8` 系列混刷）；删除已废弃的 `Jingsha-X99-8D3/src/` 目录并同步更新 DOS 脚本与中英文文档。
* **升级至 `v5.6`**：原位以等长 `PAD (0xF0)` 零挪动移除多余的 `Js8d3MpAll`（`425CA10D`），同步重编甜点预设版与 `_DEF` 版（`JS8D3ZH_8M.bin` / `JS8D3ZH.ROM` / `JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`）为 `A134C001 v5.6` + `A134S3Pei v5.6` + `SnowModBrandDxe v5.6`（`SnowMod-JS8D3-v5.6`）。

### 🔧 修复 5 款 X99 主板超频菜单隐藏问题（零字节位移原地解锁，甜点预设版与 `_DEF` 同步更新）

> **是否需要重刷**：若您需要在 BIOS 内直接调节鸡血/负压/功耗墙参数，建议重刷对应主板新版 8 MB 镜像（`tools/unlock_oc_menu.py` 零挪动更新，前 8 MB IFD/ME 与默认甜点配置不变）。

* **[华南金牌 X99-4MF](Huananzhi-X99-4MF/README.md)**（`$FID = X94MF005`）：`Platform` `Form 0x0001` 下 `Ref(0x03F0)` 的 `SuppressIf TRUE (46 02)` 原地改为 `FALSE (47 02)`（保留 `SystemAccess == 1` 权限灰显）。
* **[昂讯 X99-QD3 V2.0](Angxun-X99-QD3-V2.0/README.md)**（`$FID = X9QD3003`）：`Platform` `Form 0x0001` 下 `Ref(0x03F0)` 的 `SuppressIf IntelSetup[0x163D]==0` 原地改为 `== 0x00FF`（保留 `SystemAccess == 1` 权限灰显）。
* **[科脑 ZX-DU99D4 V1.41](Koenao-ZX-DU99D4-V1.41/README.md)**（`$FID = DU994400`）：`Platform` `Form 0x0001` 下 `Ref(0x03F0)` 的 `SuppressIf IntelSetup[0x1617]==0` 原地改为 `== 0x00FF`。
* **[TG-X99G581](TG-X99G581/README.md)**（`$FID = X99H8816`）：`Platform` `Form 0x0001` 下 `Ref(0x03F0)` 的 `SuppressIf IntelSetup[0x15F6]==0` 原地改为 `== 0x00FF`。
* **[EVGA X99 FTW K](EVGA-X99-FTW-K/README.md)**（`$FID = 1ASUX208`，三层解锁）：
  1. `Platform` `Form 0x0001` 下 `Ref(0x03F0)` 的 `SuppressIf UINT64(1)` 原地改为 `UINT64(0)`（`A134C001` 真实消费的 `IntelSetup` 超频入口）；
  2. `AMITSE` `gPagesToRemove`（`0x2150..0x216F`）中清零 `Platform Form 0x0001` 的 32B 隐藏项，恢复顶栏 `Intel 平台设置`（`IntelRCSetup`）标签页；
  3. `Setup` `Form 0x2712`（`高级`）下 `Ref(0x2855)`（`性能调校`）的 `SuppressIf`（`QID=0x0010`, `Setup[0x1DF]==1`）仅将该条改为 `== 0x00FF`，不改动 `Setup[0x1DF]` 默认值，避免误放行其他 7 个隐藏菜单。

---

## 2026-12-30

### ➕ 新增科脑 `ZX99_V1.31`（`KLX99114`，8MB 纯 BIOS）与精粤 `X99M GAMING D3 V1.0`（`X9MPS004`），全仓扩至 113 款 / 17 品牌（`v5.6`）；完成 2 份底包同源去重

* **[科脑 ZX99 V1.31 (`ZX99_V1.31` / `KLX99114`)](Koenao-X99-KLX99114/README.md)**（`$FID = KLX99114`，`2024-03-06`，SMBIOS `INTEL / X99`，`NCT5532D`，**8 MB 纯 BIOS Region 底包**，`⚠️ 未实机测试`）：
  * 仅产出 8 MB 镜像 `KL114ZH_8M.bin`（甜点预设版）与 `KL114ZH_DEF_8M.bin`（原版默认版），配 `X_DOS_BIOS_ONLY.bat`（`-bios`）。
  * 原包已不含 `0x000306F2` 微码但内置旧版固定 `Ser8989_DXETurboHack` (`E7DF4CFA`)，已彻底清除；注入 `A134C001 v5.6`（`Kl114A134Dg`）、`PpmInitialize` 3 点补丁（`7 B`）与 `A134S3Pei v5.6`；保留原厂原生 ReBAR `PciBus`（`69,216 B`，与 `KLX99115` 逐字节一致）；Mode 0 对齐 `800×600`；安全扩容 `Platform .rsrc +0x20` 并插入 `Form 0x0081` + `$SPF` 平移 `2,111` 处指针、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`；四重默认同步 + 活跃 `FV[1]` 尾节点对齐；`SimSun 16px` `895` 字形 `0` 缺字（含 `[Above 4G Decoding]` 防乱码警示）；`AMITSE` 顶底栏 + `SnowModBrandDxe`（`SnowMod-KL114-v5.6`）+ `SnowModGopLogoDxe`。
* **[精粤 X99M GAMING D3 V1.0](Jingyue-X99M-GAMING-D3/README.md)**（`$FID = X9MPS004`，`2024-10-09`，DDR3，正统 C612 `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`，`NCT5532D`，16 MB SPI，3 顶级 FV，`⚠️ 未实机测试`）：
  * 基于压缩包内原厂未鸡血 `X9MPS004.bin`（弃用 `JX_BIOS.bin`），产出 `MGD304ZH.ROM` / `MGD304ZH_8M.bin` 与 `MGD304ZH_DEF.ROM` / `MGD304ZH_DEF_8M.bin`（严禁与 `ARGB V3.1` `X9MPS007` 混刷）。
  * 移除 `0x000306F2 (0x3D)` 并锁定 `MPDT`、更新 `FIT[1..3]`；注入 `A134C001 v5.6`（`Mgd304A134D`）、`PpmInitialize` 3 点补丁（`7 B`）与 `A134S3Pei v5.6`；保留原厂原生 ReBAR `PciBus`（`69,376 B`）与原厂 `800×600` Mode 0；解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`（`Form 0x0081` 原厂已开放）；四重默认同步；`SimSun 16px` `916` 字形 `0` 缺字（含 `[Above 4G Decoding]` 防乱码警示）；`UEFIExtract` `0` 告警；`AMITSE` 顶底栏 + `SnowModBrandDxe`（`SnowMod-MGD304-v5.6`）+ `SnowModGopLogoDxe`。
* **同源去重核验（0 字节非 NVRAM 差异，不重复建板）**：
  * **`科脑X99E V1.3 DDR3版本原BIOS.rom`**（`MD5=619ac038d2e025a68118b42925ef9525`）与 [`Koenao-X99E3-V1.4`](Koenao-X99E3-V1.4/README.md) 除运行态 NVRAM 外全片 `0 B` 差异（`StdDefaults` `6,400 B` 完全一致），已补注通用。
  * **`X99H671 DDR3 h81芯片组双通道4插槽原bios.rom`**（`MD5=7dc8ae36b8d6f56185307cc2f7d01fcd`）与 [`TG-X99G581`](TG-X99G581/README.md) 除运行态 NVRAM 外全片 `0 B` 差异（`StdDefaults` `6,400 B` 完全一致），已补注通用。

### ✅ 社区实测同步：科脑 `ZX-D3M V1.2` 晋级实测、`V1.2 / V1.21` 8M 通刷与黑金刚 `X99Ultra-D3` 跨刷修复

* **[科脑 ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README.md)**（`$FID = 99D3M005`）：晋级 `✅ 社区已实测`——B 站用户 **风挽寄遥舟** 实机测试反馈：
  * **同系通刷**：科脑 `ZX-D3M V1.2`（`99D3M005`）与 [科脑 ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README.md)（`99D3M006`）的 8 MB BIOS 区可通刷且功能均正常（`V1.21` 底包版本较新）。
  * **跨刷修复**：该主板存在的 **`SYSFAN` 无法调速**与 **`EFI Shell` 缺失**问题，实测可通过跨刷 [黑金刚 KINGBOX X99Ultra-D3](Kingbox-X99-Ultra-D3/README.md)（`$FID = X9UD3001`，仅刷 8 MB BIOS 区）解决。
  * **风险提示**：跨版/跨牌刷写前仍建议优先核对原板 `$FID`、务必先备份原机 BIOS、仅刷写 8 MB `-bios` 区并备好编程器（不同生产批次可能存在差异）。
* 本次仅更新验证状态与社区实测记录，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

---

## 2026-12-29

### ➕ 新增 `PASN GAMER I9T V1.3 GUI`（`X99104`）适配（全仓扩至 111 款 / 17 品牌，基于 `v5.6` 驱动栈）

* **[PASN X99-I9T V1.3（GUI 图形界面）](PASN-X99-I9T-V1.3-GUI/README.md)**（`$FID = X99104`，单路 DDR4，MSI Click BIOS II GUI 基底，非 C612 桌面 8 系南桥 / `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D783`，`NCT6792D`，`2018-10-11`，`⚠️ 未实机测试`；与普通传统界面版 `X9I9T006` 为**同一主板的两种界面固件**，切换后请断电清 CMOS）：
  * 基于 `bak/PASNX99I9T_V1.3_GUI.rom` 制作，产出 `I9TGUIZH.ROM` / `I9TGUIZH_8M.bin`（甜点预设版）与 `I9TGUIZH_DEF.ROM` / `I9TGUIZH_DEF_8M.bin`（原版默认版）。
  * 移除 `0x306F2:0x3B`（前移 `0x406F0:0x14`，保留 `0x306F1`/`0x406F0`/`0x406F1:0x0B000025`、`MPDT @ 0xF2D200`，清理 `FIT @ 0xDF0000` 内 `FIT[5] @ 0xDF0050`）；注入 `A134C001 v5.6`（`I9tA134Dig`）与 `A134S3Pei v5.6`（`base=0xFFF2D268`）；应用 `PpmInitialize` (`15,168 B`) 3 点防覆写补丁并修复全部 FFS 数据校验和；保留原厂 `PciBus`（MSI `Setup=0x3B6` 无原生 ReBAR）并注入 `ReBarDxe` (`A8EE1777`) 附带 `ReBarState.exe`；在 `Platform` `Form 0x0004` 插入 `Form 0x0081`（`QID=0x3852`，`$SPF` 平移 `2,104` 条指针、`IfrInfo 206968 -> 206983`、`PageParentID 0x71 -> 0xE1`）并解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`；重建纯净 `FV[0]` 并擦除 `FV[1]`，完成四重默认同步；双语 `SimSun 16px`（`966` 字形 / `0` 缺字 / `UEFIExtract` `0` 告警）；`AMITSE` 顶底栏 + `SnowModBrandDxe`（`SnowMod-I9TGUI-v5.6`），保留原厂 `OemLogo`/`MyOemLogo1`/JPEG `Logo.bmp`。

### ➕ 新增 `PASN I9T V1.3`（`X9I9T006`）适配 + 华南 `X99-T8 V7.0` 替换官方干净底包重建（全仓扩至 110 款 / 17 品牌，基于 `v5.6` 驱动栈）

* **[PASN I9T V1.3](PASN-X99-I9T-V1.3/README.md)**（`$FID = X9I9T006`，单路，桌面 8 系南桥 / `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D783`，PEI `NCT6792D` / 原厂监控页标签 `NCT5532D`，`2018-01-26`，`⚠️ 未实机测试`）：
  * 基于 `bak/PASN_I9T_V1.3.rom` 制作，产出 `I9TV13ZH.ROM` / `I9TV13ZH_8M.bin`（甜点预设版）与 `I9TV13ZH_DEF.ROM` / `I9TV13ZH_DEF_8M.bin`（原版默认版）。
  * 移除 `0x306F2:0x3B`（保留 `0x306F1`/`0x406F0`/`0x406F1:0x0B000025`、`MPDT` 与 `FIT @ 0xFFD90000`）；注入 `A134C001 v5.6`（`PasnI9tA134Dig`）与 `A134S3Pei v5.6`；应用 `PpmInitialize` (`15,168 B`) 3 点防覆写补丁；因原厂 `PciBus` 使用 `Setup=0x12F` 及 `disp32` `0x80–0x98` 偏移，逐字节保留原厂 `PciBus` 并注入 `ReBarDxe` (`A8EE1777`) 附带 `ReBarState.exe`；扩容 `Platform.efi` `.rsrc +0x20` 并插入 `Form 0x0081` 内存时序入口（`QID=0x2852`，`$SPF` 平移 `2,111` 处指针、`IfrInfo 206930 -> 206945`、`PageParentID 0x37 -> 0xA7`），同步解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)`；四重默认同步；双语 `SimSun 16px`（`917` 字形 / `0` 缺字）；`SnowModBrandDxe`（`SnowMod-I9TV13-v5.6`）+ `SnowModGopLogoDxe`（`5A90D302`）。
* **[华南金牌 X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README.md)**（`$FID = HN368206`，DDR3，`2026-09-11` / `2026-09-14` 官方默认包，`⚠️ 未实机测试`）：
  * 将旧版第三方脏备份 `bak/T8V70stock.rom` 替换为华南官方干净出厂默认底包 `bak/99t8v70.bin`（`MD5 = 4CBDB60DCBAF08FF236584AD9F7DAE5A`），精准移除 `0x306F2:0x3D` 并同步 `FIT` 与 `MPDT`，基于 `v5.6` 重建全部 8 个变体（`T8V70ZH*` `918` 字形 + 纯英文 `T8V70EN*`，保留原厂原生 ReBAR，新增 `SnowModGopLogoDxe` 与 `Pkg C-State = C0/C1`）。

### ➕ 新增科脑 `ZX-X99D4M4 V1.11`（`X99M4003`）适配（全仓扩至 109 款 / 16 品牌，基于 `v5.6` 驱动栈）

* **[科脑 KOENAO ZX-X99D4M4 V1.11](Koenao-ZX-X99D4M4-V1.11/README.md)**（`$FID = X99M4003`，DDR4，桌面 8 系南桥 / `ME 9.1.37.1002`，`PCHSTRP0 = 0x0020D783`，`NCT5532D`，`2023-09-05`，`⚠️ 未实机测试`）：
  * 基于实机编程器备份 `bak/ZX-X99D4M4-V1.11-X99M4003.bin` 制作，产出 `D4M411ZH.ROM` / `D4M411ZH_8M.bin`（甜点预设版）与 `D4M411ZH_DEF.ROM` / `D4M411ZH_DEF_8M.bin`（原版默认版）。
  * 移除 `0x306F2:0x43`（保留 `0x306F0`/`0x306F1`/`0x406F0`/`0x406F1:0xB000036`、`MPDT` 与 `FIT @ 0xFFD90000`，修正 `17088572` FFS 头校验）；注入 committed `HEAD` `A134C001 v5.6`（`D4m411A134D`）与 `A134S3Pei v5.6`；**逐字节保留原厂 `PpmInitialize`（`3FFCAE95`）防 D4M4 重启循环**与原厂原生 ReBAR 双开关 `PciBus`；解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3 (PP0)` 并在 `Form 0x0004` 插入 `Form 0x0081` 内存时序入口（`QID=0x2852`，`$SPF` 平移 `2,111` 处指针、`IfrInfo 206978 -> 206993`、`PageParentID 0x1C -> 0x8C`）；四重默认同步（含活跃 `FV[1]` `attr=0x88` 尾节点对齐与 `$SPF CSM 0x272F = 0/0/0`）；双语 `SimSun 16px`（`896` 字形 / `0` 缺字，含 Above 4G 防乱码警示）；`SnowModBrandDxe`（`SnowMod-D4M411-v5.6`）+ `SnowModGopLogoDxe`（`5A90D302`）。
  * **防混刷警示**：严禁与 `V1.13` 批次 [`Koenao-X99D4M4`](Koenao-X99D4M4/README.md)（`$FID = X99M4004`，`2023-10-30`）或其他型号混刷（已双向更新 `danger_version_regex` 与 README）。

---

## 2026-12-28

### ➕ 新增华南 `X99-QD3`、超微 `X10DRi`（Discussion #80）、巨械师 `X99-V9S`（`MV872000`）适配（全仓扩至 108 款 / 16 品牌，新板基于 `v5.6` 驱动栈）

> **驱动版本说明**：当前仓库 `HEAD` 的 `common/src/`（`A134C001` / `A134S3Pei` / `X99MpAll` / `SnowModGopLogoDxe`）已处于 `v5.6`（RC3，含 `SnowPerf.h` / `SmPerfSnap` 及 `SnowModGopLogoDxe` 同句柄 EDID 修复，默认 Mode 0 与满血动态鸡血一致），三款新板直接基于当前 `HEAD` 编译并如实标记 **`-v5.6`**（`12/28/2026`），默认甜点参数仍与 `v5.5` 基线一致（`Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Ovrd=1` / `Auto 1.2x/1.4x TDP` / `Tau=56s`、`Pkg C-State=C0/C1`、`CSM=0`、`Above 4G=1`、`OpROM=UEFI`）。三款当前均为 **`⚠️ 未实机测试`**。

* **[华南金牌 X99-QD3 V1.0](Huananzhi-X99-QD3/README.md)**（`$FID = H81X9903`，DDR3，桌面 8 系南桥 / `ME 9.1.30.1008`，`PCHSTRP0 = 0x0020D7A2`，`2023-06-16`）：
  * 产出 `QD3ZH.ROM` / `QD3ZH_8M.bin`（甜点预设版）与 `QD3ZH_DEF.ROM` / `QD3ZH_DEF_8M.bin`（原版默认版）。
  * 移除 `0x306F2:0x3D`（保留 `0x306F1`/`0x406F0`/`0x406F1:0xB000038`、`MPDT` 与 `FIT @ 0xFFD90000`）；注入 `A134C001 v5.6`（`Qd3A134Dig`）与 `A134S3Pei v5.6`；**保留原厂未改动 `PpmInitialize`（`15,040 B`）防 `12x` 锁频**；移植 `QD4-V1.0` 原生 ReBAR `PciBus`；解锁 `Platform` 隐藏菜单（含 `0x03A3` 电流墙）；四重默认同步（含 `UINT16` `ACPI Sleep State=2`）；双语 `SimSun 16px`（`908` 字形 / `0` 缺字）；`SnowModBrandDxe` + `SnowModGopLogoDxe`。
  * **防混刷警示**：与华南 `X99-QD4 V1.0/V3.0`（DDR4）共享 `$FID = H81X9903`，**严禁跨内存类型混刷**（已双向更新 `shared_fid_siblings`、`danger_product_regex` 与 README）。
* **[超微 Supermicro X10DRi](Supermicro-X10DRi/README.md)**（[Discussion #80](https://github.com/snow930/SnowMod-X99BIOS/discussions/80)，`$FID = 00728007`，双路 DDR4，真 C612 / `SPS 3.1.3.72`，官方 `3.4a` `X10DRI1.816`）：
  * **仅限编程器整片 16 MB 刷写**（不提供 `_8M.bin` 与 Windows `fptw64` 脚本）：产出 `X10DRIZH.ROM`（甜点预设版）与 `X10DRIZH_DEF.ROM`（原版默认版），配套 `ReBarState.exe`。未采用 Discussion #80 附带的第三方修改 dump（含联想/英业达标贴与旧版注入驱动），改用官方干净 `3.4a` 底包重构。
  * 移除 `0x306F2:0x46`（保留 `0x406F1:0xB00003E` 等 4 份微码、`MPDT` 与 `FIT @ 0xFFDD0000`）；注入 `A134C001 v5.6`（`SmX10A134Dig`）+ **`SmX10MpAll v5.6`** 双路伴随驱动 + 3 点特征签名补丁 `PpmInitialize`（`0x1FAC`/`0x300F`/`0x32DE`，`audit_convergence` 分类 `other`）+ `A134S3Pei v5.6`；保留原厂 `PciBus` 并注入 `ReBarDxe`；清零 `AMITSE` `0x1CE0..0x1CFF` 解除 `gPagesToRemove` 隐藏以显示顶栏 **`IntelRCSetup`** 标签页，解锁 `Setup`/`Platform` 隐藏高级菜单（含 `ACPI`/`SMART`/`PCI 子系统`/`OC Feature`/`Mem`/`XE`/`PP0 0x03A3`）；保留原厂 `7BB28B99` 开机 Logo 以保障 BMC/iKVM 兼容；`SimSun 16px`（`934` 字形 / `0` 缺字）；`AMITSE` 版权栏通过 `.rsrc` 词条汉化更新，三层默认同步（注意 `OC Lock @ 0x13DC` 极性为 `1=Disable`）。
* **[巨械师 X99-V9S（`MV872000`）](Juxieshi-X99-V9S-MV872000/README.md)**（`$FID = MV872000`，DDR4，`2026-07-08`，桌面 8 系南桥 / `ME 9.1.40.1000`，`PCHSTRP0 = 0x0020D483`，`NCT6796D`）：
  * 产出 `V9SMVZH.ROM` / `V9SMVZH_8M.bin`（甜点预设版）与 `V9SMVZH_DEF.ROM` / `V9SMVZH_DEF_8M.bin`（原版默认版）。
  * 移除 `0x306F2:0x43`（保留 `0x406F1:0xB000036` 等 4 份微码、`MPDT` 与 `FIT @ 0xFFD90000`）；注入 `A134C001 v5.6`（`V9sMvA134Dig`）+ 3 点特征签名补丁 `PpmInitialize`（`sigB`）+ `A134S3Pei v5.6`；保留原厂原生 ReBAR 双开关 `PciBus`；解锁 `Platform` 隐藏菜单（含 `0x03A3` 电流墙）；四重默认同步（含 `UINT16` `ACPI Sleep State=2`）；双语 `SimSun 16px`（`910` 字形 / `0` 缺字）；`SnowModBrandDxe` + `SnowModGopLogoDxe`。
  * **防混刷警示**：与仓库既有 [`Juxieshi-X99-V9S`](Juxieshi-X99-V9S/README.md)（`$FID = G796K010`，`2025-09-05`）为不同批次与 SIO，**严禁互刷**（已双向更新 `danger_version_regex` 与 README）。

### ✅ 社区实测同步：华南 `X99-F8 V5.0`（Issue #78）& 全仓 `X_DOS.bat` 防呆修复

* **[华南金牌 X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**（`$FID=G3X99916`）：晋级 `✅ 社区已实测`——`@kimouser64` 在 [Issue #78](https://github.com/snow930/SnowMod-X99BIOS/issues/78) 反馈拆芯片使用编程器烧录 16M 镜像后已正常开机进系统。
* **DOS 刷写脚本防呆修复**：针对 Issue #78 中 DOS 手动刷 8M 变砖 `FF` 循环重启的排查结果，清理全仓 **95 份 `X_DOS.bat`** 在 16M 读取失败回退分支中残留的旧版 `*_BIOS_ONLY.bat` 提示，并补上 `fpt -f <8M_FILE>.bin -bios` 明确防砖警告（漏加 `-bios` 会从 `0x0` 覆写 IFD/ME）。
* 本次仅更新验证状态与 DOS 脚本提示，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### ✅ 社区实测同步：科脑 `ZX-X99D3M V1.21`（Discussion #79）

* **[科脑 ZX-X99D3M V1.21](Koenao-ZX-X99D3M-V1.21/README.md)**（`$FID=99D3M006`）：晋级 `✅ 社区已实测`——`@TigerShota` 在 [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) 提交实测反馈（`E5-2698B v3` + 32 GB DDR3 8G×4 + `HD 6850 2G`），刷入 `_DEF` 版 `D3M121ZH_DEF_8M.bin` 后正常点亮，中文 BIOS 菜单、`SmOcSnap` 运行态检测及 10 核满载全核鸡血 `3.39–3.40 GHz` 均正常。
* 本次仅更新验证状态与实测记录，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### ➕ 新增科脑 `ZX-X99D3M V1.21`（`$FID=99D3M006` · 8 MB 纯 BIOS 底包 · Discussion #79，全仓扩至 105 款）

* 新增 [`Koenao-ZX-X99D3M-V1.21/`](Koenao-ZX-X99D3M-V1.21/README.md)（`D3M121ZH_8M.bin` / `D3M121ZH_DEF_8M.bin`），基于 `@TigerShota` 在 [Discussion #79](https://github.com/snow930/SnowMod-X99BIOS/discussions/79) 提供的 8 MB 纯 BIOS Region 底包（`2024-03-05`，`NCT5532D`，`ALC892`），严格仅提供 8 MB 镜像与 `-bios` 脚本，严禁与 `ZX-D3M V1.2 (99D3M005)` 或鹰捷 `ZX-X99D3M V2.1 (9D3MR202)` 混刷。
* 完整集成 **SnowMod v5.5**（移除 `0x306F2:0x43`、保留 E5 v4 `0x406F1:0x0B000036`、`MPDT` 与 `FIT`、`A134C001` v5.5、`A134S3Pei` v5.5、`PpmInitialize` 三点防覆写、原厂原生 ReBAR `PciBus` 零改动、`0x03F0`/`0x007D`/`0x007E`/`0x0381`/`0x03A3` 解锁、`Form 0x0081` 入口及 `$SPF` 同步、`800×600` 显示模式对齐、纯净 `FV[0]` StdDefaults 与四重默认同步、`SimSun 16px` 894 字形 0 缺字、`SnowModBrandDxe` 与 `SnowModGopLogoDxe`）。

### 🔓 全仓 104 块主板统一解锁 BIOS 电流墙菜单（`Form 0x03A3` / `MSR 0x601`）

* **解锁范围**：覆盖全仓 **104 块主板 / 212 个变体 / 412 个镜像文件**（原已解锁 **3 块 / 6 变体**：`Huananzhi-X99-AD4-V2.3`、`Jingyue-X99M-GAMING-D4-ARGB`、`Koenao-X99-EV3-V1.23`；本次新解锁 **101 块 / 206 变体**，含甜点预设版、`_DEF` 版、双路、无 `$SPF` 板及 `ASRock-X99-Extreme3` / `Gigabyte-GA-X99-UD4-V1.0` 两块 14 MB 编程器专用板）。
* **技术实现与安全保护**：
  * 在 `Platform (ABBCE13D)` 的 `Form 0x03A0` 中原地将包裹 `Ref(0x03A3)` 的 `SuppressIf TRUE (0x46 0x02)` 改为 `FALSE (0x47 0x02)`，零偏移位移，`$SPF` 指针、HII 词条、字库、`SnowModBrandDxe` 版本号与 IFD/ME 前缀均保持不变；保留 `Form 0x03A0` 上既有 `GrayOutIf (0x19)`。
  * 新增 [`tools/unlock_pp0_current_limit.py`](tools/unlock_pp0_current_limit.py)（支持 `--dry-run` / `--apply` / `--board`），并针对 `ASRock-X99-Extreme3` `FV @ 0x290000` 尾部裸 `_FIT_` 表（`0xDF0000`）增加**原地空闲区替换 / 等长 `PAD (0xF0)` + 末尾追加**与 `assert_fit_intact()` 强校验，彻底避免重打包位移 FIT。
  * 同步更新 [`tools/sync_readme_checksums.py`](tools/sync_readme_checksums.py)（按 `board.json` 枚举全部 104 块主板，修复此前跳过 `ASRock-X99-Extreme3`）与 [`tools/audit_convergence.py`](tools/audit_convergence.py)（将 `Gigabyte-GA-X99-UD4-V1.0` 并入 14 MB 排除列表）。
* **校验结果**：幂等复检 `0` 待改；全量只读校验 `104 boards, 212 variants, 412 files, 412 FIT pointers, 200 IFD/ME prefixes, 1648 README hashes, 0 errors`；`flash_kit.py --check` `104: 0 changed []`；`test_kits.py` `PASS 104 kits 412 images`；`audit_convergence.py` 102 块标准板 `exit=0`；代表板（含 `ASRX99E3.ROM` / `ASRX99E3_DEF.ROM` / `GAX99UD4.ROM` / `KBUD4ZH_8M.bin` / `TFZH_V30.ROM` / `E097ZH.ROM`）`UEFIExtract` `exit=0, 0 warnings`。
* **菜单路径与安全提示**：`Intel 平台设置 → 高级电源管理配置 → CPU - 高级电源管理调优 → 配置 PP0_CURT_CFG_CTRL_MSR`（开启 `电流配置` 后调节 `电流限制 (TDC)`，步进 `0.125 A`；`A134C001`/`A134S3Pei`/`X99MpAll` v5.5 驱动侧已钳位 `<= 2040` 即 `255 A` 防 POST `92`；拉高电流墙须确保 VRM 散热充足，严禁关闭 `FIVR 故障保护`）。
* **重刷建议**：需要在 BIOS 界面直调电流墙的玩家可按需重刷；已稳定运行且无需调整的用户无需重刷。

---

## 2026-12-27

### 🆕 新增技嘉 `GA-X99-UD4 (rev. 1.0)` 编程器专用定制版（全仓扩至 104 款 / 15 品牌）

* **技嘉 GA-X99-UD4 (rev. 1.0) (`BIOS F22`)**（[说明](Gigabyte-GA-X99-UD4-V1.0/README.md)）：`$FID = 8A07AG07`，**非标准 14 MB BIOS IFD 布局 + DualBIOS**（`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + `BIOS 14 MB`），仅限 SPI 编程器整片 16 MB 刷写（不提供 `_8M.bin` 与 Windows 刷写脚本，严禁 Q-Flash / Efiflash）。保留技嘉原厂 UI/Logo、M.I.T. 超频调压菜单、干净原厂 `PpmInitialize` 与 `PciBus`；移除 `FV[2]` 微码区 `0x000306F2`（保留 E5 v4 `0x0406F1` rev `0xB00001B` 与固定末尾 `MPDT` + `FIT`）；为 `common/src/A134C001.c` 补齐无条件越界保护（含 `ApplySvidConfig`/`ApplyCurrentLimit`/`ApplyXeDomain`）后注入 `A134C001 v5.5`（`IntelSetup = 0x17CD`、`PL1/PL2 = 1.2x/1.4x TDP`、`Tau = 56s`）+ `ReBarDxe`（配套 `ReBarState.exe`）+ `SnowModBrandDxe v5.5`；解锁 `Page Policy (0x7D)` 与 `Memory Training (0x7E)`；产出甜点预设版 `GAX99UD4.ROM`（`FV[0]` / `9221315B` / IFR 三处默认值同步）与原版默认版 `GAX99UD4_DEF.ROM`，`UEFIExtract` 全镜像 0 告警。

### 🆕 新增科脑 `X99-Turbo V1.31` 适配（全仓扩至 103 款 / 14 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **科脑 X99-Turbo V1.31**（[说明](Koenao-X99-Turbo-V1.31/README.md)，[Discussion #74](https://github.com/snow930/SnowMod-X99BIOS/discussions/74)）：`$FID = X99H8816`（2023-02-24），桌面 8 系拆机桥（`PCHSTRP0 = 0x0020D7A2` / `ME 9.1.30.1008`），`IT8772E`，16 MB SPI，`IntelSetup = 0x17A4`，`Setup = 0x5E`。移除底包自带旧版 `Ser8989_DXETurboHack`，以原厂 `9221315B` 重建纯净 `FV[0]` 并擦除脏备份 `FV[1]`；注入 `A134C001 v5.5`（`Tb131A134Dg`）+ `A134S3Pei v5.5`（`@0x699670`）+ `PpmInitialize` 3 点防覆写（`sigB`）；从同 `$FID` 族系 `TG-X99G581` 移植原生 `PciBus` ReBAR 并重定位至 `Setup(0x5E)` 联动 `Above 4G`；修复 `GraphicsConsole` 与 `CsmVideo` `640×480 → 800×600` Mode 0；四重默认存储全同步（`Setup[0x0A]` 保留原厂 `0`）；双语 `SimSun 16px`（895 字形 / 0 缺字）；产出甜点预设版 `TB131ZH` 与原版默认伴随版 `TB131ZH_DEF`。

---

## 2026-12-26

### 🆕 新增华南金牌 `X99-4MF V1.0` 适配（全仓扩至 102 款 / 14 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **华南金牌 X99-4MF V1.0**（[说明](Huananzhi-X99-4MF/README.md)）：`$FID = X94MF005`（2023-11-20），DDR4，桌面 8 系南桥（`PCHSTRP0 = 0x0020D7A2` / `ME 9.1.30.1008`），`NCT5532D`，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x7E`。移除 `FV[2]` 微码区 `0x306F2:0x3D`（保留 `0x306F1`/`0x406F0`/`0x406F1:0xB000038`、`MPDT` 固定于 `0x6AEC30` 与更新 `FIT`）；注入 `A134C001 v5.5`（`X94MFA134Dg`）+ `A134S3Pei v5.5` + `PpmInitialize` 3 点防覆写（`sigA`）；保留原厂原生 `PciBus` ReBAR（`Setup[0x47]` Above 4G / `Setup[0x48]` Re-Size BAR）；解锁 `Form 0x03F0`/`0x007D`/`0x0381`（`0x007E`/`0x0081` 原厂已开放）；四重默认全同步（含 LZMA 封装 `9221315B`、`FE612B72 ($SPF)` 13+7 项基础与 v5.5 10 项、`CSM/ReBAR` 显式 `0x5B` 默认值）；三层品牌印记 + 双语 `SimSun 16px`（925 字形 / 0 缺字）；产出甜点预设版 `X94MFZH` 与原版默认伴随版 `X94MFZH_DEF`。
* **复核 `X9AD3010.bin`**：确认用户提供的 `X9AD3010.bin`（`X99 AD3-V4.5`）与仓库已有 [Huananzhi-X99-AD3-V3.0/bak/X9AD3010.bin](Huananzhi-X99-AD3-V3.0/bak/X9AD3010.bin) 逐字节一致（SHA-256 `a910fe04...`），无需重复建目录。

## 2026-12-24

### ✅ 社区实测同步：精粤 X99 TITANIUM D4 大板 V1.21 / V1.01

* **精粤 X99 TITANIUM D4 大板 V1.21 / V1.01**（[说明](Jingyue-X99-TITANIUM-D4-V1.21/README.md)）：新增 QQ 群友 **亚** 实机打卡——`E5-2696 v4` + 32 GB DDR4（4×8 GB / 2400 MHz）+ `AMD Radeon RX 580 2048SP`（GPT），`SnowMod-TID4-v5.1` 更新成功并正常进系统。
* 本次仅更新验证记录与实测说明，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### 🆕 新增精粤 `X99M-G D3/ARGB V2.2` 适配（全仓扩至 100 款 / 14 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **精粤 X99M-G D3/ARGB V2.2**（[说明](Jingyue-X99M-G-D3-ARGB-V2.2/README.md)）：`$FID = X9MG3006`（2025-10-31，官方压缩包内“原版BIOS”；原厂 SMBIOS 标注 V2.1），DDR3，`NCT5532D`，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x7D`（与 `X99M-G D4/ARGB V2.3` 前 8 MB IFD+ME 同源）。移除 `FV[2]` 微码区 `0x306F2:0x3D`（保留 `0x306F1`/`0x406F0`/`0x406F1`、`MPDT` 锁定原位与更新 `FIT`）；注入 `A134C001 v5.5`（`Mg3v2A134Dig`）+ `PpmInitialize` 3 点防覆写（`sigB`）+ `A134S3Pei v5.5`；保留原厂原生 `PciBus` ReBAR；解锁 `Form 0x03F0` 与 `Form 0x0381`（`Form 0x0081` 原厂已开放）；四重默认同步至 v5.5 甜点基准（`Above 4G=1`, `ReBAR=1`, `CSM=0`, `OpROM=UEFI`, `Pkg C-State=C0/C1`, `CPU C6=0`, `PCH DMI ASPM=0`, `PL1 Ovrd=1`, `Auto`, `Tau=56s`, `Core=30mV[-]`, `CLR=20mV[-]`, `SA=0mV[-]`）；三层品牌印记 + 双语 `SimSun 16px`（895 字形 / 0 缺字）；产出甜点预设版 `MG3V2ZH` 与原版默认伴随版 `MG3V2ZH_DEF`。

### 🆕 新增精粤 `X99 GAMING8 D3` 适配（全仓扩至 99 款 / 14 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **精粤 X99 GAMING8 D3**（[说明](Jingyue-X99-GAMING8-D3/README.md)）：`$FID = KLX99107`（2019-08-28），DDR3，桌面 8 系南桥（`PCHSTRP0 = 0x0020D783`，`ME 9.1.37.1002`），`NCT5532D`，16 MB SPI，`IntelSetup = 0x17CA`，`Setup = 0x4E`。移除 `FV[3]` 微码区 `0x306F2:0x43`（保留 E5 v4 `0x406F1:0xB000036` 与固定末尾 `MPDT` + 清空 `FIT[5]`）；注入 `A134C001 v5.5`（`Gm8d3A134Dg`）+ `PpmInitialize` 3 点防覆写补丁（`sigB`）；同源移植 `KLX99109` 原生 `PciBus` ReBAR 并重定位至 `Setup=0x4E` / `Above 4G=0x17`；解锁隐藏菜单并扩容 `.rsrc` 插入 `Form 0x0081` 同步 `$SPF`（2,111 条 `ControlPtr`、`IfrInfo` `206992→207007`）；四重默认与活跃 `FV[1]` NVRAM 尾节点全对齐；三层品牌印记 + 双语 `SimSun 16px`（903 字模 / `0` 缺字）；产出甜点预设版 `GM8D3ZH` 与原版默认伴随版 `GM8D3ZH_DEF`。

### 🆕 新增华南金牌 `X99-QD4 V3.0` 适配 & 重命名原 V1.0 目录（全仓扩至 98 款 / 13 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **华南金牌 X99-QD4 V3.0**（[说明](Huananzhi-X99-QD4-V3.0/README.md)）：官方 `X99-QD4 V0.1 693H 24-03-09 出厂BIOS`（`bak/QD4V01.bin`，`$FID = H81X9903`，DDR4，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x53`）。逐字节比对确认与 V1.0 共享 `$FID` 且前 8 MB（IFD+ME）、NVRAM、FIT、微码与 264/266 个功能模块一致，仅 `$SGN$`（`03/09/2024 Ver: X99-QD4 693H`）与静态 SMBIOS（`V0.1 693H`）不同；完整保留原厂 IFD/ME、`$SGN$`、SMBIOS 与原厂 `PpmInitialize`（规避锁频），注入 V3.0 专属 `SnowModBrandDxe v5.5`、`A134C001 v5.5`、`A134S3Pei v5.5`、`SnowModGopLogoDxe` 与同源原生 ReBAR `PciBus`，双语 `SimSun 16px` 0 缺字，产出甜点预设版与 `_DEF` 伴随版（`UEFIExtract` 0 告警）。
* **目录规范化重命名**：原 `Huananzhi-X99-QD4` 目录重命名为 `Huananzhi-X99-QD4-V1.0`（[说明](Huananzhi-X99-QD4-V1.0/README.md)），保留原有镜像名（`QD4ZH*.ROM`/`_8M.bin`）与 Release Tag（`X99-QD4-V1.0`）向后兼容，同步更新 `common/boards.json`、`shared_fid_groups["H81X9903"]`、CI 工作流与全仓文档引用。

### 🆕 新增华擎 `X99 Extreme3` 编程器专用定制版（全仓扩至 98 款 / 14 品牌）

* **华擎 X99 Extreme3 (`BIOS 3.70`)**（[说明](ASRock-X99-Extreme3/README.md)，Discussion #72 `@ouioouiouio`）：`$FID = A1219`，**非标准 14 MB BIOS IFD 布局**（`Desc 4 KB` + `GbE 8 KB` + `ME 2,036 KB` + `BIOS 14 MB`），仅限 SPI 编程器整片 16 MB 刷写（不提供 `_8M.bin` 与 Windows 刷写脚本，严禁 Instant Flash）。保留华擎原厂 UI/Logo 与 `PciBus`，移除 `FV[2]` 微码区 `0x000306F2`（保留 E5 v4 `0x0406F1` rev `0xB00002A` 与固定末尾 `MPDT` + `FIT`），注入 `A134C001 v5.5`（`IntelSetup = 0x17C7`）+ 华擎专属 3 点 `PpmInitialize` 防覆写补丁（`0x2330/0x336B/0x363A`）+ `ReBarDxe`（配套 `ReBarState.exe`）+ `SnowModBrandDxe v5.5`（`FV[2]` 0 空闲故未注入 `A134S3Pei`）；产出甜点预设版 `ASRX99E3.ROM` 与原版默认版 `ASRX99E3_DEF.ROM`，`UEFIExtract` 全镜像 0 告警。

## 2026-12-23

### 🆕 新增科脑 `ZX-DU99D4 V1.41` 双路大板（全仓扩至 97 款 / 13 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **科脑 ZX-DU99D4 V1.41**（[说明](Koenao-ZX-DU99D4-V1.41/README.md)）：CH341 实机 16 MB 完整备份底包（`(09/11/2024)ZX-DU99D4 V1.4`，`$FID = DU994400`），双路 DDR4，正统 C612 / `SPS 3.1.3.38`，`IntelSetup = 0x17C5`，`Setup = 0x4E`，无 `$SPF`。原厂 `PciBus` 原生内置 ReBAR（`Setup[0x15]/[0x16]`，原样保留）；移除 `FV[3]` 微码区 `0x306F2` 并保留 E5 v4 `0x406F1`（`0xB00002E`）与固定末尾 `MPDT` + `FIT`；注入 `A134C001 v5.5` + 双路 `Du99MpAll v5` + `A134S3Pei v5.5` + `PpmInitialize` `sigB` 3 点补丁 + `SnowModBrandDxe v5.5` + `SnowModGopLogoDxe`（`AMITSE` `.rsrc` 横幅保持原样）；双语汉化 **`900` 字形 / `0` 缺字**，产出甜点预设版与 `_DEF` 原版默认伴随版（`UEFIExtract` 0 告警）。

### 🔧 修复昂迅 `X99-P3 V5.23` DDR3 防呆 + 新增 `X99-P3 V1.6` & `V9.01`（全仓扩至 96 款 / 13 品牌）

* **修复 `Angxun-X99-P3-V5.23` 防呆误标**（[说明](Angxun-X99-P3-V5.23/README.md)）：将 `common/boards.json` 与 `FLASH_WINDOWS_AXP3_BIOS_ONLY.bat` 中漏改的 `expected_memory` 由 `DDR4` 修正为 `DDR3`，并补齐跨南桥版本防呆正则（拦截 `V1.x`/`V9.x`/`P32`/`P33`/`P3X`）。
* **昂迅 X99-P3 V1.6**（[说明](Angxun-X99-P3-V1.6/README.md)）：官方 `X99-P3V1.6_010_2026-3-11.rar`，`$FID = X99P3010`，DDR3，桌面 8 系南桥 / `ME 9.1`，`NCT5532D`，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x7E`。保留原厂原生 ReBAR，注入 `A134C001 v5.5` + `A134S3Pei v5.5` + `PpmInitialize` 3 点补丁 + `SnowModBrandDxe v5.5` + 静态 Logo，`899` 字形 / `0` 缺字；严禁与 `V5.23`/`V9.01` 混刷。
* **昂迅 X99-P3 V9.01**（[说明](Angxun-X99-P3-V9.01/README.md)）：官方 `X99-P3V9.01_002_2025-11-19.rar`，`$FID = X99P3002`，DDR3，桌面 8 系南桥 / `ME 9.1`，`NCT5532D`，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x7D`。保留原厂原生 ReBAR，注入 `A134C001 v5.5` + `A134S3Pei v5.5` + `PpmInitialize` 3 点补丁 + `SnowModBrandDxe v5.5` + 静态 Logo，`896` 字形 / `0` 缺字，`UEFIExtract` 全镜像 `0` 告警；严禁与 `V5.23`/`V1.6` 混刷。

### 🆕 新增 3 款主板适配（全仓扩至 94 款 / 13 品牌，统一 `SnowMod-X99BIOS v5.5`）

* **TG-X99G581**（[说明](TG-X99G581/README.md)，Discussion #71 `@cqwoo`）：`$FID = X99H8816`，`H6.1`（`2022-11-02`），`ME 9.1.30.1008`，16 MB SPI，`IntelSetup = 0x17A4`，`Setup = 0x6C`。移植精粤 `X99M-H D3` 原生 ReBAR `PciBus`（复用 `Above 4G`），启用 `Quiet Boot`，`905` 字形 / `0` 缺字；与精粤 `X99M-H D3` / `TITANIUM D3/D4 V1.21` 共享 `$FID`，严禁跨刷。
* **昂迅 X99-QD3 V2.0**（[说明](Angxun-X99-QD3-V2.0/README.md)，B 站 `AngelDiDi777`）：官方 `X99-QD3-V2.0_003_2026-10-13`，`$FID = X9QD3003`，DDR3，正统 C612 / `SPS 3.1.3.72`，`NCT5532D`，16 MB SPI，`IntelSetup = 0x17EC`，`Setup = 0x7E`。保留原厂原生 ReBAR（`Setup[0x48]/[0x49]`），`924` 字形 / `0` 缺字；严禁与 `X99-QD4` 等版本混刷。
* **EVGA X99 FTW K (`151-BE-E097`)**（[说明](EVGA-X99-FTW-K/README.md)，B 站 `不要踩井盖儿`）：官方 `E097_flashtool_208.zip`（BIOS `2.08`，`2019-06-28`），`$FID = 1ASUX208`，DDR4，`ME 9.1.35.1006`，16 MB SPI，`IntelSetup = 0x17CB`，`Setup = 0x27A`，无 `$SPF`。应用 EVGA 定制 3 点 `PpmInitialize` 防覆写补丁（`0x20DC/0x337F/0x364E`），安全保留原厂 `PciBus`（`disp32 [rsi+0x1E0]`），注入 `SnowModBrandDxe v5.5` + `SnowModGopLogoDxe`（`AMITSE` 横幅位于 `.rsrc` 内保持不动），`935` 字形 / `0` 缺字；严禁与 `151-HE-E997` 等其他 EVGA 型号混刷。
* 三款均产出甜点预设版 + `_DEF` 原版默认伴随版（共 6 份 16 MB `.ROM` + 6 份 `_8M.bin`），全部通过 `UEFIExtract` 0 告警、`x99_rom_inspect.py verify` 7/7 `[PASS]`、`x99_bios_localize.py verify` 全项 `[PASS]` 及 `dsh --readonly` 独立复核。

### ✅ 社区实测同步（B 站评论区）：新增 5 条实机打卡（4 款主板）

* **精粤 X99M-G D4/ARGB V2.3**（[说明](Jingyue-X99M-G-D4-ARGB-V2.3/README.md)）：新增 2 条实机打卡——B 站网友 [你们觉得我应该叫啥](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327751585952) 12-22 07:39 反馈「昨天刷了成功点亮」（此前反馈没找到超频总开关）；[三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324009467185) 12-23 16:44 反馈「可以，现在一切正常，功耗正常显示」。
* **昂迅 X99-XD3**（[说明](Angxun-X99-XD3/README.md)）：B 站网友 [诗歌诗歌剧](https://www.bilibili.com/video/BV1mQCqz5ExC#reply327815908016) 12-22 21:35 反馈「昂讯xd3已成功」；23:59 后续追问电压偏高与 AVX2 掉频问题。
* **华南金牌 X99-TF V3.0**（[说明](Huananzhi-X99-TF-V3.0/README.md)）：B 站网友 [脑容量](https://www.bilibili.com/video/BV1bi1RzKEr2#reply327849167456) 12-23 09:06 反馈「2696v4 调整后 可以了，睿频正常了」。
* **科脑 / 巨械师 X99Z V102**（[说明](Koenao-X99Z-V102/README.md)）：B 站网友 [黑夜和远方](https://www.bilibili.com/video/BV1mQCqz5ExC#reply324021472001) 12-23 19:02 反馈「已刷上可用」，并问「刷了之后没有关核心的功能了么，找了半天没找到」。
* 本次仅更新验证状态与实测说明，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

---

### 🚀 全仓 91 块主板统一升级至 `SnowMod-X99BIOS v5.5`

* **升级范围**：全仓 **91 块主板**（共 **186 份 `_8M.bin`，其中 178 份配对 16 MB `.ROM`**，4 块纯 8MB BIOS 区域板除外，含甜点预设版与 `_DEF` 伴随版）全部统一升级至 **`SnowMod-X99BIOS v5.5`**（`A134C001 v5.5` + `A134S3Pei v5.5` + 双路 `X99MpAll v5.5` + `SnowModBrandDxe v5.5`，构建日期 `12/23/2026`）。
* **核心引擎改进**：
  * **不锁倍频 XE / 16xx v3 直接接管 `MSR 0x150`**：修复国产非 CRB X99 主板跳过原厂 `OcInit` 导致倍频卡默认、加压不生效的缺陷；`ocBins == 7`（E5-1650/1660/1680 v3、i7-5xxx）时直接编程 `MaxOcRatio`、固定电压 Override 与 `[+]`/`[-]` 偏移，统一 `0x50`/80x 边界；`核心最大超频倍频 = 0` 时保留原厂/分核 `XE 倍频限制`（配套说明见 [E5_16XX_V3_OC_GUIDE.md](docs/E5_16XX_V3_OC_GUIDE.md)）。
  * **`MSR 0x601` 电流上限钳位保护与双路镜像**：增加 `<= 2040`（`255 A`）钳位（避免填入 `2048` 溢出卡 POST `92`），并在双路 `X99MpAll v5.5` 中镜像同步至 Socket 1。
  * **新增 `SmOcSnap` 运行态快照变量**：56 字节 `BS|RT` 快照，配合 Windows 只读检测脚本 `tools/SNOWMOD_OC_CHECK.bat`（已纳入 `build-flash-kits.yml` 打包）一键核对当前超频与降压参数。
* **v5.5 四重默认甜点值同步（仅非 `_DEF` 主镜像；`*_DEF` 保持原厂默认）**：`Package C State = C0/C1 (0)`、`PL1 Ovrd = Enabled (1)`、`PL1/PL2 = Auto (1.2x/1.4x TDP)`、`PL1 Tau = 56s`、`Core -30 mV`、`CLR -20 mV`、`SA 0 mV`。同步修复高紧密度 `FV_MAIN`（如 `T8-V6.0` / `TF-V6.0` / `T8-V7.0` / `TF-V7.0`）的 LZMA `nice_len=273` 与相邻 `FFS_PAD` 合并原地回填。
* **社区实测鸣谢**：[华南金牌 X99-AD4 V2.3](Huananzhi-X99-AD4-V2.3/README.md) 晋级 `✅ 社区已实测`（感谢 QQ 群友 **陈 2698bv3-昂讯xd4**）；同时感谢 QQ 群友 **精粤X99 GAMING D4/ARGB E5 1650V3** 在 [精粤 X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README.md) 上协助完成 `E5-1650 v3` 不锁倍频超频验证。
* **校验结果**：全部 186 份镜像通过 DEPEX、FIT、微码、`$SPF`、NVRAM、DXE、字库（中文变体 0 缺字）、`SmOcSnap`、`A134S3Pei` PE CheckSum 及 v5.5 四重默认校验；`audit_convergence.py` 91/91 块主板 **0 异常**。
* **重刷建议**：使用 E5-16xx v3 / XE 处理器或需要 v5.5 甜点默认与 `SmOcSnap` 快照的玩家**建议重刷**；已稳定运行的 E5-26xx v3 用户按需升级即可。

---

## 2026-12-22

### ✅ 社区实测同步：华南金牌 `Huananzhi-X99-TF-V7.0` 晋级 `社区已实测` & 开机 Logo 专项修复

* **华南金牌 `Huananzhi-X99-TF-V7.0` 实机验证通过**（感谢抡锤者论坛网友 [Pitt](https://lcz.me/topic/3799/16) 在帖子 [分享一个B站挺火的X99-TF 定制BIOS](https://lcz.me/topic/3799/16) 中反馈上机实测，并协助排查验证开机 Logo 显示问题）。
* **开机 Logo 专项修复（提交 `3a126c6`）**：
  * 移除 `Huananzhi-X99-TF-V7.0` 中嵌套的 `05CA020B` 原厂 Logo，避免覆盖或异常显示自定义开机 Logo。
  * 同步排查并替换全仓 **21 块主板**的原厂静态 Logo（新增 `tools/inject_static_logo.py` 工具支持）。
* **是否需要重刷**：本次文档更新仅同步社区实测状态；已刷机用户如仅希望同步最新开机 Logo 显示可按需重刷，其余情况无需重刷。

### ✅ 社区实测同步：火神革命 `HSGM-X99-YF3` 晋级 `社区已实测` & 全仓微码旁路建议调整

* **火神革命 `HSGM-X99-YF3` 实机验证通过**（感谢 QQ 群友 **小手不要抖** 反馈）：
  * 实测 `E5-2696 v3`（12 核 24 线程）不开 Windows 微码旁路直接全核 `3.7 GHz` 稳定鸡血，`1N` 命令时序补丁生效正常。
  * 对比新旧两版 BIOS 实测发现：开启 `WIN10_11_MCUPDATE_TOGGLE.bat` 微码旁路会使内存延迟由约 **`71–71.9 ns`** 升至 **`83 ns`**（增加约 `11–12 ns`）。
* **全仓文档 / 脚本 / 诊断工具建议同步调整**：
  * 统一修改根 `README.md` / `README_EN.md`、全仓主板 `README.md` / `README_EN.md`、全部 91 份 `WIN10_11_MCUPDATE_TOGGLE.bat` 与 `tools/SNOWMOD_DIAG.bat`：**刷入后先用 CPU-Z / HWiNFO 确认鸡血是否已生效；已生效则无需运行微码开关；仅未生效时再运行旁路**。
  * 本次仅更新验证状态、文档与辅助脚本提示，不涉及 BIOS 镜像改动，已刷机用户无需重刷。

### 🔧 全仓隐藏菜单彻底清零（20 块主板解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 与补齐 `0x0081`）+ 7 块主板升级 `SnowMod-X99BIOS v5.4`

* **问题根因**：用户反馈精粤 `X99M-G D4/ARGB V2.3` 的超频等菜单仍被隐藏。全仓扫描 91 块主板全部变体后，共定位 **20 块主板**存在遗留隐藏菜单或缺失入口：
  * **`0x03F0`（超频功能总开关）+ `0x007D`/`0x007E`/`0x0381` 被锁定（3 块）**：`Jingyue-X99M-G-D4-ARGB-V2.3`、`Koenao-X99E3-V1.4`（`U64(1) → U64(0)`）、`Huananzhi-X99-BD4-V1.35`（`TRUE → FALSE`）；
  * **`0x007D`（页面策略）/ `0x007E`（内存训练）/ `0x0381`（XE 倍频限制）被锁定（10 块）**：`Angxun-X99-2D3-V1.0`、`HSGM-X99-CF4`、`HSGM-X99-PF4`、`Huananzhi-X99-TF-V7.0`（LZMA BT4 原地零挪动回填）、`Jingyue-X99-9D3`、`Jingyue-X99-TITANIUM-D3-V1.21`、`Jingyue-X99M-GAMING-D4-ARGB`、`Koenao-X99-KLX99115`（`TRUE → FALSE`）；`HSGM-X99-S680`、`Koenao-X99Z-V102`（`EQUAL(1,1) → EQUAL(0,1)`；注：`Koenao-X99-EV3-V1.23` 实为 `NOT_EQUAL(1,1)` 已解锁）；
  * **`0x007D`/`0x007E`/`0x0381` 被锁定且缺失 `Form 0x0081` 入口（2 块）**：`Huananzhi-X99-CH8-V3.0`、`Jingyue-X99-GAMING9`；
  * **缺失 `Form 0x0081`（内存时序与电压手动调节）`EFI_IFR_REF` 与 `$SPF` 项（4 块）**：`Jingyue-X99I-SERVER`、`Jingyue-X99M-D-D3`、`Juxieshi-X99-MR9D-PLUS-V2.1`、`Koenao-ZX-D3M-V1.2`。
* **同步升级 `SnowMod-X99BIOS v5.4`**：将其中 7 块未升级主板（`Huananzhi-X99-BD4-V1.35`、`HSGM-X99-S680`、`Koenao-X99-EV3-V1.23`、`Jingyue-X99I-SERVER`、`Jingyue-X99M-D-D3`、`Juxieshi-X99-MR9D-PLUS-V2.1`、`Koenao-ZX-D3M-V1.2`）升级至 **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`**（`12/22/2026`），并同步全 20 块主板的 `A134C001 v5.4`、`A134S3Pei v5.4`（及双路 `Angxun-X99-2D3-V1.0` 的 `2D3V10MpAll v5.4`）。
* **校验结果**：40 份 `_8M.bin` 与 40 份 `.ROM`（甜点预设版 + `_DEF` 版）全数通过 `x99_rom_inspect.py verify`、`UEFIExtract_win64.exe`（0 告警）、`$SPF` 完整性、DXE 审计、汉化字库与 `outer DXE_DEPEX` 校验；全仓 91 块主板复扫确认 **0 锁定、0 缺失**。

### ⚡ 华南金牌 `X99-TF V3.0` 升级至 `SnowMod-X99BIOS v5.4` 并统一命名（原 `V3R`）

* **升级与命名统一**：将本机实机基线主板统一由 `Huananzhi-X99-TF-V3.0-ReBAR-Native`（`V3R`）重命名为 **`Huananzhi-X99-TF-V3.0`**（镜像 `TFZH_V30.ROM` / `TFZH_V30_8M.bin` / `TFZH_V30_DEF.ROM` / `TFZH_V30_DEF_8M.bin`，刷写脚本 `FLASH_WINDOWS_V30_*.bat`，Release Tag `X99-TF-V3.0`，诊断变量 `TFV30A134Dg`），并同步升级至 **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`**（`SnowMod-TF-V30-v5.4`，`12/22/2026`）。
* **核心特性**：自动识别不锁倍频 XE / 16xx v3 CPU（`ocBins == 7`）放行 `0x1AD..0x1AF` 与 `OC_LOCK`、支持 `MSR 0x601` PP0 电流限制直控、解除 `-110 mV` 人为负压上限（保留 OC Mailbox 11 位防溢出保护 `<= 1000 mV`）；完整保留原生 ReBAR `PciBus` 与 `V3.0` 硬件底座。
* **校验结果**：两套 `.ROM` 均通过 `x99_rom_inspect.py verify`（`$FID=G3X99916`、`FIT ok`、`MPDT=True`）、`x99_bios_localize.py verify`（`965` 字形、`0` 缺字）、`outer DXE_DEPEX` 保留性、XIP 基址（`0xFFE93768`）及 PE CheckSum 校验。

### ⚡ 7 块 `FormId: 0x3F0` 已解锁主板统一升级至 `SnowMod-X99BIOS v5.4`

* **升级范围**：在上一批 11 块 `FormId: 0x3F0` 解锁主板中，`MGD4A`、`HSGM-X99-CF4`、`HSGM-X99-PF4`、`Koenao-X99-KLX99115` 已为 `v5.4`；本次将剩余 **7 块 `v5.1` 主板**（共 **14 份 `.ROM` + 14 份 `_8M.bin`**）全部统一升级至 **`A134C001 v5.4` + `A134S3Pei v5.4` + `SnowModBrandDxe v5.4`**（`12/22/2026`）：`Angxun-X99-2D3-V1.0`、`Huananzhi-X99-CH8-V3.0`、`Huananzhi-X99-TF-V7.0`、`Jingyue-X99-9D3`、`Jingyue-X99-GAMING9`、`Jingyue-X99-TITANIUM-D3-V1.21`、`Koenao-X99Z-V102`。
* **核心特性**：自动识别不锁倍频 XE / 16xx v3 CPU（`ocBins == 7`）放行 `0x1AD..0x1AF` 与 `OC_LOCK`、支持 `MSR 0x601` PP0 电流限制直控、解除 `-110 mV` 人为负压上限（保留 OC Mailbox 11 位防溢出保护 `<= 1000 mV`）；同时完整保留 `FormId: 0x3F0` 解锁状态。
* **校验结果**：14/14 份 `.ROM` 均通过 `x99_rom_inspect.py verify`、`x99_bios_localize.py verify`、`outer DXE_DEPEX` 保留性及 PE CheckSum 校验，并同步对齐 `HSGM-X99-CF4` 在 `common/boards.json` 的 `v5.4` 标签。

### 🔧 修复 11 块主板 BIOS 隐藏「超频功能总开关」菜单（`FormId: 0x3F0` 解锁）+ `MGD4A` 升级 `v5.4`

* **问题根因**：有玩家反馈精粤 `X99M GAMING D4/ARGB`（`SnowMod-MGD4A-v5.1`）在 BIOS `Intel 平台设置` 中找不到超频入口。检查 `ABBCE13D`（Platform Setup）IFR 确认，`FormId: 0x1` 中的「超频功能总开关」（`OverClocking Feature`，`FormId: 0x3F0`）外层仍保留原厂隐藏条件 `SuppressIf EqIdVal val=0x0`（插非不锁倍频 E5 v3 时整项隐藏）。
* **修复内容**：对全仓排查出的 **11 块主板**（含甜点预设版与 `_DEF` 原版默认伴随版，共 **44 份镜像**）将 `EqIdVal` 比较值原位从 `0x00` 改为 `0xFF`（永不隐藏）：`Jingyue-X99M-GAMING-D4-ARGB`、`Angxun-X99-2D3-V1.0`、`HSGM-X99-CF4`、`HSGM-X99-PF4`、`Huananzhi-X99-CH8-V3.0`、`Huananzhi-X99-TF-V7.0`（含同 FV 零挪动 `PAD` 切分写入）、`Jingyue-X99-9D3`、`Jingyue-X99-GAMING9`、`Jingyue-X99-TITANIUM-D3-V1.21`、`Koenao-X99-KLX99115`、`Koenao-X99Z-V102`。全仓复扫确认 **0 残留**。
* **`MGD4A` 同步升级 `SnowMod-X99BIOS v5.4`**：`Jingyue-X99M-GAMING-D4-ARGB` 同步编译注入 `A134C001 v5.4`（XE OC bypass、`MSR 0x601` PP0 电流限制直控、解除 `-110 mV` 负压上限）、`A134S3Pei v5.4` 与 `SnowModBrandDxe` / `AMITSE` `SnowMod-MGD4A-v5.4`（`12/22/2026`）。

### ⚡ 火神革命 `CF4 / PF4 / PF7 / YF3` 统一升级 `SnowMod-X99BIOS v5.4`

* **`PF7`（含 `NATIVE` 及 `_DEF`）与 `YF3`（含 `_DEF`）** 由 `v5.2 / v5.1` 升级至 **`A134C001 v5.4` + `A134S3Pei v5.4`**（诊断变量名 `Pf7A134Dig` / `Yf3A134Dig`，`SnowModBrandDxe` 统一为 `v5.4` / `12/22/2026`），同步合入 **`MSR 0x601`（PP0 ICC 电流限制）直控**、**解除 `-110 mV` 负压上限**与 **`XE OC bypass`**（`PL1/PL2` 仍默认 `Auto` 安全起步，手动可设上限 `300W / 350W`）。
* **`CF4`** 原已内置 `v5.4` 引擎，本次同步将 `SnowModBrandDxe` 标签由 `v5.1` 对齐为 `SnowMod-CF4-v5.4`（`12/22/2026`）；**`PF4`** 原已是完整 `v5.4`。
* 全部 4 块主板 **10 份 `.ROM` + 10 份 `_8M.bin`** 均保留下文 `UncoreInitPeim` 方案 B `3N` 解锁补丁，并通过 `x99_rom_inspect.py verify`（10/10 PASS），同步触发 4 块主板的 GitHub Release 更新。

### 🔧 修复火神革命 `CF4 / PF4 / PF7 / YF3` 原厂 `UncoreInitPeim` 硬编码命令时序 `3N`（方案 B）

* **问题根因**：群友实测反馈 `HSGM-X99-YF3` 在 BIOS `Form 0x0081` 将“命令时序（Command Timing）”设为 `1N / 2N` 后进系统仍只认 `3N`。反汇编确认**原厂底包 `UncoreInitPeim`（`D71C8BA4-4AF2-4D0D-B1BA-F2409F0C20D3`，偏移 `0x8E261`）硬编码了 `mov byte ptr [esi+0x3d5], 3`**，无视 `IntelSetup+0x1245` 菜单设置。全仓排查确认同系 4 块主板（`HSGM-X99-CF4`、`HSGM-X99-PF4`、`HSGM-X99-PF7`、`HSGM-X99-YF3`）均受影响（`HSGM-X99-S680` 正常，同时彻底根治 `PF4` [Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68) 的 CR 锁定 3T 问题）。
* **修复内容（方案 B）**：在 4 块主板全部 **20 份镜像**（10 个 `.ROM` + 10 个 `_8M.bin`，含 `PF7ZH_NATIVE` 与全部 `_DEF` 版）的 `UncoreInitPeim` `.text` 尾部空隙 `0x926C0` 注入 27 字节 Trampoline 桩代码，并在 `0x8E261` 跳转调用：**BIOS 选 `自动 (0)`（或非法值 `>3`）仍安全回退原厂 `3N` 保底兼容；手动选择 `1N / 2N / 3N` 真正按设定生效**。
* **验证与升级建议**：全部 10 份 `.ROM` 已通过前 8 MB 原厂逐字节一致性核对、Capstone 反汇编核验及 `x99_rom_inspect.py verify`（`0` 告警），各板 README 与 MD5/SHA-256 校验值已同步。**需要手动调节 `1N / 2N` 命令时序的玩家请重刷最新版**；满足于 `3N` 的用户无需重刷。

---

## 2026-12-21

### 🆕 新增 `Jingyue-X99M-G-D4-ARGB-V2.3` 与 `HSGM-X99-PF4`（全仓扩至 88 款）

* **[精粤 X99M-G D4/ARGB V2.3](Jingyue-X99M-G-D4-ARGB-V2.3/README.md)**：基于精粤官网“原版BIOS” `X99MG007.bin`（`$FID = X99MG007`，`2025-10-31`，`NCT5532D`）；移除 `0x306F2` 并保留 E5 v4 `0x406F1`/`MPDT`/`FIT`，注入 `A134C001 v5.4` + `PpmInitialize` 三点防覆写 + `A134S3Pei`，保留原厂原生 ReBAR `PciBus`（甜点预设版默认开 `0x47/0x48`），三层品牌印记 + `SimSun 16px` 0 缺字汉化 + `_DEF` 伴随版。
* **[火神革命 X99-PF4](HSGM-X99-PF4/README.md)**（回应 [Discussion #68](https://github.com/snow930/SnowMod-X99BIOS/discussions/68)）：基于社区原厂镜像 `HSGM_PF4.rom`（`$FID = G3X99911`，`2021-06-28`，与 `PF7`/`YF3` 共享 FID）；针对 CR 锁定 3T 诉求补插 `Form 0x0004 → Form 0x0081` 入口并同步 `$SPF`（2,112 处偏移 + `CONTROL_INFO` + `PageParentID`），解锁 `Command Timing (1N/2N/3N)` / `CAS Latency` / 内存电压；核实 `ECC Support (0x11FF)` 原厂未被锁死（默认 `Auto`）；移植同源 `YF3` 原生 ReBAR `PciBus`（`0x53` / `0x1E/0x1E`）；同步注入 `A134C001 v5.4` + `PpmInitialize` + `A134S3Pei`、三层品牌印记、`SimSun 16px` 0 缺字汉化及 `_DEF` 伴随版。
* **验证状态**：两款均 `⚠️ 未实机测试`，4 份成品镜像全部通过 `x99_rom_inspect.py verify`、`x99_bios_localize.py verify` 与 `UEFIExtract` 校验。

### 🆕 新增 `Jingyue-X99-GAMING9`（全仓扩至 86 款）

* **底包与硬件基线**：基于精粤官网 `2024-06-22` 包内干净原厂还原镜像 `JGINYUE_X99M.bin`（`id/64`，另两个旧链接已 404），独立 `$FID = X9GM9001`（`2023-02-10`），正统 **C612**（`PCHSTRP0=0x41209783`，`SPS 3.1.3.72`），`NCT5532D`，`DDR3/DDR4` 混插大板 `V2.0`，`Setup=0x7D` / `IntelSetup=0x17CB`。
* **核心魔改（`SnowMod-GM9-v5.1`）**：精准移除 `0x306F2:0x3D` 并保留 E5 v4 `0x406F1:0xB000038` 与 `MPDT`/`FIT`；注入 `A134C001 v5.1`（`Gm9A134Dig`）+ `PpmInitialize` 三点防覆写（`sigB`）+ `A134S3Pei`；原厂 `PciBus`（`0x7F79`）与 `MR9D-PLUS-V2.1` 逐字节一致（非原生 ReBAR），已同源移植 `F8D-V2.0` 原生 `PciBus` 并绑定 `Above 4G` 偏移 `0x48`；解锁 `Platform` 隐藏菜单（2 处）；四重默认存储（`FV[0]` + `9221315B` LZMA + `$SPF` + `IFR`）同步甜点默认（`Overclocking Lock = Disabled` 反向逻辑 `0x13DC=1`，同步产出 `_DEF` 伴随版）；三层品牌印记（`AMITSE` `.rsrc` 前双横幅、`SnowModBrandDxe`、`SnowModGopLogoDxe`）+ `SimSun 16px` 0 缺字双语汉化（915 字模，0 黑名单），全部通过 `x99_bios_localize`、`x99_rom_inspect` 与 `UEFIExtract` 0 告警终检。
* **验证状态**：`⚠️ 未实机测试`（[详情](Jingyue-X99-GAMING9/README.md)）。

### ✅ 社区实测同步：精粤 `Jingyue-X99M-GAMING-D4-ARGB` 晋级 `✅ 社区已实测`

* **精粤 `Jingyue-X99M-GAMING-D4-ARGB` 晋级 `✅ 社区已实测`**（[说明](Jingyue-X99M-GAMING-D4-ARGB/README.md)）：GitHub 玩家 [abbahhawwass](https://github.com/snow930/SnowMod-X99BIOS/discussions/69) 实测打卡（`E5-2690 v3` + 2×8GB DDR4-2400（DIMM_B1 / D1）+ Intel Arc A770，Windows 11 26200 UEFI，甜点预设版 / `_DEF` 原版默认版）：正常点亮，满载实测全核 3.5GHz（% Processor Performance 134.6%），GPU-Z Resizable BAR 已启用；另反馈刷后 RAPL 功耗读数异常（PKG 1.5W / DRAM 7.7W）、PawnIO 读 MSR 报 `0xC0000096`。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### ✅ 社区实测同步（B 站评论区）：科脑 / 巨械师 X99Z V102、昂迅 X99-DS3 V4.0、精粤 X99M-G D4/ARGB V2.3 晋级 `✅ 社区已实测`

* **科脑 / 巨械师 X99Z V102 晋级 `✅ 社区已实测`**（[说明](Koenao-X99Z-V102/README.md)）：B 站网友 [EalenH](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323853507809) 12-21 21:34 评论「已经刷上了，目前没问题」（前一天曾反馈 `_DEF` 缺 ReBAR 选项，更新后已通过）。
* **昂迅 X99-DS3 V4.0 晋级 `✅ 社区已实测`**（[说明](Angxun-X99-DS3-V4.0/README.md)）：B 站网友 [DPP8425](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323820049297) 12-21 14:49 评论：成功了，负压 100 稳稳的。
* **精粤 X99M-G D4/ARGB V2.3 晋级 `✅ 社区已实测`**（[说明](Jingyue-X99M-G-D4-ARGB-V2.3/README.md)）：B 站网友 [三三三工鸟](https://www.bilibili.com/video/BV1mQCqz5ExC#reply323859640257) 12-21 20:03 反馈成功吃上（仅功耗读数偏低），22:38 更正实际主板为精粤 X99M-G D4/ARGB（官网 `id/302`）。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

## 2026-12-20

### 🔧 修复 `Koenao-X99Z-V102` 高级菜单隐藏 `PCI 子系统设置`（Above 4G Decoding 入口）

* **问题根因**：`Koenao-X99Z-V102`（科脑 / 巨械师 X99Z V102）的 `Setup` 模块（`899407D7-99FE-43D8-9A21-79EC328CAC21`）中，`Form 0x2712`（`高级`）指向 `Form 0x272D`（`PCI 子系统设置`，内含 `大于 4G 地址解码 @ Setup[0x3A]`）的跳转项被原厂 `SUPPRESS_IF (UINT64(1) == UINT64(1))` 隐藏，导致刷写 `_DEF` 原版默认版的玩家无法在 BIOS 菜单中手动开启 `Above 4G Decoding`。
* **修复内容**：将 `Setup` 解压后 `0x8FA4` 处的隐藏条件改为恒假（`UINT64(1) == UINT64(0)`），同步重打包 `X99ZZH_8M.bin` / `X99ZZH.ROM` 与 `X99ZZH_DEF_8M.bin` / `X99ZZH_DEF.ROM` 并更新校验值；全 4 份镜像均通过 `x99_rom_inspect.py verify`、`x99_bios_localize.py verify` 与 `UEFIExtract` 0 告警终检。
* **是否需要重刷**：使用 `_DEF` 版且需要手动切换 `Above 4G Decoding` 的玩家建议重刷；使用甜点预设版且已正常开启原生 ReBAR 的玩家按需升级即可。

### 🆕 批量新增 7 款独立 `$FID` 主板（全仓扩至 85 款）& 12 款社区需求去重

* **去重结果**：逐包校验 12 款社区提供链接的原厂底包后，确认 5 款重复/已通用直接排除（`Juxieshi-X99-K9-D3` 与仓库 `X9XK9007` SHA-256 逐字节一致、`Jingyue-X99-TITANIUM-D3-V1.21` `id/81` 与仓库 `X99H8816` 逐字节一致且 `id/65` 为旧版、`Angxun-X99-DS3-V4.0` 同版同日、`Jingyue-X99M-PLUS-V1.0` 已收录且旧链 404、`Jingsha-X99-D8I` 已在 `D8I-PLUS` 明确通用）。
* **新增 7 款主板（均含 `SnowMod v5.1`、`A134C001 v5.1` + `PpmInitialize` 三点防覆写 + `A134S3Pei`、`AMITSE`/`SnowModBrandDxe`/`SnowModGopLogoDxe` 三层品牌印记、`SimSun 16px` 0 缺字双语汉化、`_DEF` 伴随版，全部通过 `x99_bios_localize`、`x99_rom_inspect` 与 `UEFIExtract` 0 告警终检，当前均 ⚠️ 未实机测试）**：
  * **[爱国者 aigo X99M D4 MAX V1.0](Aigo-X99M-D4-MAX-V1.0/README.md)**（`$FID = X9MDM001`，`2024-06-05`，C612，原厂原生 ReBAR，启用 S3）
  * **[科脑 KOENAO ZX-D3M V1.2](Koenao-ZX-D3M-V1.2/README.md)**（`$FID = 99D3M005`，`2023-10-25`，8 系桥 `0x0020D783`，原厂原生 ReBAR，原厂无 S3 选项）
  * **[巨械师 MACHINIST X99-MR9D PLUS V2.1 (ALC897)](Juxieshi-X99-MR9D-PLUS-V2.1/README.md)**（`$FID = X9D48002`，`2022-06-25`，C612，移植 `F8D-V2.0` 原生 ReBAR 绑定 `0x48`，启用 S3）
  * **[华南金牌 HUANANZHI X99-CD3 GAMING V1.0](Huananzhi-X99-CD3-GAMING/README.md)**（`$FID = X9CDG002`，`2025-02-12`，C612，原厂原生 ReBAR，原厂无 S3 选项，**禁刷同日期 CD4 `X9CD4002`**）
  * **[精粤 JGINYUE X99I-SERVER](Jingyue-X99I-SERVER/README.md)**（`$FID = X990A006`，`2022-04-26`，8 系桥 `0x0020D783`，移植重定位 `F8D-V2.0` 原生 ReBAR `Setup=0x87/+7/+8` 绑定 `0x50`，启用 S3）
  * **[精粤 JGINYUE X99M-D D3 V1.0](Jingyue-X99M-D-D3/README.md)**（`$FID = X99VG002`，`2023-10-27`，8 系桥 `0x0020D7A2`，原厂原生 ReBAR，解除 `OverClocking Feature` `Uint64 1` 锁，原厂无 S3 选项）
  * **[昂迅 ANGXUN X99-XD4 V2.12](Angxun-X99-XD4-V2.12/README.md)**（`$FID = X9XD4006`，`2026-06-05`，C612，原厂原生 ReBAR，原厂无 S3 选项，独立单列保留旧版 `V2.0 X9XD4001`）

### 🆕 新增 `Koenao-X99Z-V102`（全仓扩至 78 款）& Discussions #58/#59/#62 核验去重

* **新增主板（[Discussion #58](https://github.com/snow930/SnowMod-X99BIOS/discussions/58)）**：**[科脑 / 巨械师 X99Z V102](Koenao-X99Z-V102/README.md)**（`$FID = C612RD23`，SMBIOS `MACHINIST X99Z V102 / C612RD24`，`2020-11-02`，实证为非 C612 8 系桥 `ME 9.1.37.1002`，`NCT5532D`）。采用 `SnowMod v5.1`（`A134C001 v5.1` + `PpmInitialize` 3 点补丁 + `A134S3Pei` S3 恢复）、同源移植 `HSGM-X99-S680` 原生 ReBAR `PciBus`（原厂 `PciBus` 68,704 B 逐字节一致，绑定 `Setup[0x3A]`）、18 处隐藏菜单解锁、LZMA 版 `9221315B` 嵌套 `StdDefaults` 同步、`SnowModBrandDxe` + `SnowModGopLogoDxe`（`5A90D302`）、`SimSun 16px` `885` 字形 0 缺字汉化与 `_DEF` 伴随版。
* **去重核验（[Discussion #59](https://github.com/snow930/SnowMod-X99BIOS/discussions/59)）**：精粤 `X99M PRO D3` 附件原厂 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，`06/15/2022`，MD5 `1F7E630B4FFB5C9D8C18561857261495`）与 [`Jingyue-X99M-PLUS-D4-V4.1`](Jingyue-X99M-PLUS-D4-V4.1/README.md) **100% 逐字节相同**，无需重复建板，已补注兼容。
* **去重核验（[Discussion #62](https://github.com/snow930/SnowMod-X99BIOS/discussions/62)）**：巨械师 `X99-K9 D4 V5.1` 官网底包 `X9XK9007.bin`（`2023-12-25`，MD5 `42937D6AF595DC84F233E61255004DC5`）与 [`Juxieshi-X99-K9-D3`](Juxieshi-X99-K9-D3/README.md) 的 310 个 FFS 模块中有 **309 个逐字节相同**（仅 `DAF4BF89` SMBIOS 型号不同，前 8MB IFD/SPS 完全一致），已在 `K9` 与 `K9-D3` 双边 README 补注 `X9XK9008` 兼容性提示与 `X9XK9007` 通刷指引。

### ✅ 社区实测同步：精粤 `Jingyue-X99-TITANIUM-D4-V1.21`（兼容 V1.01）晋级 `✅ 社区已实测`

* **精粤 `Jingyue-X99-TITANIUM-D4-V1.21` 晋级 `✅ 社区已实测`**（[说明](Jingyue-X99-TITANIUM-D4-V1.21/README.md)）：GitHub 玩家 [Zhyupe2468](https://github.com/snow930/SnowMod-X99BIOS/discussions/61) 实测打卡（V1.01 原厂板通刷成功，`$FID = X99H8816` 与 ME 校验和与 V1.21 完全一致；`E5 2690 v3` + DDR4 12G（8+4）+ GT 720/P106-100，甜点预设版点亮，动态全核 3.5GHz，IA `-60 mV` / CLR `-50 mV` / SA `-30 mV` 稳定运行；`Above 4G` 已开启，混插内存建议保持 CR 2T）。
* 本次仅更新验证状态与 V1.01 兼容说明，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### 🆕 新增主板适配：精粤 `Jingyue-X99M-PLUS-D3-ARGB`（全仓扩至 77 款）

* **新增主板**：**[精粤 X99M-PLUS D3 ARGB](Jingyue-X99M-PLUS-D3-ARGB/README.md)**（`$FID = X9MP2016` · SMBIOS `X99M PLUS D3/ARGB` / `V5.31` / `2024-03-22` · 单路四通道 DDR3 · 非 C612 8 系桌面拆机桥 Intel ME `9.1.30.1008` · 6×5V 3 针 ARGB · 本板原厂无 S3 睡眠模块，不开启 S3）。
* **核心特性**：基于 `SnowMod v5.1`、`A134C001 v5.1`（`IntelSetup = 0x17CB`、`Sm17CBA134D`）+ `PpmInitialize` 3 点防覆写补丁、原厂原生 `PciBus` ReBAR（甜点预设版开箱即用，免 `ReBarState.exe`）、隐藏超频/C-State 菜单解锁、精确剔除 `0x306F2` 并保留 E5 v4 `0x0406F1 rev 0x0B000038` 与末尾 `MPDT`、`FV[0] StdDefaults` + `9221315B` + IFR 默认值同步、`SnowModBrandDxe` + `SnowModGopLogoDxe`（原地等长 `PAD` 替换 `7BB28B99`）、`SimSun 16px` 900 字形 0 缺字汉化与 `_DEF` 原版默认伴随版。

### 🐛 双路修复与目录规范化：`Angxun-X99-2D3`（V1.02）补齐 `2D3MpAll` 双路伴随驱动并纠偏单/双路标注

* **根因排查**：逐项比对确认 `Angxun-X99-2D3-V1.0`（`$FID = X92D3002`，`2025-05-06`）与原 `Angxun-X99-2D3-V1.02`（现重命名为 **`Angxun-X99-2D3`**，说明内标注 `V1.02`，`$FID = X92D3006`，`2026-07-08`）前 8 MB IFD/ME 100% 逐字节相同（均为 C612 / `SPS 3.1.3.72`），310 个 FFS 模块完全一一对应，同属昂迅双路 **X99-2D3** 主板的前后两个官方 BIOS 版本；此前仓库误将 `V1.02` 标为单路（`sockets: 1`，缺 `*MpAll`）。
* **镜像修复**：基于 `common/src/X99MpAll.c`（`INTEL_SETUP_SIZE=0x17EC`、`MP_VAR_PREFIX="2D3"`、`MP_ENABLE_SA_CSR=1`）编译并追加注入 **`2D3MpAll`（`425CA10D`）** 至 `Angxun-X99-2D3` 的 `2D3ZH` 甜点预设版与 `2D3ZH_DEF` 原版默认版，已通过 `audit-ffs 425CA10D`、`x99_rom_inspect verify` 与 `UEFIExtract` 校验。
* **配置与文档纠偏**：将目录由 `Angxun-X99-2D3-V1.02` 重命名为 `Angxun-X99-2D3`（`V1.02` 写入说明，保留既有 Release 标签 `X99-2D3-V1.02` 以防外链失效），加入 `DUAL_SOCKET_BOARDS`、`common/boards.json` 与 `manifest.json` 同步为 `sockets: 2` / `2D3MpAll` 及新哈希，修正两板 `.bat` 预检与 README/根表/Changelog 中的“单路 vs 双路”错误及“昂寻→昂迅”译名。保留 `Angxun-X99-2D3-V1.0` 目录作为早期 `X92D3002` 修订版分支。
* **重刷建议**：使用 `Angxun-X99-2D3`（V1.02）的双路玩家建议重刷本次新版镜像以获得 Socket 1 鸡血/负压/功耗墙同步。

## 2026-12-19

### 🆕 批量新增 7 款主板适配（全仓扩至 76 款，含双路 `Angxun-X99-2D3-V1.0`）

* **新增主板（均为 `SnowMod v5.1`、`A134C001 v5.1`、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步含 `$SPF` 与三路 `Offset Prefix = [-]`、`SnowModBrandDxe` + `SnowModGopLogoDxe`、`SimSun 16px` 0 缺字汉化与 `_DEF` 原版默认伴随版）**：
  * **[精粤 X99M GAMING D4/ARGB V3.1](Jingyue-X99M-GAMING-D4-ARGB/README.md)**（`$FID = X9MPA005` · `2026-01-13` DDR4 · C612 / `SPS 3.1.3.72`）；
  * **[精粤 X99-9D3 V1.0](Jingyue-X99-9D3/README.md)**（`$FID = X99D3003` · `2025-04-15` DDR3 · C612 / `SPS 3.1.3.72`）；
  * **[精粤 X99 TITANIUM D3 大板 V1.21](Jingyue-X99-TITANIUM-D3-V1.21/README.md)**（`$FID = X99H8816` · `2023-10-16` DDR3 · 8 系桥 `ME 9.1.30.1008`）；
  * **[华南金牌 X99-BD4 V1.35](Huananzhi-X99-BD4-V1.35/README.md)**（`$FID = X9BD4006` · `2023-11-18` DDR4 · 8 系桥 `ME 9.1.30.1008`）；
  * **[华南金牌 X99-TF V7.0](Huananzhi-X99-TF-V7.0/README.md)**（`$FID = HN368206` · `2026-09-11` · 8 系桥 `ME 9.1.40.1000`）；
  * **[华南金牌 X99-CH8 V3.0](Huananzhi-X99-CH8-V3.0/README.md)**（`$FID = G3X99018` · `2022-08-27` DDR4 · AST2300/2400 兼容 · 8 系桥 `ME 9.1.40.1000`）；
  * **[昂迅 X99-2D3 V1.0（双路 · 早期修订版）](Angxun-X99-2D3-V1.0/README.md)**（`$FID = X92D3002` · `2025-05-06` DDR3 双路 · C612 / `SPS 3.1.3.72` · 注入 `X99MpAll` v5.1 伴随驱动）。
* **工具链修复**：将 `Angxun-X99-2D3-V1.0` 加入 `tools/board_pipeline.py` 的 `DUAL_SOCKET_BOARDS`，补充 7 款新板至 `CURATED_BOARD_META`，并补齐 `SHARED_FID_GROUPS` 中 `X99H8816` 与 `HN368206` 分组。

### ✅ 社区实测同步：华南金牌 `Huananzhi-X99-8M-T-V1.3` 晋级 `✅ 社区已实测`

* **华南金牌 `Huananzhi-X99-8M-T-V1.3` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-8M-T-V1.3/README.md)）：GitHub 玩家 [qianyexiuci](https://github.com/snow930/SnowMod-X99BIOS/discussions/65) 实测打卡（`E5 2666 V3` + 威刚 DDR3 2133MHz 8G×2（运行 1866MHz）+ AMD RX570 4G，Win10 22H2 UEFI，甜点预设版）：正常点亮，全核睿频，GPU-Z Resizable BAR 已启用。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### 🐛 28 款主板默认 `Core / CLR / SA` 偏移符号统一为 `[-]`；23 款安全主板注入 `SnowModGopLogoDxe`

* **28 款主板默认 `Core / CLR / SA` 偏移符号统一为 `[-]`**：将 28 款主板 `Core / CLR / SA` 三路电压偏移的 `偏移符号` 默认值统一设为 `[-]`（负号），免去进 BIOS 手动改选。涉及：`Aigo-X99L-D3`、`Angxun-X99-2D3`、`Angxun-X99-DD31-V1.1`、`Angxun-X99-DD41-V1.0`、`Angxun-X99-P8D3`、`Angxun-X99-XD3`、`Angxun-X99-XD4`、`HSGM-X99-PF7`、`HSGM-X99-YF3`、`Huananzhi-X99-8M-T-V1.3`、`Huananzhi-X99-AD3`、`Huananzhi-X99-BD3`、`Huananzhi-X99-F8D-PLUS-V1.3`、`Huananzhi-X99-F8D-V2.0`、`Huananzhi-X99-QD4`、`Jingsha-X99-D8I-PLUS`、`Jingyue-X99-8D3-2.5G`、`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`、`Jingyue-X99-TITANIUM-D4-V1.21`、`Jingyue-X99M-GAMING-D3-ARGB`、`Jingyue-X99M-PLUS-D3-V4.0`、`Jingyue-X99M-PLUS-D3-V4.1`、`Jingyue-X99M-PLUS-D4-V5.X`、`Koenao-X99-EV3`、`Koenao-X99-EV3-V1.23`、`Koenao-X99-EV3-V2.0`、`Koenao-X99D4M4`、`Koenao-ZX-X99D3-V1.5`。
* **23 款安全主板注入 `SnowModGopLogoDxe`**：为 23 款安全主板注入 `SnowModGopLogoDxe`（`5A90D302`）高分自适应开机 Logo 驱动，相关镜像重建并同步 README 校验值。

### 🐛 16 块受损主板 `AMITSE` 字符串恢复；14 款安全主板注入 `SnowModGopLogoDxe`；校验器加固

* **16 块受损主板 `AMITSE` `en-US` 字符串包恢复**：恢复 16 款主板被截断的 `AMITSE` `en-US` 字符串包（补齐 `Enabled` / `Disabled` / `Yes` / `No` 等核心字符串），相关镜像重建并同步 README 校验值。涉及：`Aigo-X99L-D3`、`Angxun-X99-DS3-V4.0`、`Angxun-X99-DS4-V1.6`、`HSGM-X99-S680`、`Huananzhi-X99-4MT-PLUS-V1.0`、`Huananzhi-X99-8M-T-V1.3`、`Huananzhi-X99-F8D-PLUS-V1.2`、`Huananzhi-X99-T8D-V2.4`、`Huananzhi-X99-TF-V1.0`、`Jingyue-X99M-PLUS-D3-V5.1`、`Jingyue-X99M-PLUS-V1.0`、`Juxieshi-X99-K9-D3`、`Koenao-ZX-X99D3-V1.2`、`Koenao-ZX-X99D3-V1.5`、`Koenao-ZX-X99D3T-V1.01`、`Yingjie-ZX-X99D3M-V2.1`。
* **14 款安全主板注入 `SnowModGopLogoDxe`**：为 14 款安全主板注入 `SnowModGopLogoDxe`（`5A90D302`）高分自适应开机 Logo 驱动；`tools/inject_goplogo.py` 同时支持原位 `PAD` 替换冲突的 `B62EFBBB` OEM Badging 提供者，并优先在含 `AMITSE` 的 FV 注入。
* **校验器加固**：`tools/x99_bios_localize.py` 新增 `AMITSE` `en-US` 字符串包完整性校验（条目数 ≥100 且 `Enabled` / `Disabled` / `Yes` / `No` 核心字符串齐全）。

## 2026-12-16

### 🆕 批量新增 3 款主板适配（Issue #42 / #55 / #57，全仓扩至 69 款）

* **新增主板（均为 `SnowMod v5.1`、`A134C001 v5.1`、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步、`SimSun 16px` 0 缺字汉化（`T8V70EN*` 保留原厂纯英文界面与字库）与 `_DEF` 原版默认伴随版）**：
  * **[华南金牌 X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README.md)**（Issue #42，`$FID = HN368206` · `2026-09-11` DDR3 · 非 C612 8 系桥 `ME 9.1.40.1000` 家族 · `NCT6796D` · 清理 `FV[0]`/`FV[1]` 脏 NVAR · 甜点预设版启用 `S3` 与 `Other PCI devices = UEFI` · **同包额外提供纯英文界面伴随版 `T8V70EN*` / `[1/2/3/4]` 交互四选一**）；
  * **[精粤 X99-8D4/2.5G 双路大板 V1.41](Jingyue-X99-8D4-2.5G-V1.41/README.md)**（Issue #55，`$FID = J9984402` · `2024-09-19` DDR4 8 槽双路 · 正统 C612 服务器南桥 `SPS` · `NCT5532D` · 基于官方“量产BIOS”清洁重构 · `0x306F2` 精简 + `MPDT`/`FIT` 维护 · `Jy8d4MpAll` 双路同步 · 原厂 `Setup` 无 S3 选项）；
  * **[巨械师 X99-V9S](Juxieshi-X99-V9S/README.md)**（Issue #57，`$FID = G796K010` · `2025-09-05` DDR4 · 非 C612 8 系桥 `ME 9.1.40.1000` 家族 · 清理 `FV[0]`/`FV[1]` 脏 NVAR · `0x306F2` 精简 + `MPDT`/`FIT` 维护 · S3 保活）。

## 2026-12-15

### 🐛 劲鲨 `Jingsha-X99-D8I-PLUS` `v5.4`：补全 FV1 NVRAM 默认值链尾同步

* **劲鲨 `Jingsha-X99-D8I-PLUS` `v5.4`**（[说明](Jingsha-X99-D8I-PLUS/README.md)）：修复 v5.3 的 NVRAM 默认值同步缺口——`FV[1]` 的 `Setup`（5 B）/ `IntelSetup`（25 B）链尾仍是原厂值（`CSM=Enabled`、`Above4G=Disabled`、`Video=Legacy`），而 `FV[0]` 与两份 `StdDefaults` 已是甜点值，导致「恢复默认能出启动项、改设置保存重启后又消失」；`v5.4` 已把 `FV[1]` 两个链尾同步为各自 `StdDefaults`（`_DEF` 版为原厂默认）并同步 `SnowMod-JSD8I-v5.4` 版本串 / 日期 `12/15/2026`，16MB+8MB 共 4 个镜像重建。**旧 v5.3 用户建议重刷 v5.4 并清 CMOS。**（待实机反馈）

### 🆕 批量新增 2 款华南双路 C612 主板适配（全仓扩至 66 款）

* **新增主板（均为 `SnowMod v5.1`、`A134C001 v5.1` + `*MpAll` 双路全同步、`PpmInitialize` 3 点补丁、`A134S3Pei`、移植 `X99-F8D V2.0` 原生 `PciBus` ReBAR、`0x306F2` 微码精简与 `FIT`/`MPDT` 维护、补回 `Form 0x0081` + `$SPF` 同步、保留 WOL、内置 `SimSun 16px` 921 字形 0 缺字汉化与 `_DEF` 伴随版）**：
  * **[华南金牌 X99-F8D PLUS V1.2 双路](Huananzhi-X99-F8D-PLUS-V1.2/README.md)**（`$FID = X9F8P003` · `2022-12-10` DDR4 · C612 `SPS 3.1.3.72` · 双 Realtek 千兆网卡 · `F8dp12MpAll` · 原厂已启用 S3）；
  * **[华南金牌 X99-T8D V2.4 双路](Huananzhi-X99-T8D-V2.4/README.md)**（`$FID = X9T8D003` · `2022-07-12` DDR3 · C612 `SPS 3.1.3.72` · 扩容 `Platform` `.rsrc` 补回 `0x0081` · 甜点预设版默认启用 S3 · `T8d24MpAll`）。

### 🆕 批量新增 4 款移植原生 ReBAR 单路主板适配（全仓扩至 64 款）

* **新增主板（均为 `SnowMod v5.1`、`capstone` 反汇编重定位移植 `X99-TF V3R` 原生 `PciBus` ReBAR、`0x306F2` 微码精简与 `MPDT`/`FIT` 维护、`PpmInitialize` 3 点补丁、`A134S3Pei`、`SimSun 16px` 0 缺字汉化与 `_DEF` 原版默认伴随版）**：
  * **[火神革命 X99-S680](HSGM-X99-S680/README.md)**（`$FID = FLX99011` · `2022-05-07` DDR3 · 非 C612 ME `9.1.37.1002` · 清理脏 NVAR、`Setup=0x72` 原生 ReBAR + S3 保活）；
  * **[科脑 ZX-X99D3T V1.01](Koenao-ZX-X99D3T-V1.01/README.md)**（`$FID = X993T001` · `2020-07-02` DDR3 · 非 C612 ME `9.1.37.1002` · 清理脏 NVAR、`640×480 → 800×600` 对齐、补回 `0x0081`、原厂无 S3）；
  * **[科脑 ZX-X99D3 V1.2](Koenao-ZX-X99D3-V1.2/README.md)**（`$FID = KLX99109` · `2020-12-23` DDR3 · **仅 8MB 纯 BIOS 区 `-bios` 刷写** · 清理脏 NVAR、`800×600` 对齐、扩容 `Platform` `.rsrc` 补回 `0x0081`、原厂无 S3）；
  * **[华南金牌 X99-TF V1.0](Huananzhi-X99-TF-V1.0/README.md)**（`$FID = G3X99016` · `2021-10-01` · QQ 群 `tfjix30.bin` · 清理第三方 `XFMod` 并修复 2021 年残缺 `FIT[3]`/`FIT[4]`、补回 `0x0081`、S3 保活）。

### 🆕 批量新增 6 款原生 ReBAR 单路主板适配（全仓扩至 60 款）

* **新增主板（均为 `SnowMod v5.1` 原厂原生 `PciBus` ReBAR、`0x306F2` 微码精简 + `MPDT`/`FIT` 维护、`PpmInitialize` 3 点补丁、`FV_MAIN` 零挪动 `PAD` 封装、`SimSun 16px` 0 缺字汉化与 `_DEF` 原版默认伴随版）**：
  * **[精粤 X99M-PLUS D3 V5.1](Jingyue-X99M-PLUS-D3-V5.1/README.md)**（`$FID = X9MP2014` · `2024-01-17` DDR3 · 非 C612 ME `9.1.30.1008` · 与 DDR4 版 `D4-V5.X` 共享 `$FID`，独立目录并保留 D3 SMBIOS/严禁混刷警示；原厂无 S3 模块）；
  * **[昂迅 X99-DS4 V1.6](Angxun-X99-DS4-V1.6/README.md)**（`$FID = X9DS4006` · `2025-11-17` DDR4 · ME `9.1.30.1008` + `A134S3Pei`）；
  * **[昂迅 X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README.md)**（`$FID = X9DS3009` · `2026-06-30` DDR3 · ME `9.1.30.1008` + `A134S3Pei`）；
  * **[精粤 X99M-PLUS V1.0](Jingyue-X99M-PLUS-V1.0/README.md)**（`$FID = X9MPS002` · `2023-11-27` · C612 服务器南桥 `SPS 3.1.3.72` + `A134S3Pei`）；
  * **[巨械师 X99-K9-D3 V1.0](Juxieshi-X99-K9-D3/README.md)**（`$FID = X9XK9007` · `2023-12-25` DDR3 · C612 `SPS 3.1.3.72` + `A134S3Pei`）；
  * **[华南金牌 X99-4MT PLUS V1.0](Huananzhi-X99-4MT-PLUS-V1.0/README.md)**（`$FID = X94TP001` · `2024-12-26` DDR3 · C612 `SPS 3.1.3.72` + `A134S3Pei`）。

### ✅ 社区实测同步：华南金牌 `Huananzhi-X99-BD3` 晋级 `✅ 社区已实测`

* **华南金牌 `Huananzhi-X99-BD3` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-BD3/README.md)）：GitHub 玩家 [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) 实测打卡（`2666v3` + DDR3 1600 16GB×4 + GTX 1080，Win10 专业版 UEFI，甜点预设版）：正常点亮，全核 3.5 GHz，IA -70 mV / CLR -20 mV / SA 0 mV；GPU-Z Resizable BAR 未开启（GTX 1080 属显卡自身不支持）。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### 🐛 科脑 `Koenao-X99-EV3-V1.23` `v5.3` 隐藏电源管理菜单全解锁 & 甜点默认 `电源技术 = 自定义`（Issue #2 后续）

* **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)）：
  * **`Platform` IFR 9 处原位解锁（零 IFR 长度变化，`$SPF` 指针保持有效）**：解锁 `XE 倍频限制` 全部 1–24 核倍频限制、`CPU - 高级电源管理调优` 6 个子菜单（含 `配置 PowerCTL_MSR` 与 `配置 PP0_CURT_CFG_CTRL_MSR`，MSR `0x601` 电流限制输入 `2048` 即不限制 ICC）、`CPU C 状态控制` / `CPU T 状态控制`、`CPU C 状态` 开关与 `增强停机状态 (C1E)`、`CPU 温控管理`、`CPU 电源管理调优`、`Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim`、`Uncore (SA 电压)` 与 `SVID/FIVR`；
  * **甜点预设版四重默认存储同步 `电源技术 = 自定义 (2)`**：`IntelSetup[0x135A]` 在 `Platform` IFR（`OneOfOption Value=2 Default`）、`FV[0]/FV[1] StdDefaults` 及活跃 `FV[1] IntelSetup` 尾节点、`9221315B` 与 `AMITSE $SPF`（`DefaultId=0`）四处同步为 `2`（`MfgDefault` 保持 `1`）；`EV3V123ZH_DEF` 保持原厂默认 `1`（节能）；
  * **版本递增至 `SnowMod-EV3-V123-v5.3`**（`12/15/2026`）：重算 `Platform` / `SnowModBrandDxe` PE CheckSum，重封 `Platform`、`9221315B` 与 `$SPF` LZMA 节（精确解压长度 + `Attributes & 0x01`，保留 `Platform` 外层 `0x13 DXE_DEPEX` 与 `$SPF` 内层 `0x18 + 0x15` 封装）；`$SPF` 扩容采用 `FV[2]` 零挪动原地 `PAD (0xF0)` + 尾部追加，未移动任何原厂 FFS 模块；同步更新 4 个镜像哈希与中英文文档；
  * **旧版 `v5.2` 用户建议重刷并清 CMOS**（`EV3V123ZH_DEF*` 同步获得菜单解锁与 `v5.3` 品牌版本）。

### 🆕 新增主板适配：华南金牌 `Huananzhi-X99-AD4-V2.3`（`$FID = X9AD4010`）

* **华南金牌 `Huananzhi-X99-AD4-V2.3`**（[说明](Huananzhi-X99-AD4-V2.3/README.md)）：
  * 基于官网包 `X99_AD4V2.32023-11-20.rar` 内 `X9AD4010.bin`（`2023-11-21`，正统 Intel C612 服务器南桥 `SPS 3.1.3.72` / `PCHSTRP0 = 0x41209783` / DDR4 / `NCT5532D`，16MB SPI Flash）；
  * 精准移除 Haswell-EP `0x306F2` 微码并保留 E5 v4 `0x0406F1 rev 0x0B000038`，严格将 `MPDT` 锁定于原厂微码 FFS 末尾 `ffs_end - 0x10` 并同步 `FIT`；
  * 集成 `SnowMod v5.1`：`A134C001` v5.1（`IntelSetup = 0x17EC`，诊断变量 `Sm17ECA134D`）+ `FV[2]` 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动 + `PpmInitialize` (`sigA`) 3 点防覆写补丁；
  * 保留原厂原生 `PciBus` ReBAR 引擎（反汇编实证读取 `Setup[0x48]` / `Setup[0x49]`），解锁隐藏超频/内存/XE 倍频菜单（`Form 0x0081` 原厂已原生开放），完成四重默认存储同步并配套生成 `_DEF` 原版默认伴随版；
  * 采用 `FV_MAIN` 零挪动原地 `PAD (0xF0)` 封装，完整双语汉化 + `SimSun 16px` 927 字形 0 缺字字库 + `SnowModBrandDxe` (`SnowMod-AD4V23-v5.1`)，通过 `x99_rom_inspect` / `x99_bios_localize` / `audit_dxe_driver` / `UEFIExtract` 0 告警全量终检；全仓收录扩至 **11 品牌 / 54 款主板**。

### ✅ 社区实测同步：精粤 `Jingyue-X99-8D3-2.5G` & 华南金牌 `Huananzhi-X99-TF-V6.0` 晋级 `✅ 社区已实测`（并修正 7 款详情行残留）

* **精粤 `Jingyue-X99-8D3-2.5G` 晋级 `✅ 社区已实测`**（[说明](Jingyue-X99-8D3-2.5G/README.md)）：B 站玩家 `拖延派再快点` 反馈已刷入（3060m 无法开启 ReBAR，580 正常）。
* **华南金牌 `Huananzhi-X99-TF-V6.0` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-TF-V6.0/README.md)）：B 站玩家 `義束红杏涩过墙` 反馈 v6 板子使用没毛病。
* 修正 7 款已 `✅ 社区已实测` 主板详情下载行残留的 `⚠️ 暂未实机测试` 文案：精粤 X99M PLUS D3、科脑 X99-D3M4、精粤 X99M GAMING D3/ARGB、科脑 X99-D4M4、科脑 ZX-X99D3 V2.0、华南 X99-T8 GAMING V6.0、科脑 X99-EV3。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### ✅ 社区实测同步：黑金刚 `Kingbox-X99-Ultra-D3` & 巨械师 `Juxieshi-F-X9D-D4` 晋级 `✅ 社区已实测`

* **黑金刚 `Kingbox-X99-Ultra-D3` 晋级 `✅ 社区已实测`**（[说明](Kingbox-X99-Ultra-D3/README.md)）：社区玩家实机验证通过。
* **巨械师 `Juxieshi-F-X9D-D4` 晋级 `✅ 社区已实测`**（[说明](Juxieshi-F-X9D-D4/README.md)）：社区玩家实机验证通过。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

## 2026-12-14

### 🐛 劲鲨 `Jingsha-X99-D8I-PLUS` `v5.3` 修复卡 POST `79` 晋级实测 & 全仓 3 板 `MPDT` 尾标修复

* **劲鲨 `Jingsha-X99-D8I-PLUS`（`X99-D8I+ / X99-D8I`）**（[说明](Jingsha-X99-D8I-PLUS/README.md)）：
  * **解决卡 POST `79`**：通过原厂底包正交 A/B 实机排查，定位旧版镜像因 `FV[2]` 压缩前移挪动未改动原厂模块以及微码区 `MPDT` 尾标偏离 FFS 末尾（`0xeaa260 → 0xe9ba60`）导致开机卡 `79`；
  * **零挪动重构 + `v5.3` 实机点亮**：基于 `bak/Jingsha_X99-D8I-PLUS_orig.rom` 改用 **`FV[2]` 零挪动原地 `PAD (0xF0)` 封装**、将 `MPDT` 严格留回原厂末尾 `0xeaa260`（`end - 0x10`）并补齐 `AMITSE` PE 头 `DataDirectory[2].Size`（`0x2258 → 0xA609`）；完整原生 `PciBus` ReBAR（联动 `Above 4G @ Setup+0x1E`）+ `A134C001 v5.1` + `A134S3Pei` + `PpmInitialize` 3 点补丁 + `SimSun 16px` 汉化实机点亮正常，正式晋级 **`✅ 社区已实测`**；
  * **版本递增至 `SnowMod-JSD8I-v5.3`**：同步重建甜点预设版 `D8IZH` 与原版默认伴随版 `D8IZH_DEF`（16MB/8MB 共 4 个镜像）并修正 README 中 `Above 4G` 偏移笔误（`0x1D → 0x1E`）；**旧版卡码用户须用编程器整片写入新版 16 MB `.ROM` 并断电清 CMOS**。
* **全仓 54 板微码区 `MPDT` 尾标审计与 3 款未测主板同步修复**：
  * **昂迅 `Angxun-X99-P8D3`**（[说明](Angxun-X99-P8D3/README.md)）、**华南金牌 `Huananzhi-X99-F8-V5.0`**（[说明](Huananzhi-X99-F8-V5.0/README.md)）与 **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md)）：将微码区 `17088572` 内前移的 `MPDT` 尾标统一还原至原厂 FFS 末尾 `ffs_end - 0x10`（`0xea6930 → 0xeaed30` / `0xe93700 → 0xe9bb00` / `0xe97210 → 0xe9f610`），同步更新甜点 + `_DEF`（16MB/8MB 共 12 个镜像）及 README 哈希，全仓 54 板 `MPDT` 偏移异常归零并通过 `x99_rom_inspect.py verify` 与 `UEFIExtract` 0 告警终检。

### 🐛 华南 `X99-TF V1.1` 转用 V3R 兼容架构 & 全仓 5 款主板 `PciBus` 重定位缺陷修复

* **华南金牌 `Huananzhi-X99-TF-V1.1`**（历史目录已归档下架）：
  * 解决初版 2020-05 底包（`GHX99014`）移植原生 `PciBus` 漏重定位 `0x0e778`（`Link Training Timeout` 被缩水为 `1 uS`）导致实机卡 POST `A6` 的问题；
  * 改用 **「V1.1 原厂前 8 MB IFD/ME (`9.1.37.1002` / `PCHSTRP0=0x0020D403`) + 经实机验证的 `X99-TF V3R (v5.1)` 后 8 MB BIOS」** 混合兼容方案（甜点 + `_DEF` 16MB/8MB 共 4 个镜像），同步获得 2021 版 Realtek UEFI UNDI、新版 14.3 KB `Nvme` + `NvmeDynamicSetup`、原生 ReBAR 与 `A134C001 v5.1`（含 `PL1/PL2/Tau` 与 `SVID=禁用` 解除 145W 熔丝墙），并修正刷写脚本 `DangerVersionRegex` 移除对 `V3R/G3X99916` 的误拦。
* **全仓 54 板移植原生 `PciBus` 审计与 5 款主板批量修复**：
  * **爱国者 `Aigo-X99L-D3`**（[说明](Aigo-X99L-D3/README.md)）与 **华南金牌 `Huananzhi-X99-8M-T-V1.3`**（[说明](Huananzhi-X99-8M-T-V1.3/README.md)）：补齐 `PciBus` `0x0e778` 处 16 位读指令 `Link Training Timeout (uS)` 重定位（`0x2e → 0x26` / `0x57`）并修正 `SR-IOV`（`0x18` / `0x48`）与 `BME DMA`（`0x49`）偏移；
  * **精煞 `Jingsha-X99-8D3`**（[说明](Jingsha-X99-8D3/README.md)）、**精煞 `Jingsha-X99-V1.0`**（[说明](Jingsha-X99-V1.0/README.md)）与 **精粤 `Jingyue-X99M-H-D3`**（[说明](Jingyue-X99M-H-D3/README.md)）：修复 `PciBus` `GetVariable("Setup")` 缓冲长度未重定位（`0x56 → 0x70` / `0x53 → 0x6c`）导致返回 `EFI_BUFFER_TOO_SMALL` 而回退硬编码默认策略的问题；
  * 以上 6 块主板全部变体（甜点 + `_DEF`，16MB + 8MB）均已通过全仓 54 板 `PciBus` 偏移审计归零、`x99_rom_inspect.py verify` 与 `UEFIExtract` 0 告警终检，**旧版用户建议重刷并清 CMOS**。

### 🐛 科脑 `Koenao-X99-EV3-V1.23` `v5.2` 固件修复（卡 POST `02` 与 `IntelRCSetup` 选项卡缺失 · Issue #2）

* **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)）：
  * **解决卡 POST `02`**：根据用户 `lemp1e` 对诊断包 `EV3V123ZH_DIAG_ORIGPCIBUS_DEF.ROM` 的实机验证结果，将移植自 `X99-TF-V6.0` 的 `PciBus` 还原为原厂 `PciBus`（`3C1DE39F`，PE32 MD5 `d5d6c8a76e292b80cf8b9d304e527dd0`），改为注入 `ReBarDxe`（`A8EE1777`）并随包附带 `ReBarState.exe`（与 `fparts.txt` `FM25W128` 同步）；
  * **修复 `IntelRCSetup` 选项卡消失与超频菜单缺失**：修正 `Platform` (`ABBCE13D`) FormPkg 开头 `0x163..0x168` 被误覆写为 `0xFF`（破坏 `OverClocking Feature` 锁控制指令导致 HII 解析中断）及 `Page Policy (0x007D)` / `XE Ratio Limit (0x0381)` 表达式栈问题，并补齐 `AMITSE` `DataDirectory[2].Size`，经 `ifrextractor` 全表单通过校验；
  * **版本递增至 `SnowMod-EV3-V123-v5.2`**：同步重建甜点预设版 `EV3V123ZH` 与原版默认伴随版 `EV3V123ZH_DEF`（16MB/8MB 共 4 个镜像），**旧版 `EV3-V1.23` 用户须重刷并清 CMOS**。

### ✅ 社区实测同步 & 微码开关脚本标题栏修正

* **华南金牌 `Huananzhi-X99-F8D-PLUS-V1.3` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-F8D-PLUS-V1.3/README.md) · [Issue #34](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453)）：
  * GitHub 玩家 `GaleFu` 实机验证通过：双路正常点亮 ✅、E5 v3 鸡血解锁 38x ✅、原生 ReBAR 版 ✅、温度正常 ✅（默认 `PL = Auto` 下满载 ~30x 属 CPU 出厂熔丝功耗墙正常行为）。
* **黑金刚 `Kingbox-X99-Ultra-D4` 晋级 `✅ 社区已实测`**（[说明](Kingbox-X99-Ultra-D4/README.md)）：
  * B 站评论玩家 `蓝雨地` 实机验证通过（反馈黑金刚 X99 Ultra D4 使用正常无问题）。
* **修正 `WIN10_11_MCUPDATE_TOGGLE.bat` 标题栏与 Banner 错写**：
  * 修正 `Huananzhi-X99-F8D-PLUS-V1.3` 脚本错写为 `X99-F8 V5.0 (G3X99916)` 的问题（更正为 `HUANANZHI X99-F8D PLUS V1.3 (X9F8P009)`），并同步排查修正仓库内另外 14 款主板（`F8D-V2.0`、`Angxun-X99-XD4`、`Jingyue-X99-TITANIUM-D4-V1.21`、`Aigo-X99L-D3`、`Angxun-X99-A3-V1.2`、`Huananzhi-X99-8M-T-V1.3`、`Huananzhi-X99-TF-V1.1`、`Huananzhi-X99-TF-V6.0`、`Jingsha-X99-V1.0`、`Koenao-X99-EV3-V2.0`、`Koenao-ZX-X99D3-V1.5`、`Koenao-ZX-X99D3-V2.0`、`Koenao-ZX-X99D3-V2.0-X99D3201`、`Yingjie-ZX-X99D3M-V2.1`）同脚本的标题栏/Banner 文本。**BIOS 镜像二进制文件未作任何改动，已刷机用户无需重刷。**

### ✨ 批量新增适配 4 款主板（仓库主板总数 50 → 54）

* **华南金牌 `Huananzhi-X99-TF-V1.1`**（历史目录已归档下架）：
  * 基于 `X99-TF V1.1` 早期 16 MB 底包 `bak/HNX99TF_200525_original_E5C88C6F.bin`（`$FID = GHX99014`、`2020-05-25`、8 系 ME `9.1.37.1002`、`PCHSTRP0 = 0x0020D403`，⚠️ **严禁与 `X99-TF V3.0 (G3X99916)`、`X99-TF V6.0 (HN368001)` 或共 `$FID` 的科脑 `EV3 V1.23` 混刷**）；
  * 移除 `0x306F2 rev 0x3D`（保留 E5 v4 `0x0406F1 rev 0x0B00002E` 与 `FIT`/`MPDT`），集成 `SnowMod v5.1`（`A134C001` v5-C `0x17CB` + `A134S3Pei` S3 保活 + `PpmInitialize` `sigB` 3 点补丁）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x72`，绑定 `Setup[0x3A]`）、解锁 `0x03F0`/`0x0381`、四重默认同步（`TF_V11ZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`894` 字形）。
* **华南金牌 `Huananzhi-X99-8M-T-V1.3`**（[说明](Huananzhi-X99-8M-T-V1.3/README.md)）：
  * 基于官方 `X99-8M-T V1.3 22-12-1 图形LOGO ALC897` 16 MB 底包 `bak/8MTV13.bin`（`$FID = X98MT005`、`12/01/2022`、ME `9.1.30.1008`、DDR3、`NCT5532D + ALC897`）；
  * 移除 `0x306F2 rev 0x3D`（保留 E5 v4 `0x0406F1 rev 0x0B000038` 与 `FIT`/`MPDT`），集成 `SnowMod v5.1`（`A134C001` v5-C `0x17CB` + `A134S3Pei` + `PpmInitialize` `sigB` 3 点补丁）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x7D`，绑定 `Setup[0x47]`）、解除 `0x03F0` 双门并补回 `Form 0x0081` 时序菜单（`$SPF` 同步）、四重默认同步（`8MTZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`907` 字形）。
* **科脑 `Koenao-ZX-X99D3-V1.5`**（[说明](Koenao-ZX-X99D3-V1.5/README.md)）：
  * 基于科脑 `ZX-X99D3 V1.5` **8 MB 纯 BIOS Region** 底包 `bak/afuwin.rom`（`$FID = KLX99117`、DDR3，仅提供 8M 镜像与 `-bios` 刷写脚本，⚠️ **严禁与 `ZX-X99D3 V2.0` 或鹰捷 `ZX-X99D3M V2.1` 混刷**）；
  * 清理原机实时转储残留的 1,606 条脏 NVAR 为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，将 `GraphicsConsole`/`CsmVideo` Mode 0 从 `640×480` 对齐为 `800×600`，移除 `0x306F2 rev 0x43`（保留 `0x0406F1 rev 0x0B000036`），集成 `SnowMod v5.1`（`0x17CA`）、保留原厂原生 `PciBus` ReBAR、补回 `Form 0x0081` 时序菜单（自动扩容 `.rsrc` 并同步 `$SPF`）、四重默认同步（`ZXD3V15ZH_8M` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`887` 字形）。
* **爱国者 `Aigo-X99L-D3`**（[说明](Aigo-X99L-D3/README.md)）：
  * 基于爱国者 `aigo X99L D3 V1.0` 16 MB 底包 `bak/AGX99111_stock.rom`（`$FID = AGX99111`、8 系 ME `9.1.37.1002`、DDR3，⚠️ **严禁与 C612 南桥 `X99-D3MAX` 混刷**）；
  * 清理原厂实时转储残留的 494 条脏 NVAR 为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，移除 `0x306F2 rev 0x43`（保留 `0x0406F1 rev 0x0B000036`），集成 `SnowMod v5.1`（`0x17CA`）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x4F`，绑定 `Setup[0x17]`）、补回 `Form 0x0081` 时序菜单（自动扩容 `.rsrc` 并同步 `$SPF`）、四重默认同步（`X99LD3ZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`887` 字形）。

### ✨ 新增适配鹰捷 `Yingjie-ZX-X99D3M-V2.1`（仓库主板总数 49 → 50，覆盖品牌 10 → 11）

* **鹰捷 `Yingjie-ZX-X99D3M-V2.1`**（[说明](Yingjie-ZX-X99D3M-V2.1/README.md) · Issue #24）：
  * 基于用户提供的鹰捷 `ZX-X99D3M V2.1` 原厂 16 MB 完整备份 `bak/yijieX99D3MBIOS.rom`（`$FID = 9D3MR202`、`2026-01-29`、8 系芯片组 ME `9.1.37.1002`、`PCHSTRP0 = 0x0020D783`、DDR3 四通道，⚠️ **严禁与科脑 `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)` 混刷**）；
  * 清理原厂实时转储中残留的 186 条脏 NVRAM 链表为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，移除 `0x306F2 rev 0x43` 微码并同步维护 `FIT`/`MPDT`（保留 E5 v4 `0x0406F1 rev 0x0B000036`）；
  * 集成 `SnowMod v5.1`（`A134C001` v5-C `IntelSetup=0x17CA` + `A134S3Pei` + `PpmInitialize` `sigB` 3 点补丁）、原厂原生 `PciBus` ReBAR（免 `ReBarState.exe`）、`GraphicsConsole`/`CsmVideo` Mode 0 对齐 `800×600`、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,111 处偏移）、四重默认同步（甜点预设版 `YJD3MZH` + 兼容 `_DEF`）、`SimSun 16px` 0 缺字汉化（`901` 字形）与 SnowMod 顶底栏/SMBIOS 品牌印记；随附 `FM25W128` 支持与 Windows/DOS 一键刷写套件。

### ✨ 新增适配火神革命 `HSGM-X99-YF3`（仓库主板总数 48 → 49）

* **火神革命 `HSGM-X99-YF3`**（[说明](HSGM-X99-YF3/README.md)）：
  * 基于原厂英文 16 MB 底包 `X99YF3.bin`（`$FID = G3X99911`、`2021-06-28`、SMBIOS `HSGM / X99`，⚠️ **仅限火神革命 X99-YF3，勿与其他品牌或非 G3X99911 主板混刷**）；
  * 清理原厂实时转储脏 NVRAM 链表为纯净单 `StdDefaults`，移除 `0x306F2` 微码并维护 `FIT`/`MPDT`（保留 E5 v4 `0x0406F1 rev 0x0B000038`）；
  * 集成 `SnowMod v5.1`（`A134C001` v5-C `IntelSetup=0x17CB` + `A134S3Pei` S3 唤醒恢复 + `PpmInitialize` 3 点补丁）、同源移植原生 `PciBus` ReBAR（绑定 `Setup+0x1E`、免 `ReBarState.exe`）、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 内存时序菜单（`$SPF` 同步 2,112 处偏移）、四重默认同步（甜点预设版 `YF3ZH` + 兼容 `_DEF`）、`SimSun 16px` 0 缺字汉化（`900` 字形）与 SnowMod 顶底栏/SMBIOS 品牌印记；随附 `FM25W128` 支持与 Windows/DOS 一键刷写套件。

### ✨ 新增适配 3 款主板（仓库主板总数 45 → 48）

* **华南金牌 `Huananzhi-X99-F8D-PLUS-V1.3`**（[说明](Huananzhi-X99-F8D-PLUS-V1.3/README.md) · Issue #34）：
  * 基于官方 `F8DPV13.bin`（`$FID = X9F8P009`、`2023-12-12`、C612 SPS `3.72.0.0`、双路 RTL8125BG 2.5GbE，⚠️ **严禁与 X99-F8D V2.0 / V3.x 混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 + 双路同步伴生驱动 `F8dpMpAll` + `A134S3Pei` S3 唤醒恢复 + `PpmInitialize` 3 处解耦补丁）、原生 ReBAR（69,312 B `PciBus`）、`0x306F2` 微码清理（保留 E5 v4 `0x0406F1` 与 `FIT`/`MPDT`）、隐藏菜单全解锁、四重默认值同步（甜点预设版 `F8DPZH` + 兼容 `_DEF`）与中英对照双语菜单（SimSun 16px 点阵 `913` 字形、0 缺字）。
* **昂迅 `Angxun-X99-XD4`**（[说明](Angxun-X99-XD4/README.md) · Issue #40）：
  * 基于官方 `X9XD4001.bin`（`$FID = X9XD4001`、`2025-01-04`、C612 SPS `3.72.0.0`、单路 DDR4，⚠️ **严禁与 XD3 / DD41 混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 + `A134S3Pei` + `PpmInitialize` 3 处补丁）、原厂原生 ReBAR（69,376 B `PciBus`）、`0x306F2` 微码清理、隐藏菜单全解锁、甜点预设版 `XD4ZH` + 兼容 `_DEF` 与 SimSun 16px 双语菜单（`912` 字形、0 缺字）。
* **精粤 `Jingyue-X99-TITANIUM-D4-V1.21`**（[说明](Jingyue-X99-TITANIUM-D4-V1.21/README.md) · Issue #45）：
  * 基于精粤官方 2024-05-08 大板 V1.21 包 `JGINYUE_X99M.bin`（`$FID = X99H8816`、`2023-12-06` 桌面 8 系 ME 原生 ReBAR 底包，⚠️ **严禁与 DDR3 / 其他同 FID 主板混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 `IntelSetup 0x17A4` + `A134S3Pei` + `PpmInitialize` `sigB` 3 处补丁）、原厂原生 ReBAR（69,440 B `PciBus`）、`0x306F2` 微码清理（保留 E5 v4 `0x0406F1` `0xB00002E`）、隐藏菜单全解锁、甜点预设版 `TID4ZH` + 兼容 `_DEF` 与 SimSun 16px 双语菜单（`889` 字形、0 缺字）。
* 3 款主板均同步内置包含 `FM25W128` 等颗粒定义的 `fparts.txt`、Windows/DOS 一键刷写脚本与 `WIN10_11_MCUPDATE_TOGGLE.bat`，并已加入 CI Release 构建工作流。

> **老用户重刷建议**：以上 3 款为全新适配主板（当前状态为 `⚠️ 未实机测试`），刷前请先备份原厂固件并优先使用 `*_BIOS_ONLY.bat` 仅刷写 8 MB BIOS 区域。

---

## 2026-12-13

### 🔧 全仓 16 款主板补齐 `$SPF` 静态缓存中的 `内存时序与电压手动调节`（`Form 0x0081`）入口并升级 `-v5.2`

- **覆盖范围（共 16 款主板 / 34 个固件镜像）**：
  - **华南**：`Huananzhi-X99-AD3`、`Huananzhi-X99-F8D-V2.0`
  - **精粤**：`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`、`Jingyue-X99M-PLUS-D3-V4.0`、`Jingyue-X99M-PLUS-D3-V4.1`、`Jingyue-X99M-PLUS-D4-V4.1`
  - **劲鲨**：`Jingsha-X99-8D3`、`Jingsha-X99-D8I-PLUS`、`Jingsha-X99-V1.0`
  - **科脑**：`Koenao-X99-D3M4`、`Koenao-X99-EV3`、`Koenao-X99-EV3-V2.0`、`Koenao-X99D4M4`、`Koenao-ZX-X99D3-V2.0`、`Koenao-ZX-X99D3-V2.0-X99D3201`
  - **`HSGM-X99-PF7`**：`PF7ZH` / `PF7ZH_DEF` / `PF7ZH_NATIVE` / `PF7ZH_NATIVE_DEF`
- **问题根因与底层修复**：
  - 当 `$SPF`（`FE612B72`）`IfrInfo` 记录的 `Platform` FormSet 长度与 `Platform`（`ABBCE13D`）一致时，`AMITSE`（`B1DA0ADF`）会直接命中静态缓存快速路径渲染菜单而不再重解析 IFR。上述 15 款主板此前在 `Platform` IFR 已挂载 `Form 0x0081` 入口且同步了 `IfrInfo` 长度，但 `$SPF` 的 `Page Form 0x0004`（`内存配置`）缺少对应的 `CONTROL_INFO`，且 `Page Form 0x0081` 的 `PageParentID` 仍指向 `Page Form 0x0001`，导致进入 `内存配置` 后不显示 `内存时序与电压手动调节`（此前社区反馈中部分 `ZX-X99D3 V2.0`、`X99D4M4` 与精粤 `TI D3/D4 PLUS` 未见时序调节即源于此）。
  - **15 款受 `$SPF` 缓存影响的主板**：在 `$SPF` 的 `Page Form 0x0004` 中按 IFR 顺序插入 `Form 0x0081` `CONTROL_INFO`（`0x40 B`），并将 `Page Form 0x0081` 的 `PageParentID` 修正为 `Page Form 0x0004`；其中 `Jingsha-X99-8D3` 与 `Jingsha-X99-V1.0` 同步消除 `0x0C7B -> 0x2852` `QuestionId` 冲突，`Jingsha-X99-8D3` 同步修正 `Form 0x1C` 失效 `ControlPtr`（`0x32833 -> 0x32842`），`Koenao-X99-D3M4` 同步挂载已有 `0x2163D` `REF`（`QID=0x2FFF`）。
  - **`HSGM-X99-PF7`**：在 `Platform` IFR 补入 `Form 0x0081` 的 15 字节 `EFI_IFR_REF`（保持外层 `DXE_DEPEX` 完整）、平移后续 `$SPF` `ControlPtr` 并更新 `IfrInfo`（`207024 -> 207039`），同时补齐 `$SPF` `CONTROL_INFO` 与 `PageParentID`。
  - **品牌标识与验证门禁**：上述 16 款主板（含 `F8D-V2.0` / `EV3-V2.0` `src/SnowModBrandDxe.efi`）统一升级 `SnowModBrandDxe` 至 **`-v5.2` (`12/13/2026`)**；仓库 `audit_convergence.py`、`converge_roms.py` 与 `x99_rom_inspect.py` 同步收紧 `$SPF` 菜单树、父页面、QID 唯一性与指针一致性门禁。
- **给老用户的建议**：已刷过上述主板旧版魔改 BIOS 但未看到时序/电压子菜单的用户，直接用对应套件中的 `*_BIOS_ONLY.bat` 刷新 8MB BIOS 区域即可（无需重写 ME）；进入 BIOS **`内存配置` → `内存时序与电压手动调节`** 后，将 **`DIMM 配置文件`（`DIMM profile`）** 从 `禁用`（`Disabled`）切为 `MANUAL` 即可展开全部时序与电压选项，`CPU-Z` 中 BIOS 日期/版本显示 `12/13/2026` / `-v5.2` 即为新版。

### 🛠️ 板卡专项修复：精粤 X99M-H D3 刷后不点亮 & 巨械师 X99-K9 批次防跨刷
- **[精粤 X99M-H D3](Jingyue-X99M-H-D3/README.md)（刷后通电不点亮）**：`PciBus`（`3C1DE39F`）解压流内第 2 个内部节（`0x10f44..0x10f56`）未按 4 字节对齐，补齐 2 字节填充后重新封装 LZMA FFS；同时还原原厂 `0xFFD000..0xFFD00F` 字节、将 `FIT[4]` 空条目标准化为 `0xFF`，`UEFIExtract` 解析告警清零。重新导出甜点预设版 / `_DEF` × 16MB / 8MB 共 4 个镜像并更新校验值，修正刷写脚本残留的 `HUANANZHI X99-QD4` 型号文案。已不点亮的板请用编程器整片写入 16MB `.ROM` 后断电清 CMOS。
- **[巨械师 X99-K9](Juxieshi-X99-K9/README.md)（刷后无反应 / 黑屏）**：本固件仅适用 **V5.2（C612 南桥 / SPS 3.1.3.72 / `X9XK9008` / 2025-05-05 / 16MB SPI）**，同名 B85/H81/Q87 桌面南桥或 V1/V2 老批次严禁跨刷；已写入 README 与两个刷写脚本（`$NoticeLines` + `PcbCheckNote`），清除残留 `HUANANZHI X99-QD4` 文案，并注明编程器夹子只能整片写 16MB `.ROM`（严禁夹写 `_8M.bin`）。
- **全仓清理刷写脚本模板残留**：另有 10 款主板（`Aigo-X99-D3MAX`、`Angxun-X99-P3`、`Angxun-X99M-DM3-V3.2`、`Huananzhi-X99-AD3-V3.0`、`Huananzhi-X99-CD4-GAMING`、`Huananzhi-X99-T8-V2.0`、`Jingsha-X99-V1.0`、`Jingyue-X99M-GAMING-D4`、`Jingyue-X99M-PLUS-D4-V4.1`、`Juxieshi-F-X9D-D4`）的 `FLASH_WINDOWS_*_BIOS_ONLY.bat` 英文提示残留 `Built for HUANANZHI X99-QD4 V1.0 (H81X9903)`，已统一改为各板真实型号与 `$FID`。

### ✅ 社区实测同步（B 站 BV1mQCqz5ExC 7 款新晋已实测）& `fparts.txt` 补齐 `FM25W128`
- **新增 7 款主板晋级 `✅ 社区已实测`（B 站视频 [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) 评论区统计）**：
  - **[精粤 X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**（[肆肆幺零](https://space.bilibili.com/393610056)：关闭内核隔离并补加 `FM25W128` 解决 Error 103 后刷入成功，`E5-2696 v3` `IA -70 / CLR -50` AIDA64 全核 `3.5GHz` 稳定）；
  - **[精粤 X99M-PLUS D3 V3.1 / V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**（Destroy毁海：V3.1/V4.0 `X9MP2004` 六相供电四通道 DDR3 可正常超内存；本心依旧在：V3.1 正常刷入并跑 FPU）；
  - **[华南金牌 X99-T8 GAMING V6.0](Huananzhi-X99-T8-V6.0/README.md)**（z栎樗z：套件刷入成功，除主板故障灯/数码管不亮外其余功能全部正常）；
  - **[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**（米咻丶、新时代的废弃物、起笔就很愁 共 3 人反馈刷入正常，ReBAR 已启用）；
  - **[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)**（大西瓜没你甜：8M 甜点预设版 `JX9D3205` 刷入正常使用；另注明个别批次反馈未见内存时序调节或 BIOS 乱码）；
  - **[科脑 X99D4M4](Koenao-X99D4M4/README.md)**（激棍浩克：Windows 工具刷入运行正常；另注明部分配置反馈黑屏/无时序调节，无 GOP 显卡请用 `_DEF`）；
  - **[科脑 X99-EV3](Koenao-X99-EV3/README.md)**（梅麗阿泰斯：老版 `ZX-99EV3 V1.31` 刷入 `X99-EV3 V1.51` 运行正常）。
- **已实测主板复测打卡（3 款）**：
  - **[昂迅 X99-XD3](Angxun-X99-XD3/README.md)**（魔力小鱼人、我的一切呢、柳橙飞 共 3 人反馈刷入成功，其中 `E5-2698B v3` `IA -60 / Ring -30` 正常使用）；
  - **[精粤 X99-TI D3 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)**（评论不存在ljbz：内存超频/时序正常，SA 降压已生效）；
  - **[华南金牌 X99-AD3](Huananzhi-X99-AD3/README.md)**（修理锅的钢：十相供电版已进入 Win11，HD7850/P104 受显卡限制未开 ReBAR）及 [X99-TF V3.0](Huananzhi-X99-TF-V3.0/README.md)（DPP8425：40HX 矿卡外其余功能正常）。
- **全仓补齐 13 个 `fparts.txt` 的 `FM25W128` 等 16MB 芯片定义**：向此前未包含 `FM25W128` 的 13 个主板目录 `fparts.txt`（含 `Jingyue-X99M-GAMING-D3-ARGB`、`Koenao-X99-D3M4`、`Huananzhi-X99-TF-V3.0`、`Huananzhi-X99-AD3` 等）统一补充 `FM25W128, 0xA12818, 0x8000000, 0x1000, 0x20, 64, 0` 等 16MB SPI 芯片条目，避免 FPT 刷写报 `Error 103`。

### 🔧 昂迅 `Angxun-X99M-DM3-V3.2`（H81 芯片组）恢复原厂 `PpmInitialize`、新增单变量排查包与刷写提示修正
- **恢复原厂未改动 `PpmInitialize (3FFCAE95)`（对齐 `X99-QD4` H81 / `Koenao-X99D4M4`）**：针对实机反馈刷后重启黑屏，将 [`Angxun-X99M-DM3-V3.2`](Angxun-X99M-DM3-V3.2/README.md) 加入 `ORIG_PPM_BOARDS` 白名单，移除 `PpmInitialize` 三点补丁并恢复与 `bak/X9DM3008.bin` 逐字节一致的原厂 `PpmInitialize`（保留 `A134C001` v5.1、`A134S3Pei`、原生 ReBAR、隐藏超频菜单解锁与双语字库），`SnowModBrandDxe` 递增至 **`SnowMod-AXDM311-v5.1`**（`12/13/2026`）。
- **新增无 `A134S3Pei` 单变量对比排查镜像（`diag/`）**：基于 `AXDM3ZH_DEF` 生成 [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](Angxun-X99M-DM3-V3.2/diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) / `_8M.bin`（仅移除 `FV[2]` 内的 `A134S3Pei`，其余区域与 `AXDM3ZH_DEF` 100% 一致），供已黑屏用户使用**编程器**二分定位问题。
- **修正脚本与文档同步**：修正 `FLASH_WINDOWS_AXDM3_BIOS_ONLY.bat` 内第 45 行残留的 `HUANANZHI X99-QD4` 英文提示，同步更新 `common/boards.json`、`docs/CONVERGENCE_MATRIX.md` 与 GitHub Release `X99M-DM3-V3.2`。
- **更新建议**：未遇到异常的用户无需重复折腾；若此前刷后重启黑屏，请使用**编程器**整片写入新版 `AXDM3ZH_DEF.ROM`（或 `AXDM3ZH.ROM`，现代 UEFI 显卡用）后断电清 CMOS，若仍异常再对比刷入 `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`。

---

## 2026-12-12

### ⚡ 全仓 45 款主板统一升级 `v5.1`：S3 唤醒保活、PL1 `Tau` / `SVID` 控制、全系收敛 `v5.1` 与 `PL1/PL2 = Auto`
- **默认 `PL1 / PL2` 恢复与原厂一致的 `Auto`（按 CPU 出厂熔丝 TDP 运行）**：[`common/src/A134C001.c`](common/src/A134C001.c) 与 [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) 不再在 `Auto`（`0`）时强写 `205W / 230W`，改为读取 `MSR 0x614[14:0]` 按 CPU 出厂熔丝 TDP（`1.0x / 1.2x`）运行；仅当用户在 BIOS 中手动指定瓦数时写入并钳位（`≤300W / ≤350W` 且 `PL2 ≥ PL1`）。同步更新各板 `Platform` IFR 帮助文案与 `tools/SNOWMOD_DIAG.bat` 位掩码解码表（`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`）。
- **全仓 45 款主板收敛为单一 `v5.1`（移除 7 款经典板多版本分支）**：此前保留 Classic `A134C001` 与可选 `*_V5` 的 7 款已获社区验证主板（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）统一直接升级至 **`v5.1`** 并移除冗余 `*_V5` 变体及批处理菜单选项（其中 `X99-QD4` 与 `Koenao-X99D4M4` 保留原厂 `PpmInitialize` 以确保硬件兼容性）。
- **双路驱动 `X99MpAll.c` 补齐 `Tau` 镜像**：[`common/src/X99MpAll.c`](common/src/X99MpAll.c) 同步 Socket 1 的 `PCU CSR 0x0A0040E8` 时，连同 `MSR 0x610[23:17]` 的 `Tau` 位段一并镜像写入，避免双路第 2 颗 CPU CSR 丢失 PL1 时间窗口。
- **全仓 S3 唤醒全状态恢复（[`common/src/A134S3Pei.c`](common/src/A134S3Pei.c)）**：在全部 **45 款主板**（含 `_DEF` 伴随版）的 `FV[2]` 末尾空闲 `PAD` 槽位（`VTF` 之前，按 XIP 基址精确重定位且保持 `17088572` 微码、`FIT` 与 `VTF` 偏移零变动）注入 32 位 PEI 驱动 `A134S3Pei`（`A134C001-0002-...`）。当 `BootMode == BOOT_ON_S3_RESUME (0x11)` 时，在 `S3Resume2Pei` / SMM 锁定 `OC_LOCK` 前自动恢复 `MSR 0x1AD/1AE/1AF`、`MSR 0x620`、`MSR 0x150`（IA/CLR/SA 负压与 SVID）及 `MSR 0x610` / PCU CSR `0xE8/0xEC`；在所有 `Setup` IFR 原生提供 `S3 (挂起到内存)` 选项的甜点预设版同步四重存储默认开启 S3（原厂 IFR 仅含 `禁用挂起` 的主板保持原偏移零误改）。
- **恢复 `长期功耗时间窗口`（`PL1 Tau`）与 `SVID 调压通信支持` 直控**：`A134C001` 与 `A134S3Pei` 通过 `EncodeTau7()` 与 `ApplySvidConfig()` 覆盖全仓 5 套 `IntelSetup` 偏移模板（`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`），已在 `X99-TF V3.0 + E5-2696 v3` 实机验证 S3 唤醒保活与 `56s` 窗口生效。
- **全仓统一品牌升级至 `-v5.1`（`12/12/2026`）**：全部 45 款主板 `SnowModBrandDxe` 统一升级至 `-v5.1` 与 `12/12/2026`，并同步刷新 `common/boards.json`、`docs/CONVERGENCE_MATRIX.md` 及全仓 README MD5/SHA-256 校验表。

> [!CAUTION]
> **供电安全警告**：`v5.1` 修复 PL1 时间窗口后，手动拉高 PL1/PL2 或拉长 PL1 时间（如 `56s`）可让 FPU/AVX2 满载频率显著提高、功耗大幅上升（如 E5-2696 v3 单烤 FPU 可达 ~237W 且升温极快）。**供电散热较弱、无风道或 MOS 管已老化的 X99 主板严禁盲目拉高功耗、拉长时间或关闭 SVID 长时间烤机，否则有烧供电风险**（建议风冷/老板保持默认 `Auto` / `1s` 窗口或手动限低功耗）。

---

## 2026-12-11

### 🔧 核心固件收敛与修复
- **修复 `A134C001` v5 的 `MSR 0x620` 动态北桥字节序缺陷**：全部 **38 款 `v5` 主镜像**、`_DEF` 伴随镜像及 **7 个可选 `*_V5` 镜像**统一升级为修复 `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` 后的 C 编译版 `v5-C`（含 `Soyo-X99E-D3` 独立 `SoyoA134Dig` 诊断变量，以及 6 款早期 `v5-early` 升级）。
- **统一 `PpmInitialize` 功耗墙解耦补丁与 PE 校验和**：全部 38 款 `v5` 主镜像与 7 个可选 `*_V5` 镜像统一应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`；7 款已验证 Classic 主镜像保持原厂 `PpmInitialize` 与经典 `A134C001`。
- **全系 45 款主板活跃 NVRAM 同步**：核对并同步全部活跃 `FV0/FV1` 的 `StdDefaults` 与 `Setup`/`IntelSetup` 尾节点，首刷即生效，降低清 CMOS 依赖；完整审计矩阵见 [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)。

### 🆕 新增主板、工具与文档
- 新增 **[华南金牌 X99-F8D V2.0 双路](Huananzhi-X99-F8D-V2.0/README.md)**（双路 `F8dv2MpAll` 同步 + 同源移植 `F8DV311` 原生 ReBAR，关联 [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)）。
- 新增 **[科脑 ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)**（`$FID = 99EV3408`，原生 ReBAR + 全套 `SimSun 16px` 字库，关联 [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)）。
- 新增 Windows 免 UEFI Shell 运行态诊断脚本 [`tools/运行态诊断.bat`](tools/运行态诊断.bat)（原 `SNOWMOD_DIAG.bat`），并补充科脑 `X99-EV3 V1.23` 诊断排查与昂迅 `X99-XD3` ReBAR 兼容性说明（关联 [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)、[#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)）。
- 在 [README.md](README.md#power-limit-deep-dive) 新增「E5 熔丝功耗墙、动态北桥与社区“一键鸡血”对比」深度原理说明。

> [!IMPORTANT]
> **老用户是否需要重刷？**
> - **使用 `v5` 主镜像（38 款主板，含 `X99-TF V3R`、`AD3 V3.0` 及全部未实机测试主板）或可选 `*_V5` 镜像的用户**：**建议按需下载最新套件重刷 8MB BIOS 区（`*_BIOS_ONLY.bat`）**，以获取 `MSR 0x620` 动态北桥修复、`PpmInitialize` 统一补丁与活跃 NVRAM 同步。
> - **使用 7 款已验证 Classic 主镜像**（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）**且当前运行稳定的用户**：**无需重刷**。

---

## 2026-12-10

- 新增 **[科脑 ZX-X99D3 V2.0（`X99D3201`）](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)**（关联 [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)），并同步其活跃 `FV[1]` NVAR 尾节点升级至 `V11`。
- 新增 **[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** 与 **[昂迅 X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**。
- 规范目录命名：`Kingbox-X99-Ultra-D3`。

---

## 2026-12-09

- 新增 **[科脑 X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)**（基于 `GHX99014` 基底），并修复 `FV_MAIN` PAD FFS 头与 Guided LZMA `ProcessingRequired` 标志。
- 标记 **[华南金牌 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** 为 `✅ 社区已实测`，补全 `X99-TF V6.0` 文件并同步全仓主板数量统计。

---

## 2026-12-08

- 批量新增 **12 款主板**：[华南 X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md)、[华南 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)、[华南 X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md)、[精粤 X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md)、[精粤 X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md)、[精粤 X99M-H D3](Jingyue-X99M-H-D3/README.md)、[昂迅 X99-P3](Angxun-X99-P3-V5.23/README.md)、[昂迅 X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md)、[机械师 X99-K9](Juxieshi-X99-K9/README.md)、[机械师 F-X9D D4](Juxieshi-F-X9D-D4/README.md)、[爱国者 X99-D3MAX](Aigo-X99-D3MAX/README.md)、[劲鲨 X99 V1.0](Jingsha-X99-V1.0/README.md)。
- 将 10 款未实机测试主板升级至 `A134C001` v5，并为已验证主板额外提供可选 `*_V5` 镜像。
- 标记 **[华南 X99-AD3](Huananzhi-X99-AD3/README.md)** 与 **[精粤 X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** 为 `✅ 社区已实测`；补充 **[精粤 X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)** D4 兼容性说明。
- 重构首页按品牌分表展示，接入玩家实测打卡入口、官网门户自动同步（`.github/workflows/notify-portal.yml`）与深浅自适应品牌 Logo，并归档早期非原生 ReBAR 版 `Huananzhi-X99-TF-V3.0`。

---

## 2026-12-07

- 全系新增 **`_DEF` 原版默认伴随版**（`*_DEF.ROM` / `*_DEF_8M.bin`），完整保留魔改功能但默认开启 CSM，解决无 UEFI GOP 老显卡黑屏问题；**[华南 X99-TF V3R](Huananzhi-X99-TF-V3.0/README.md)** 升级至 `SnowMod v5`。
- 新增 **[梅捷 Soyo X99E-D3](Soyo-X99E-D3/README.md)**（含 `_DEF` 变体）。
- **[华南 X99-QD4](Huananzhi-X99-QD4-V1.0/README.md)** 切回原厂 `PpmInitialize` + 经典 `A134C001`（`SnowMod-QD4-12`）并标记为 `✅ 社区已实测`。
- 修复科脑 `X99-EV3` 四重存储 CSM / UEFI OpROM 默认值同步；全面升级 Windows 刷写与微码切换 `.bat` 脚本交互界面，并重构各主板文档。

---

## 2026-12-06

- 新增 **[华南 X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**、**[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)** 与 **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**。
- 为 **[HSGM X99-PF7](HSGM-X99-PF7/README.md)** 新增原生 `PciBus` ReBAR 变体 `PF7ZH_NATIVE`。
- 全系优化中英对照翻译与校验值同步；修复 `X99-AD3` 内存时序菜单跳转（`FormId 0x0081`）、绑定 `X99-QD4` ReBAR 开关至 `Above 4G Decoding`，并同步 8 款主板 AMITSE `$SPF` 默认值。

---

## 2026-12-04 ～ 2026-12-05

- 新增 **[华南 X99-QD4 V1.0](Huananzhi-X99-QD4-V1.0/README.md)**、**[精粤 X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**、**[昂迅 X99-DD41 V1.0（双路）](Angxun-X99-DD41-V1.0/README.md)**、**[昂迅 X99-P8D3](Angxun-X99-P8D3/README.md)**、**[华南 X99-BD3](Huananzhi-X99-BD3/README.md)**、**[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**、**[劲鲨 X99-8D3（双路）](Jingsha-X99-8D3/README.md)**、**[劲鲨 X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**。
- 修复 `D4M4`、`X99M-PLUS D4` 与 `8D3-2.5G` 固件的 LZMA 未压缩大小头字段。

---

## 2026-12-02 ～ 2026-12-03

- 仓库正式更名为 **Snow X99（SnowMod-X99BIOS）**，全系接入统一品牌标识、SMBIOS DXE 与开机 Logo；统一 `Envinda → KOENAO`（科脑）命名。
- 新增 **[精粤 X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**；强制统一所有 Windows `.bat` 与 `fparts.txt` 为 CRLF 换行。
