# X99-DD31 双路 Socket 1 同步驱动（`Dd31MpAll`）

本目录存放已合入正式镜像 `../DD31ZH_8M.bin` 与 `../DD31ZH.ROM` 的双路伴随驱动源码。

## 一、为什么需要它

`A134C001-0001-4C34-9A00-000000000001` 是 BSP-only 实现：它不调用 `EFI_MP_SERVICES_PROTOCOL`，
`wrmsr` 只在启动核心（Socket 0）上执行。因此双路 X99-DD31 上 Socket 1 的
`0x150` / `0x1AD..0x1AF` / `0x620` / `0x610` / `0x194` 全部保持原厂值。

`Dd31MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`）在 `ReadyToBoot` 阶段补齐这些写入。

## 二、关键：本固件的 MP Services GUID 与 EDK2 上游不同

这是之前 Socket 1 不生效的真正原因，务必注意：

| 来源 | GUID |
|---|---|
| EDK2 上游 `EFI_MP_SERVICES_PROTOCOL` | `{3FDDA605-A76E-4F46-AD29-12F4531B3C08}` |
| **本固件实际使用** | `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}` |

差异在 `Data4[7]`：`0x3C` vs `0x3D`。固件内实测：

| 镜像 | `…3B3C08` | `…3B3D08` |
|---|---:|---:|
| 原厂 `bak/X9D31005.bin` | 0 | 7 |
| 本版发布镜像 | 1（即本驱动） | 8（7 个固件原有 + 本驱动） |

`CpuDxe` 的 DEPEX 直接写明依赖 `…3B3D08`。

因此驱动**先探测固件原生的 `…3D08`，失败再回退 EDK2 的 `…3C08`**，两种构建都能命中。
若只硬编码 `…3C08`，`LocateProtocol` 必然返回 `EFI_NOT_FOUND`，驱动会在第一道检查处静默退出。

## 三、驱动行为与关键时机

固件 `PowerMgmt`（`3ffcae95`）会在 BDS 安装 `ExitPmAuth`（`a25f2fcd-...`，早于 `ReadyToBoot`）时于所有插槽锁定 `MSR 0x1AF[63]`、`0x610[63]` 与 `0x194[20]`（`OC_LOCK`）。因此驱动必须在 `A134C001` 之后、`ExitPmAuth` 之前执行：

1. 入口直接尝试双 GUID 探测 `EFI_MP_SERVICES_PROTOCOL`；若尚未安装则对 `…3D08` 与 `…3C08` 注册 `RegisterProtocolNotify`，于 `CpuDxe` 就绪瞬间同步执行；并保留 `ReadyToBoot` 兜底与终态遥测。
2. `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 判断物理 Package 数量。
   **单路平台（仅 1 个 Package）直接退出，不写任何 MSR**。
3. 读取 `IntelSetup` 变量（`0x17EC` 字节），校验总开关 `OverClocking Feature`（`0x163F`）`== 1`，
   按与 `A134C001` 一致的 `S1.0.10` 定点算法编码负压偏移。
4. 若为未加载微码的 Haswell-EP（`CPUID == 0x306F2` 且 `MSR 0x8B == 0`），
   从 BSP 读取已生效的 `0x610` / `0x1AD..0x1AF` / `0x620` / `0x194`。
5. 对每个远端物理插槽只唤醒**首个已启用的 AP**执行一次：
   - 重新下发 `OC_MAILBOX`（`MSR 0x150`）Plane 0 / Plane 2 负压写命令
     （邮箱寄存器执行后自清零，不能用 `RDMSR` 快照回放）；
   - 回放功耗墙、全核睿频、Ring 倍频与 `OC_LOCK`（bit 20）。

## 四、诊断变量

驱动会写入 NV 变量 `Dd31Dig`（1 字节）与 `Dd31Log`（96 字节：记录阶段、是否被锁定跳过、BSP 与 Socket 1 写入前后及 `ReadyToBoot` 终态 `0x1AD/0x610/0x194`，VendorGuid `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）：

| 值 | 含义 |
|---|---|
| `0x01` | 两个 GUID 都探测失败（固件无 MP Services） |
| `0x02` | 单路平台 / 仅 1 个 Package（按设计跳过） |
| `0x03` | `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 失败 |
| `0x04` | `IntelSetup` 不可读，或超频总开关为关 |
| `0x05` | 无需同步（非未锁微码 CPU 且负压偏移均为 `0 mV`） |
| `0x10 + n` | **正常**：已在 n 个远端 Package 上完成写入（双路应为 `0x11`） |

在 UEFI Shell 中可用 `dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E` 查看。

## 五、构建

```powershell
ml64 /nologo /c /Fo chkstk.obj chkstk.asm
cl   /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoDd31MpAll.obj Dd31MpAll.c
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB `
     /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE `
     Dd31MpAll.obj chkstk.obj /OUT:Dd31MpAll.efi
python pack_ffs.py
```

关键构建与 FFS 封装要求（已通过反汇编固件 `DxeCore.efi` 与 `CpuDxe` 验证）：

- `/BASE:0x10000 /FIXED:NO`：避免默认 4 GB 以上 `ImageBase`（`0x180000000`）且生成真实 `.reloc`（`DIR64`）重定位表；`/Gs999999` 避免小栈帧函数生成 `__chkstk` 探测调用（同时 `chkstk.asm` 已修正先比较后减防下溢）；`/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /RELEASE` 生成 `SubsystemVersion 5.0` 与标准 PE 校验和，并保持所有节均有非零 `RawSize`（`Dd31MpAll.efi` 为 `6,656` 字节，MD5 `e41c64a52100a5eef15d1325e2a8844a`）。
- 协议 ABI 匹配 `CpuDxe`（`40beab40`）：`EFI_MP_SERVICES_PROTOCOL` 虚函数表包含 `+0x10 StartupAllAPs` 占位（故 `StartupThisAP` 在 `+0x18`、`WhoAmI` 在 `+0x30`），`GetProcessorInfo (+0x08)` 为 3 参数 + 24 字节 `EFI_PROCESSOR_INFORMATION`，AP 启用位为 `StatusFlag & 0x02`。
- `pack_ffs.py` 按固件标准封装三段节表：`0x13 DXE_DEPEX`（依赖 `EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID`）+ `0x10 PE32` + `0x15 UI`（`Dd31MpAll`），`FFS.Size` 写入严格无尾随 `0xFF` 填充的精确长度 `6,732` 字节（`0x1A4C`，槽位 8 字节对齐占 `6,736` 字节，FFS 头校验和 `0xA1`），注入 `FV_MAIN`（8M `0x090000`）`0x3D4E50` 并重算该 FV 头校验和（`0xE11F`），同步生成 `../DD31ZH_8M.bin` 与 `../DD31ZH.ROM`。脚本可重复运行（幂等）。

## 六、校验项

- `A134C001` 模块逐字节未改动
- 前 8 MB（IFD / ME）与 `bak/X9D31005.bin` 逐字节一致
- 312 个 FFS 头校验和、238 个 LZMA 流全部通过
- 相对上一版镜像的差异**仅**落在新增 FFS 区间内（0 字节外溢）

## 七、可选 `v5` 试验版伴随驱动（`Dd31MpAll_v5`）

本目录另附可选 `v5` 试验版伴随驱动 [`Dd31MpAll_v5.c`](Dd31MpAll_v5.c) 与 [`Dd31MpAll_v5.efi`](Dd31MpAll_v5.efi)（`7,680` 字节，MD5 `273f2272f237f37c6701014222c51639`），已合入可选试验镜像 `../DD31ZH_V5_8M.bin` 与 `../DD31ZH_V5.ROM`（**⚠️ 暂未实机测试**，主镜像 `DD31ZH*` 仍保持社区实测版 `Dd31MpAll` 不变）：

- 在 `Dd31MpAll` 基础上新增 **Domain 3 (SA / Uncore)** 负压同步（`0x80000310` 探测后写入 `0x80000311`，`5–110 mV` 仅 `[-]` 负压，复合 DEPEX 绑定 `EFI_VARIABLE_WRITE_ARCH_PROTOCOL AND gEfiCpuCsrAccessProtocolGuid`）。
- 新增 Socket 1 PCU CSR `0x0A0040E8 / 0x0A0040EC`（PL1/PL2）BSP 线程镜像同步，完整保留原厂未改动的 `PpmInitialize`。
