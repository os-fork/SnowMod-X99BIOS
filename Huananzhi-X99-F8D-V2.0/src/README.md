# Huananzhi X99-F8D V2.0 (`F8DV27`) DXE 驱动源码说明

本目录包含 `Huananzhi-X99-F8D-V2.0` 定制固件注入的三枚 DXE 驱动源码与编译产物：

| 模块 | FFS GUID | 功能 | 诊断变量 / 备注 |
|---|---|---|---|
| [`A134C001.c`](A134C001.c) → `A134C001.efi` | `A134C001-0001-4C34-9A00-000000000001` | v5 全动态单路首包（Socket 0）E5 v3 鸡血 + IA/CLR/SA 三路负压 + PL1/PL2 `MSR 0x610` & PCU CSR 镜像 | `F8dv2A134Dig`（`INTEL_SETUP_SIZE = 0x17CB`） |
| [`F8dv2MpAll.c`](F8dv2MpAll.c) → `F8dv2MpAll.efi` | `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E` | 双路伴随同步驱动，通过 `EFI_MP_SERVICES_PROTOCOL`（`…3D08` / `…3C08`）与 `EFI_CPU_CSR_ACCESS_PROTOCOL` 将 Socket 0 配置镜像至 Socket 1 | `F8dv2Dig`（正常双路 `0x11`）& `F8dv2Log` |
| [`SnowModBrandDxe.c`](SnowModBrandDxe.c) → `SnowModBrandDxe.efi` | `5A90D301-99B1-4C53-A100-536E6F774D6F` | `ReadyToBoot` 阶段更新 SMBIOS Type 0/1/2(仅 Version)/11 品牌标识 | 保留 `HUANANZHI / X99-F8D` 静态 DMI |

## 实测 `IntelSetup` 偏移（`DataSize = 0x17CB`）

与同系 `X99-F8` 完全一致的 `IntelSetup` 结构：
- `OverClocking Feature`：`0x161E`（1B）
- `Overclocking Lock`：`0x13DC`（1B，反向逻辑 `1 = Disable`）
- `Core Max OC Ratio`：`0x1640`（1B）
- `Core Voltage Offset` / `Prefix`：`0x1644`（2B）/ `0x1646`（1B，`1 = [-]`）
- `CLR Max OC Ratio` / `CLR Min Ratio`：`0x167B`（1B）/ `0x17A7`（1B）
- `CLR Voltage Offset` / `Prefix`：`0x167F`（2B）/ `0x1681`（1B，`1 = [-]`）
- `Uncore Voltage Offset` / `Prefix`：`0x1684`（2B）/ `0x1686`（1B，`1 = [-]`）
- `Long Pwr Limit Ovrd` / `Long Dur Pwr Limit`：`0x13B7`（1B）/ `0x13B5`（2B）
- `Short Dur Pwr Limit En` / `Short Dur Pwr Limit`：`0x13BB`（1B）/ `0x13BC`（2B）
