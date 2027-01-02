# SnowMod-X99BIOS 公共 DXE 驱动源码与单板清单中心 (`common/`)

本目录集中托管全仓库 117 款 X99 主板共用的 DXE 驱动源码与统一单板清单配置，配合 [`tools/`](../../tools/) 自动化构建与审计管线使用。

## 一、文件清单

| 文件 | 说明 |
|---|---|
| [`A134C001.c`](A134C001.c) | 集中参数化 `A134C001` v5.6（RC9，已覆盖全仓 114 标准板 + 2 编程器板共 116 款主板，实机冷启 `TFV30A134Dg = 0x00041BAE`）主引擎源码（支持全部 `IntelSetup` 偏移模板、动态配置 `SNOWMOD_DYNAMIC_CFG` 与自定义诊断变量名 `/DDIAG_VAR_NAME`；包含 `ocBins == 7` 不锁倍频 U 倍频生效 `ApplyTurbo(s, 0)`、`OC_LOCK` 安全跳过、224B `SmPerfSnap` + **168B `SmPwrSnap v2`** + `EndOfDxe` 无条件只读遥测、`SmPerfMode` 性能模式支持、16-bit `OFF_PL1_TIME_WIN` (`Tau`) 读宽与越界校验、`MSR 0x601` PP0 电流限制与 `<= 1000 mV` 负压防溢出保护、`OFF_PL1_EN=1 + Auto` 自动走 `1.2x/1.4x TDP`（`OFF_PL1_EN=0` 保 `1.0x/1.2x TDP`）、`MSR 0x620` `[6:0]=MAX/[14:8]=MIN` 编码，以及 Haswell-EP 禁用 SVID 收到 `CC=0x07`（`OC_MB_REBOOT_REQUIRED`）时的**单次防死循环自动热复位**（`SmSvidRst` NV 守卫写后回读校验 + 延迟分支跳过 `OC_LOCK` 并独立注册 `EndOfDxe` + `ResetSystem(EfiResetWarm)` + `DIAG_SVID_RST = 0x00040000`）） |
| [`A134S3Pei.c`](A134S3Pei.c) | 32 位 IA32 XIP S3 唤醒恢复驱动 `v5.6`（恢复 `0x1AD..0x1AF`（`ocBins == 7` 不置位 `0x1AF[63]`）、`MSR 0x620`、`MSR 0x150` 三路负压与 SVID、`MSR 0x601` PP0 电流限制及 `MSR 0x610` / PCU PCI `0xE8/0xEC` 功耗墙（`e8 != 0xFFFFFFFFU`）与 16-bit `Tau`） |
| [`X99MpAll.c`](X99MpAll.c) | 集中参数化双路 Socket 1 伴随同步驱动源码 `v5.6`（覆盖全仓 12 款双路标准板与 `Supermicro-X10DRi`；同步 Socket 1 `MSR 0x1AD..0x1AF/0x620/0x610/0x601(<=2040)` 与 PCU CSR `0x0A0040E8/EC` 功耗墙及 `Tau`，强化 `OC_LOCK` 与 `SmPerfMode` 同步） |
| [`SnowModBrandDxe.c`](SnowModBrandDxe.c) | 集中参数化 SMBIOS 品牌印记驱动（支持 `/DBRAND_*` 宏注入 Type 0 / Type 1 / Type 2 Version / Type 11） |
| [`SnowModGopLogoDxe.c`](SnowModGopLogoDxe.c) + [`snowmod_logo_492x400.h`](snowmod_logo_492x400.h) | 低耦合自适应高分开机 Logo 驱动（`snowmod_logo_492x400.h` 已同步至新版极简 `SnowMod` 品牌 Logo `brand_logo.bmp` 无损居中裁切；动态将 `EFI_EDID_ACTIVE_PROTOCOL` 同步至物理 GOP 最高模式 + `EFI_OEM_BADGING_PROTOCOL` 按屏高 18.5% 整数盒式下采样渲染，不动 `AMITSE` 任何字节） |
| [`chkstk.asm`](chkstk.asm) | 修正后的 x64 `__chkstk` 栈探测汇编（先比较后减防无符号下溢） |
| [`../boards.json`](../boards.json) | 全 117 款主板单一事实清单（记录 `$FID`、`IntelSetup`/`Setup` 偏移、ReBAR 路径、微码清理策略、`PpmInitialize` 策略、品牌字段、刷写前置校验规则） |

## 二、集中构建示例

直接通过 [`tools/board_pipeline.py`](../../tools/board_pipeline.py) 驱动编译、FFS 封装重定位、四重默认同步与全套静态校验：

```powershell
# 验证全部 114 款标准主板清单与镜像静态一致性
python tools/board_pipeline.py verify-all

# 为指定主板编译 DXE 驱动产物（输出至临时/构建目录或指定目录）
python tools/board_pipeline.py build-drivers --board Jingsha-X99-V1.0

# 生成全部主板的 board.json 和适用的 一键刷写BIOS.bat
python tools/board_pipeline.py gen-flash-scripts
```
