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

## 三、驱动行为

在 `ReadyToBoot` 触发后：

1. 双 GUID 探测 `EFI_MP_SERVICES_PROTOCOL`；都失败则写诊断值 `0x01` 并退出。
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

驱动会写入 NV 变量 `Dd31Dig`、易失变量 `Dd31Now`（VendorGuid `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`，各 1 字节），
并在开机画面直接打印 `Dd31: <tag>=0xXX`（不依赖 NVRAM，无法被变量策略吞掉）：

| 值 | 含义 |
|---|---|
| `0xA0` | **入口点已执行**（驱动被 DXE Core 成功加载，打印 `Dd31:load=0xA0`） |
| `0xB0` | **ReadyToBoot 回调已触发**（打印 `Dd31:r2b=0xB0`） |
| `0x01` | 两个 GUID 都探测失败（固件无 MP Services） |
| `0x02` | 单路平台 / 仅 1 个 Package（按设计跳过） |
| `0x03` | `GetNumberOfProcessors` / `WhoAmI` / `GetProcessorInfo` 失败 |
| `0x04` | `IntelSetup` 不可读，或超频总开关为关 |
| `0x10 + n` | **正常**：已在 n 个远端 Package 上完成写入（双路应为 `0x11`） |
| 其它低字节 | `CreateEventEx` 返回的错误码低字节（打印 `Dd31:evtfail=0xXX`） |

开机时若看到 `Dd31:load=0xA0` 但看不到 `Dd31:r2b=0xB0`，说明驱动已加载但事件未触发；
若两者都没有，说明该 FFS 未被 DXE Core 调度。任一情况下均可用
`dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E` 交叉核对。

## 五、构建

```powershell
ml64 /nologo /c /Fo chkstk.obj chkstk.asm
cl   /nologo /c /O1 /Gs- /kernel /Zl /GS- /D_AMD64_ /Fo Dd31MpAll.obj Dd31MpAll.c
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER /ENTRY:EfiDriverEntry /NODEFAULTLIB `
     /OPT:REF /OPT:ICF Dd31MpAll.obj chkstk.obj /OUT:Dd31MpAll.efi
python pack_ffs.py
```

`pack_ffs.py` 会把 `Dd31MpAll.efi` 打包成 FFS，注入 `FV_BB` 空白区 `0x3D4E50`
（8 字节对齐，FFS 头校验和 `0xD7`），重算 `FV_BB` 头校验和，并同步重新生成
`../DD31ZH_8M.bin` 与 `../DD31ZH.ROM`。脚本可重复运行（幂等）。

## 六、校验项

- `A134C001` 模块逐字节未改动
- 前 8 MB（IFD / ME）与 `bak/X9D31005.bin` 逐字节一致
- 312 个 FFS 头校验和、238 个 LZMA 流全部通过
- 相对上一版镜像的差异**仅**落在新增 FFS 区间内（0 字节外溢）
