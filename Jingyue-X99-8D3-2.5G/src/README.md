# X99-8D3/2.5G 双路 Socket 1 同步驱动（`J8d3MpAll`）

本目录存放已合入正式镜像 [`../8D3ZH_8M.bin`](../8D3ZH_8M.bin) 与 [`../8D3ZH.ROM`](../8D3ZH.ROM) 的双路伴随驱动源码。

## 工作原理

主超频解锁驱动 `A134C001` 通过 `EFI_MP_SERVICES_PROTOCOL` 或直接寄存器读写对睿频、电压偏移、功耗墙与 Ring 进行设置，但其中 `wrmsr` 仅在启动核心（Socket 0）上执行；在双路精粤 X99-8D3/2.5G 主板上，Socket 1 封装需要同步以下 MSR，才能让双路处理器在全核满载、功耗限制与负压降压下表现一致：

- MSR `0x610`（`TURBO_POWER_LIMIT`：PL1 / PL2 功耗墙）
- MSR `0x1AD..0x1AF`（`TURBO_RATIO_LIMIT*`：全核睿频倍频限制）
- MSR `0x620`（`UNCORE_RATIO_LIMIT`：Ring/CLR 最小/最大倍频）
- MSR `0x194` bit 20（`FLEX_RATIO.OC_LOCK`：同步核心解锁位状态）
- MSR `0x150` OC Mailbox（Core / CLR 独立负压偏移 `cmd 0x11`，`Domain 0` 与 `Domain 2`）

`J8d3MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）在 `ReadyToBoot` 阶段按以下流程在双路处理器上补齐这些写入：

1. 在主板固件使用的 `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（`…3D08`，兼容回退 `…3C08`）上通过 `StartupAllAPs` 枚举所有处理器核，按核心 ID 识别位于 Socket 1 物理封装的逻辑核心执行一次封装级同步。
2. 先读取 `IntelSetup` 变量（`0x17C5` 字节），校验总开关 `OverClocking Feature`（`0x1619`）`== 1`；若设为禁用，则跳过 Socket 1 与 BSP 的超频覆盖写入，便于排障回退。
3. 读取 `IntelSetup` 内 `Core Voltage Offset`（`0x163F` / 符号 `0x1641`）与 `CLR Voltage Offset`（`0x167A` / 符号 `0x167C`），在 `ExitPmAuth` 锁定位允许时，通过 `A134C001` 风格安全逻辑同步两颗 CPU 封装的 MSR 与 OC Mailbox。
4. 通过 `WriteDiag` / `WriteDiagLog` 将诊断标志写入 NV 变量 `J8d3Dig`（1 字节）与 `J8d3Log`（96 字节：记录阶段、是否因锁定跳过、BSP 与 Socket 1 写入前后及 `ReadyToBoot` 终态 `0x1AD/0x610/0x194`，VendorGuid `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）：
   - `0x02`：初始化失败 / 未定位到 `MP_SERVICES`
   - `0x04`：`A134C001` 在 BSP 上被跳过（如 `OverClocking Feature` 关闭或锁定）
   - `0x06`：仅单路（Socket 1 不存在）或 AP 未成功同步
   - `0x07`：`ReadyToBoot` 完成 Socket 0 / Socket 1 同步（若仅写部分或某核失败可结合 `J8d3Log` 排查）

| 项目 | 值 |
| :--- | :--- |
| 原厂基线 `bak/J9984301.bin` | $FID `J9984301`（`2024-09-20`），已原生集成 PciBus ReBAR |
| `MP_SERVICES` 协议 GUID | `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（兼容回退 `…3C08`） |
| `IntelSetup` 偏移 | 长度 `0x17C5`；总开关 `0x1619`；Core `0x163F`/`0x1641`；CLR `0x167A`/`0x167C` |

## 文件说明

| 文件 | 说明 |
| :--- | :--- |
| [`J8d3MpAll.c`](J8d3MpAll.c) | 伴随 DXE 驱动独立 C 源码（零 EDK2 头文件依赖） |
| [`chkstk.asm`](chkstk.asm) | NASM x64 `__chkstk` 辅助栈探测汇编（先比较后减栈指针，防止大栈帧下溢） |
| [`J8d3MpAll.efi`](J8d3MpAll.efi) | 已适配 `J9984301` 偏移并重算 PE 校验和的 EFI 二进制（`6,656` 字节，MD5 `ef47a028c8ddaa62dfd982e475455942`） |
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

- `/BASE:0x10000 /FIXED:NO`：避免默认 4 GB 以上 `ImageBase`（`0x180000000`）且生成真实 `.reloc`（`DIR64`）重定位表；`/Gs999999` 避免小栈帧函数生成 `__chkstk` 探测调用（同时 [`chkstk.asm`](chkstk.asm) 已修正先比较后减防下溢）；`/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /RELEASE` 生成 `SubsystemVersion 5.0` 与标准 PE 校验和，并保持所有节均有非零 `RawSize`（当前 `J8d3MpAll.efi` 为 `6,656` 字节，PE 校验和 `0x0000708D`）。
- [`pack_ffs.py`](pack_ffs.py) 按固件标准封装三段节表：`0x13 DXE_DEPEX`（依赖 `EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID`）+ `0x10 PE32` + `0x15 UI`（`J8d3MpAll`），`FFS.Size` 写入严格无尾随 `0xFF` 填充的精确长度 `6,732` 字节（槽位 8 字节对齐占 `6,736` 字节，FFS 头校验和 `0xA1`），注入 `FV_MAIN`（8M `0x090000`）`0x2EF2B0`（8M `0x37F2B0`）并重算该 FV 头校验和（`0xF143`），同步生成 `../8D3ZH_8M.bin` 与 `../8D3ZH.ROM`。脚本可重复运行（幂等）。

## 验证清单（构建期校验）

- 前 8 MB（IFD / ME）与 [`bak/J9984301.bin`](../bak/J9984301.bin) 逐字节一致
- `FV_MAIN`（224 个 FFS）与 `FV_BB`（63 个 FFS）全部头校验和、LZMA 解压流、16 字节对齐属性及 FV 头校验和（sum = 0）全部通过
- [`pack_ffs.py`](pack_ffs.py) 幂等运行后 `8D3ZH_8M.bin` 与 `8D3ZH.ROM` SHA-256 保持完全一致
