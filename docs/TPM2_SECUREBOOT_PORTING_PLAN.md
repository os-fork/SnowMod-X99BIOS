# X99 dTPM 2.0 + Secure Boot 移植技术方案

> **适用范围**：试点主板 `Huananzhi-X99-TF-V3.0` 与 `Koenao-X99-EV3-V1.23`（基于同源供体 `Huananzhi-X99-TF-V6.0/TFZH_V60.ROM`）
> **状态**：设计定稿 / 试点构建中（产物输出至 `_work/tpm_pilot/`，不覆盖正式发布包）
> **关联需求**：[Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)

---

## 一、硬件前提与设计目标

1. **硬件前提**：Intel X99（C612 / 8 系 PCH + Intel ME `9.1.x`）芯片组**硬件原生不支持 Intel PTT (fTPM)**。满足 Windows 11 及游戏反作弊（TPM 2.0 远程证明）要求，必须配合主板 LPC 排针外接**硬件 dTPM 2.0 模块**（如 Infineon SLB9665 / Nuvoton NPCT650）。
2. **双场景兼容目标**：
   - **已插 dTPM 2.0 模块**：PEI/DXE/SMM 完整初始化 TPM 2.0 设备，发布 `TPM2` ACPI 表与 `MSFT0101` ACPI 设备，Windows 10/11 `tpm.msc` 与 `Get-Tpm` 识别就绪；Secure Boot 正常支持开启与镜像验签。
   - **未插 dTPM 2.0 模块**：上电不卡 POST 代码、不挂起，ACPI `_STA` 动态探测 `0xFED40F00`（DID/VID 寄存器）为 `0xFFFFFFFF` 或 `0x00000000` 时返回 `0x00` 隐藏设备，设备管理器无黄色感叹号。

---

## 二、供体与双目标板基线对比（已实证）

| 核查项 | 供体 `TF-V6.0` | 目标 1 `TF-V3.0` | 目标 2 `EV3-V1.23` | 结论 |
|---|---|---|---|---|
| `CryptoDXE` (`77EB6C06`) | `C87FF253` | `C87FF253` | `C87FF253` | 逐字节一致 |
| `CryptoSMM` (`2AD511C7`) | `FAB426F2` | `FAB426F2` | `FAB426F2` | 逐字节一致 |
| `CryptoPPI` (`67451698`) | `255FEF1D` | `255FEF1D` | `255FEF1D` | 逐字节一致 |
| `NVRAM` Flash 基址/单区/总长 | `0xFF800000` / `0x40000` / `0x80000` | 同左 | 同左 | 布局完全一致 |
| `Setup` NVAR 载荷长度 | `0x7B` | `0x53` | `0x72` | **不兼容，必须补丁绕过** |
| `SecurityStubDxe` (`F80697E9`) | `0x2676`（含验签+度量） | `0x246B`（仅验签） | `0x0980`（空壳） | **双板均须替换** |
| `SecureBootDXE` & 4 个默认证书 | 已内置 | 已内置 | 缺失 | **仅 EV3 须移植** |
| `MSFT0101` ACPI 设备 | 编在 `DSDT` 内 | 缺失 | 缺失 | **新增独立 `Tpm2Ssdt`** |
| `FV_MAIN` 空闲空间 | `0x006CC0` | `0x19F6B8` (~1.62 MB) | `0x1B13E8` (~1.77 MB) | 充裕 |
| `FV_BB` 尾部 Pad 空间 | `0x14D468` | `0x169918` (~1.41 MB) | `0x15DA08` (~1.36 MB) | 充裕 |

---

## 三、完整移植模块清单

### 1. PEI 阶段（注入 `FV_BB`，7 个模块）

| 模块名 | GUID | 说明 |
|---|---|---|
| `TcgPei` | `34989D8E-930A-4A95-AB04-2E6CFDFF6631` | TPM 1.2 核心 PEI |
| `TrEEPei` | `961C19BE-D1AC-4BA7-87AF-4AE0F09DF2A6` | TPM 2.0 (TrEE) 核心 PEI |
| `AmiTcgPlatformPeiBeforeMem` | `E9312938-E56B-4614-A252-CF7D2F377E26` | 内存前 TPM 初始化 |
| `AmiTcgPlatformPeiAfterMem` | `9B3F28D5-10A6-46C8-BA72-BD40B847A71A` | 内存后 TPM 初始化 |
| `AmiTpm20PlatformPei` | `0D8039FF-49E9-4CC9-A806-BB7C31B0BCB0` | TPM 2.0 平台初始化 |
| `TcgPeiplatform` | `6B844C5B-6B75-42CA-8E8E-1CB94412B59B` | 平台 TPM PEI 钩子 |
| `TcgPlatformSetupPeiPolicy` | `0FE9DA53-043D-4265-A94D-FD77FEDE2EB4` | **补丁版**：绕过 `GetVariable("Setup")`，直写 dTPM 2.0 启用策略 HOB |

> **XIP 重定位要求**：`FV_BB` 中 PEI 模块多为就地执行（XIP）。移入新 Flash 地址前必须核查 `.reloc` 段，并按新地址 `0xFF000000 + new_pe_offset` 应用基址重定位；若无 `.reloc` 段则必须回退重新规划地址策略。

### 2. DXE / SMM 阶段（注入/替换 `FV_MAIN`）

| 类别 | 模块名 | GUID | 处理方式 |
|---|---|---|---|
| DXE | `TcgDxe` | `5E9CABA3-F2B1-497A-ADAC-24F575E9CDE9` | 注入 |
| DXE | `Tcg2Dxe` | `39045756-FCA3-49BD-8DAE-C7BAE8389AFF` | **补丁版**：跳过 `RVA 0x36E3` `GetVariable("Setup")` 并置 `r8d=1` |
| DXE | `Tpm20PlatformDxe` | `0718AD81-F26A-4850-A6EC-F268E309D707` | **补丁版**：跳过 `RVA 0x5698` `GetVariable("Setup")` 与 `RVA 0x5788` `SetVariable("Setup")` |
| DXE | `Tpm20Acpi` | `4C8BDF60-2085-4577-8A46-96CB180967BC` | 注入（发布 `TPM2` 表与 `TpmServFlags` NVS 变量） |
| DXE | `AmiTcgNvflagSample` | `50F6096D-7C98-4C78-9A1D-C5A1833B6A88` | 注入 |
| DXE | `TcgPlatformSetupPolicy` | `196CA3D8-9A5A-4735-B328-8FFC1D93D188` | **补丁版**：`0x0824` NOP 清零、`0x0899->0x08D6` 绕过读取、`0x04F4->0x069F` 绕过回调读写 |
| DXE | `AmiTcgPlatformDxe` | `A29A63E3-E4E7-495F-8A6A-07738300CBB3` | 注入（经反汇编核查：**0 条代码指令引用 `Setup` 字符串**） |
| DXE | `TcgDxeplatform` | `2688B232-9C02-4C12-BE1F-857C0FF2AAE3` | 注入（经反汇编核查：**无 `Setup` 字符串且 0 条代码引用**） |
| SMM | `TcgSmm` | `FD93F9E1-3C73-46E0-B7B8-2BBA3F718F6C` | **补丁版**：跳过 `Setup[0x0E]/[0x15]` 检查，强制注册 SW SMI `0x35` |
| SMM | `TpmClearOnRollbackSmm` | `C56EDB22-3D78-4705-A222-BDD6BD154DA0` | 注入 |
| DXE | `SecurityStubDxe` | `F80697E9-7FD6-4665-8646-88E33EF71DFC` | **替换**为 `TF-V6.0` 版（`0x2676` 字节） |
| DXE | `SnowModTpmAcpiDxe` | `5A7F20C1-8B34-4D9E-A612-7E4C91B020AC` | **新增**：运行时挂载独立 `Tpm2Ssdt`（含 `MSFT0101`、`_STA` 动态探测、PPI/MOR `_DSM`） |

> 省略纯 Legacy CSM 使用的 `TcgLegacy` (`858EBE6F`) 及 3 个 16 位扩展 Freeform 块（`142204E2` / `0AA31BC6` / `7D113AA9`）。

### 3. Secure Boot 协议栈（仅 `Koenao-X99-EV3-V1.23` 移植）

| 模块 / 资源 | GUID | 说明 |
|---|---|---|
| `NVRAMDxe` | `1807040D-5934-41A2-A088-8E0F777F71AB` | 替换（AuthVariable 支持） |
| `NVRAMSmm` | `447A1B58-8F3E-4658-ABAA-9E7B2280B90A` | 替换（AuthVariable 支持） |
| `NvramSmi` | `842A454A-75E5-408B-8B1C-36420E4E3F21` | 替换 |
| `NvramSmiDxe` | `54B070F3-9EB8-47CC-ADAF-39029C853CBB` | 替换 |
| `SecureBootDXE` | `4551F2F5-C684-4F27-936F-C7B04A5C5FF1` | 注入 |
| `PKDefault` | `CC0F8A3F-3DEA-4376-9679-5426BA0A907E` | Freeform 默认密钥证书 |
| `KEKDefault` | `9FE7DE69-0AEA-470A-B50A-139813649189` | Freeform 默认密钥证书 |
| `dbDefault` | `FBF95065-427F-47B3-8077-D13C60710998` | Freeform 默认密钥证书 |
| `dbxDefault` | `9D7A05E9-F740-44C3-858B-75586A8F9C8E` | Freeform 默认密钥证书 |

> `Huananzhi-X99-TF-V3.0` 原厂已自带上述 Secure Boot 全套模块与证书，保持原厂安全启动链不动。

---

## 四、反汇编定位的关键补丁点（共 5 个补丁模块）

1. **`TcgPlatformSetupPeiPolicy` (`0FE9DA53`)**
   - 保留原单参函数 `RVA 0x03FF` 完整流程（`LocatePpi -> CreateHob -> SetMem -> CopyGuid -> InstallPpi`）及全部 `.reloc` 条目不动。
   - `RVA 0x04AB`：`ff 10` (`call [eax]`) → `31 c0` (`xor eax, eax`) 跳过 `GetVariable("Setup")`。
   - `RVA 0x04DF..0x0579`（零 `.reloc` 条目区间）：直接写入 dTPM 2.0 启用默认策略至 HOB（`+0x18=1, +0x19=1, +0x1E=1, +0x24=1, +0x2A=1, +0x2F=2`）。
2. **`TcgPlatformSetupPolicy` (`196CA3D8`)**
   - `RVA 0x0824`：`jge 0x08D6` → 6 个 `NOP`，确保 `InternalDisallowTpmFlag` 缺失时执行 `0x082A` 清零 `[rsp+0x110]`。
   - `RVA 0x0899..0x08A8`：调用不可达 `0x08D6` cave stub，构造标准 `0x7B` 字节栈缓冲并跳过 `GetVariable("Setup")`。
   - `RVA 0x04F4`（`UpdateStatusFlags @0x0324`）：`je 0x069F` → `jmp 0x069F; nop`，彻底跳过事件回调触发的 `0x527 GetVariable("Setup")` 与 `0x5EE SetVariable("Setup")`。
3. **`TcgSmm` (`FD93F9E1`)**
   - `RVA 0x11D6..0x122B`：跳过 `GetVariable("Setup")`，强制置位 `DeviceType=1`，确保 SW SMI `0x35` 正常注册。
4. **`Tcg2Dxe` (`39045756`) & `Tpm20PlatformDxe` (`0718AD81`)**
   - `Tcg2Dxe`：`RVA 0x36E3` 跳过 `GetVariable("Setup")`、`RVA 0x36EB` 置 `r8d=1`。
   - `Tpm20PlatformDxe`：`RVA 0x5698` 跳过 `GetVariable("Setup")`、`RVA 0x5788` 跳过 `SetVariable("Setup")`。
   - *注：`AmiTcgPlatformDxe` 与 `TcgDxeplatform` 经反汇编扫描证实 0 条代码引用 `Setup` 字符串，保持原样注入。*
5. **独立 ACPI `Tpm2Ssdt`（593 字节，避免改动 210 KB 原厂 `DSDT`）**
   - 由 `SnowModTpmAcpiDxe` 在 `ReadyToBoot` 阶段读取 `TpmServFlags`（GUID `7D3DCEEE-CBCE-4EA7-8709-6E552F1EDBDE`）提供的 `0x1C` 字节 NVS 地址，回填 `TNVS` `OperationRegion` 基址（偏移 `0x73`）并重算 ACPI 校验和后调用 `InstallAcpiTable`。
   - 声明 `Device (\_SB.TPM_)`（`_HID = "MSFT0101"`、`_UID = 1`、`_CRS = 0xFED40000..0xFED44FFF`、`_STA` 动态探测 `0xFED40F00`、`_DSM` 完整实现 PPI Fn `0..8` 含 Fn `6` 返回 `3` / Fn `7` 处理 `RQST==0x17 OPTN=Arg3[1]` / 触发 `SMIC=0x35` 前清零 `SRSP` 以及 MOR Fn `0..1`）。

---

## 五、静态验证门禁与实机测试顺序

### 静态验证
1. `UEFIExtract_win64.exe <rom> report`：零结构错误、`VTF` / `FIT` / 微码完整、PEI 基址重定位与物理偏移一致。
2. `python tools/x99_rom_inspect.py verify`：整包机审通过。
3. 回读补丁模块并用 `capstone` 反汇编确认关键补丁指令准确无误。
4. 默认调用 `dsh --readonly --effort high`（省略 `--model`）独立只读终审。

### 实机测试顺序（务必备好编程器）
1. **先测 `Huananzhi-X99-TF-V3.0`（`_work/tpm_pilot/TFZH_V30_TPM_TEST.ROM`）**：
   - 未插 dTPM 2.0 模块：确认正常点亮进系统、设备管理器无异常叹号。
   - 插入 LPC dTPM 2.0 模块：确认 `tpm.msc` / `Get-Tpm` 识别 TPM 2.0 就绪，且 Secure Boot 可正常开启。
2. **确认 `TF-V3.0` 稳定后，再测 `Koenao-X99-EV3-V1.23`（`_work/tpm_pilot/EV3V123ZH_TPM_TEST.ROM`）**：
   - 同上验证无模块/有模块场景，并额外核验 Secure Boot 默认密钥加载与启停。
