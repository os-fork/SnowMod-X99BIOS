# X99-8D3/2.5G 双路 Socket 1 同步驱动（`J8d3MpAll` v5）

本目录存放已合入正式镜像 [`../8D3ZH_8M.bin`](../8D3ZH_8M.bin) 与 [`../8D3ZH.ROM`](../8D3ZH.ROM) 的双路伴随驱动源码。

## 工作原理

主超频解锁驱动 `A134C001`（已升级 v5）仅在启动核心（Socket 0）上执行；在双路精粤 X99-8D3/2.5G 主板上，Socket 1 封装需要同步以下 MSR 与 PCU CSR，才能让双路处理器在全核满载、功耗限制与负压降压下表现一致：

- MSR `0x610`（`TURBO_POWER_LIMIT`：PL1 / PL2 功耗墙）+ Socket 1 PCU CSR `0x0A0040E8/EC`（BSP 线程同步）
- MSR `0x1AD..0x1AF`（`TURBO_RATIO_LIMIT*`：全核睿频倍频限制）
- MSR `0x620`（`UNCORE_RATIO_LIMIT`：Ring/CLR 最小/最大倍频）
- MSR `0x194` bit 20（`FLEX_RATIO.OC_LOCK`：同步核心解锁位状态）
- MSR `0x150` OC Mailbox（Core / CLR / SA 三路独立负压偏移 `cmd 0x11`，`Domain 0`、`Domain 2` 与 `Domain 3` 先以 `0x80000310` 探测）

`J8d3MpAll` v5（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）在 DXE 阶段（`A134C001` 之后、`ExitPmAuth` 锁死之前）及 `ReadyToBoot` 兜底阶段按以下流程在双路处理器上补齐这些写入：

1. 在主板固件使用的 `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（`…3D08`，兼容回退 `…3C08`）上通过 `StartupThisAP` 对每个远端物理封装唤醒首个已启用的核心执行封装级同步。
2. 先读取 `IntelSetup` 变量（`0x17C5` 字节），校验总开关 `OverClocking Feature`（`0x1619`）`== 1`；若设为禁用，则跳过 Socket 1 同步，便于排障回退。
3. 读取 `IntelSetup` 内 `Core Voltage Offset`（`0x163F` / `0x1641`）、`CLR Voltage Offset`（`0x167A` / `0x167C`）与 `SA Voltage Offset`（`0x167F` / `0x1681`），编码 `5–110 mV` 负压（`1/1024 V` 11-bit）并同步两颗 CPU 封装的 MSR、PCU CSR 与 OC Mailbox。
4. 通过 `WriteDiag` / `WriteDiagLog` 将诊断标志写入 NV 变量 `J8d3Dig`（1 字节）与 `J8d3Log`（112 字节：记录阶段、三路编码、Socket 1 CSR 同步与 BSP/Socket 1 写入前后及 `ReadyToBoot` 终态 `0x1AD/0x610/0x194`，VendorGuid `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）：
   - `0x01`：两个 GUID 都探测失败（固件无 MP Services）
   - `0x02`：单路平台 / 仅 1 个 Package（按设计跳过）
   - `0x03`：`GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 失败
   - `0x04`：`IntelSetup` 不可读，或超频总开关为关
   - `0x05`：无需同步（非未锁微码 CPU 且三路负压偏移均为 `0 mV`）
   - `0x10 + n`：**正常**，已在 n 个远端 Package 上完成写入（双路应为 `0x11`）

| 项目 | 值 |
| :--- | :--- |
| 原厂基线 `bak/J9984301.bin` | $FID `J9984301`（`2024-09-20`），已原生集成 PciBus ReBAR |
| `MP_SERVICES` 协议 GUID | `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（兼容回退 `…3C08`） |
| `IntelSetup` 偏移 | 长度 `0x17C5`；总开关 `0x1619`；Core `0x163F`/`0x1641`；CLR `0x167A`/`0x167C`；SA `0x167F`/`0x1681` |

## 文件说明

| 文件 | 说明 |
| :--- | :--- |
| [`J8d3MpAll.c`](J8d3MpAll.c) | 伴随 DXE 驱动独立 C 源码（零 EDK2 头文件依赖） |
| [`chkstk.asm`](chkstk.asm) | NASM x64 `__chkstk` 辅助栈探测汇编（先比较后减栈指针，防止大栈帧下溢） |
| [`J8d3MpAll.efi`](J8d3MpAll.efi) | 已适配 `J9984301` 偏移并重算 PE 校验和的 v5 EFI 二进制（`7,680` 字节，MD5 `3c7b10ffc20e63474af293d773f1a081`） |
| [`pack_ffs.py`](pack_ffs.py) | 幂等 FFS 打包脚本，将 `J8d3MpAll.efi` 封装并注入 `FV_MAIN` 生成 `8D3ZH_8M.bin` 与 `8D3ZH.ROM` |

## 重新编译与打包（Windows / MSVC + NASM + Python 3）

如需重新从源码编译 `J8d3MpAll.efi`（需 VS Build Tools / WDK x64 与 NASM），可在源码目录下运行：

```bat
nasm -f win64 chkstk.asm -o chkstk.obj
cl   /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoJ8d3MpAll.obj J8d3MpAll.c
link /nologo /NODEFAULTLIB /ENTRY:EfiMain /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 ^
     /BASE:0x10000 /FIXED:NO /ALIGN:0x200 /OPT:REF /OPT:ICF /RELEASE ^
     J8d3MpAll.obj chkstk.obj /OUT:J8d3MpAll.efi
python pack_ffs.py
```

### 编译与打包细节

- `/BASE:0x10000 /FIXED:NO`：避免默认 4 GB 以上 `ImageBase`（`0x180000000`）且生成真实 `.reloc`（`DIR64`）重定位表；`/Gs999999` 避免小栈帧函数生成 `__chkstk` 探测调用（同时 [`chkstk.asm`](chkstk.asm) 已修正先比较后减防下溢）；`/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /RELEASE` 生成 `SubsystemVersion 5.0` 与标准 PE 校验和，并保持所有节均有非零 `RawSize`（当前 v5 `J8d3MpAll.efi` 为 `7,680` 字节，MD5 `3c7b10ffc20e63474af293d773f1a081`）。
- 正式镜像 `../8D3ZH_8M.bin` 与 `../8D3ZH.ROM`（及 `_DEF` 伴随版）已封装复合 `0x13 DXE_DEPEX`（`EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID AND gEfiCpuCsrAccessProtocolGuid`）+ `0x10 PE32` + `0x15 UI` 并完成 `audit-ffs` 与 `verify` 校验。

## 验证清单（构建期校验）

- 前 8 MB（IFD / ME）与 [`bak/J9984301.bin`](../bak/J9984301.bin) 逐字节一致
- `FV_MAIN`（224 个 FFS）与 `FV_BB`（63 个 FFS）全部头校验和、LZMA 解压流、16 字节对齐属性及 FV 头校验和（sum = 0）全部通过
- [`pack_ffs.py`](pack_ffs.py) 幂等运行后 `8D3ZH_8M.bin` 与 `8D3ZH.ROM` SHA-256 保持完全一致
