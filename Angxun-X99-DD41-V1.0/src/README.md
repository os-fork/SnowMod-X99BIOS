# X99-DD41 双路驱动源码（`A134C001` / `Dd41MpAll` / `SnowModBrandDxe`）

本目录存放已合入正式镜像 `../DD41ZH_8M.bin` 与 `../DD41ZH.ROM` 的 DXE 驱动源码与编译产物。

| 文件 | 说明 |
|---|---|
| `A134C001.c` / `A134C001.efi` | 全动态鸡血 + IA/CLR/SA 三路负压主引擎（GUID `A134C001-0001-4C34-9A00-000000000001`） |
| `Dd41MpAll.c` / `Dd41MpAll.efi` | 双路 Socket 1 同步伴随驱动（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`） |
| `SnowModBrandDxe.c` / `SnowModBrandDxe.efi` | SMBIOS 品牌印记驱动（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`） |
| `chkstk.asm` | 修正后的 x64 `__chkstk`（先比较后减，防无符号下溢） |
| `build.bat` | MSVC 2022 BuildTools 一键编译脚本 |

## 一、本固件 `IntelSetup` 实测布局（`DataSize = 0x17EC`）

三个驱动共用同一套偏移，全部由 `Platform` (`ABBCE13D`) IFR 表单包实测：

```text
0x163F OverClocking Feature    OneOf   Size 8      总开关（1 = Enabled）
0x13FD Overclocking Lock       OneOf   Size 8      反向逻辑（1 = Disable）
0x1661 Core Max OC Ratio       Numeric Size 8
0x1665 Core Voltage Offset     Numeric Size 16
0x1667 Core Offset Prefix      OneOf   Size 8      （1 = [-]）
0x169C CLR Max OC Ratio        Numeric Size 8
0x16A0 CLR Voltage Offset      Numeric Size 16
0x16A2 CLR Offset Prefix       OneOf   Size 8
0x16A5 Uncore Voltage Offset   Numeric Size 16
0x16A7 Uncore Offset Prefix    OneOf   Size 8
0x17C8 CLR Min Ratio           Numeric Size 8
0x13D6 Long Dur Pwr Limit      Numeric Size 16     PL1
0x13D8 Long Pwr Limit Ovrd     OneOf   Size 8
0x13DC Short Dur Pwr Limit En  OneOf   Size 8      PL2 使能
0x13DD Short Dur Pwr Limit     Numeric Size 16     PL2
```

## 二、为什么需要 `Dd41MpAll`

`A134C001` 是 BSP-only 实现：它不调用 `EFI_MP_SERVICES_PROTOCOL`，`wrmsr` 只在启动核心（Socket 0）上执行。
因此双路 X99-DD41 上 Socket 1 的 `0x150` / `0x1AD..0x1AF` / `0x620` / `0x610` / `0x194` 需要由 `Dd41MpAll` 补齐。

### 关键：本固件的 MP Services GUID 与 EDK2 上游不同

| 来源 | GUID |
|---|---|
| EDK2 上游 `EFI_MP_SERVICES_PROTOCOL` | `{3FDDA605-A76E-4F46-AD29-12F4531B3C08}` |
| **本固件实际使用（AMI）** | `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}` |

`audit_dxe_driver.py scan-mp` 在 `bak/X9D41005.bin` 上实测：`…3D08` **16 处**（含 `CpuDxe` DEPEX），`…3C08` **0 处**。
驱动采用**双 GUID 探测**（先 `…3D08`、失败回退 `…3C08`），并对两者都注册 `RegisterProtocolNotify`；
若只硬编码 `…3C08`，`LocateProtocol` 必然返回 `EFI_NOT_FOUND`，驱动会在第一道检查处静默退出。

### 执行时机

固件 `PowerMgmt`（`3ffcae95`）会在 BDS 安装 `ExitPmAuth`（`a25f2fcd-…`，早于 `ReadyToBoot`）时于所有插槽锁定
`MSR 0x1AF[63]`、`0x610[63]` 与 `0x194[20]`（`OC_LOCK`）。因此驱动必须在 `A134C001` 之后、`ExitPmAuth` 之前执行：

1. 入口直接尝试双 GUID 探测；未就绪则对两个 GUID 注册 `RegisterProtocolNotify`，于 `CpuDxe` 就绪瞬间同步执行；并保留 `ReadyToBoot` 兜底与终态遥测。
2. `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 判断物理 Package 数；**单路平台（仅 1 个 Package）直接退出，不写任何 MSR**。
3. 读取 `IntelSetup`（`0x17EC` 字节），校验 `OverClocking Feature (0x163F) == 1`，按 `S1.0.10` 定点编码负压偏移。
4. 若为未加载微码的 Haswell-EP（`CPUID == 0x306F2` 且 `MSR 0x8B == 0`），从 BSP 读取已生效的 `0x610` / `0x1AD..0x1AF` / `0x620` / `0x194`。
5. 对每个远端物理插槽只唤醒**首个已启用的 AP**（`StatusFlag & 0x02`）执行一次：
   - 重新下发 `OC_MAILBOX`（`MSR 0x150`）Plane 0 / 2 / 3 负压写命令（邮箱执行后自清零，**不可用 `RDMSR` 快照回放**）；
   - 回放功耗墙、全核睿频、Ring 倍频与 `OC_LOCK`（bit 20）；
   - 另由 BSP 线程经 `EFI_CPU_CSR_ACCESS_PROTOCOL` 对 Socket 1 的 PCU CSR `0x0A0040E8` / `0x0A0040EC` 做 RMW（`0x0A0040EC[31]` 永不置位）。

## 三、诊断变量

VendorGuid 均为 `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`：

| 变量 | 大小 | 含义 |
|---|---|---|
| `Dd41Dig` | 1 字节 | `0x01` 双 GUID 探测失败；`0x02` 单路跳过；`0x03` MP 查询失败；`0x04` `IntelSetup` 不可读/总开关关；`0x05` 无需同步；`0x10+n` 已同步 n 个远端 Package（双路 `0x11`） |
| `Dd41Log` | 结构体 | 阶段、`LockedSkip`、BSP/AP 的 `0x1AD`/`0x610`/`0x194` 前后值、`ReadyToBoot` 终态、Socket 1 CSR `Ec/E8` 与镜像写入标志 |

UEFI Shell 中查看：`dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`。

## 四、构建

```powershell
ml64 /nologo /c /Fochkstk.obj chkstk.asm
cl   /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoA134C001.obj A134C001.c
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB `
     /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE `
     A134C001.obj chkstk.obj /OUT:A134C001.efi
```

`Dd41MpAll.efi`、`SnowModBrandDxe.efi` 同理（后者不需 `chkstk.obj`，为统一仍一起链接）。
或直接执行 `build.bat`（内部调用 `vcvars64.bat`）。

关键构建与 FFS 封装要求：

- `/BASE:0x10000 /FIXED:NO`：避免默认 4 GB 以上 `ImageBase`（`0x180000000`）并生成真实 `.reloc`（`DIR64`）重定位表；
- `/Gs999999` 避免小栈帧函数生成 `__chkstk` 探测调用（`chkstk.asm` 已修正为先比较后减防下溢）；反汇编确认 `.text` 内 `__chkstk` 调用数为 **0**；
- FFS 三段节表 `0x13 DXE_DEPEX` + `0x10 PE32` + `0x15 UI`，`FFS.Size` 为**无尾随 `0xFF`** 的精确长度，槽位在 `FV_MAIN` 内 8 字节对齐。

## 五、校验结果（本版实测）

```text
FFS a134c001-0001-4c34-9a00-000000000001  Size=11354  Sections=['0x13','0x10','0x15']  trailing=0 B
  DXE_DEPEX: PUSH 665e3ff6-… (EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID) ; PUSH 0067835f-… ; AND ; END
  PE32+ ImageBase=0x10000 RelocDir=0x6000[0x10] Subsystem=11(v5.0) chkstk_calls=0
  [PASS]
FFS 425ca10d-e3b7-0a4f-9c3d-5e7a1b2c4d6e  Size=7772   Sections=['0x13','0x10','0x15']  trailing=0 B
  Embedded GUID: AMI(…3D08)=1, EDK2(…3C08)=1, ReadyToBoot=1   [PASS]
FFS 5a90d301-99b1-4c53-a100-536e6f774d6f  Size=4184   Sections=['0x13','0x10','0x15']  trailing=0 B
  DXE_DEPEX: PUSH 03583ff6-… (EFI_SMBIOS_PROTOCOL_GUID) ; END                    [PASS]
```
