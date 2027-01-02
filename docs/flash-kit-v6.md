# SnowMod Windows 套件 v6.5

版本号只用于刷写套件。BIOS 版本与 GUI 应用版本独立。当前未做主板实刷。

## 兼容性反馈（P0）

- 无需刷机时运行 `tools/兼容性体检.bat` 或套件同名文件。无需管理员权限，不运行 FPT。报告在同目录 `兼容性体检报告.json`，下一次检测将覆盖它。仅硬件观察，不证明 FPT 可用。
- Windows 刷写脚本在退出时生成 `日志/<run>-兼容性报告.json`。控制台预览后自动复制到剪贴板。未执行的步骤不计为成功，取消操作不作为工具故障上报。
- GUI 体检后在刷写页查看并复制兼容性 JSON。复制失败时手动选择文本。详细日志仍保留在本地，可能包含设备信息或路径，不能当作兼容性报告分享。
- 只读检查、生成和复制均不自动提交。核对内容后再手动分享。硬件配置组合仍可能具有识别性。

### JSON schema 1

| 字段 | 含义 |
|---|---|
| schema, kitVersion, source | 1、6.5、windows / gui / standalone |
| board, fid | 套件或目标固件标识，并非本机身份。没有绑定时为 null |
| boardModel, pcb | 经筛选的 SMBIOS 产品及版本，需另核对 PCB 丝印 |
| pch | 唯一 Intel LPC 或 ISA 桥的 vendor、device、revision，缺失或歧义为 null |
| cpu, memory, os, osBuild, bootMode, memoryIntegrity | CPU 型号、内存代际、根据 Build 推测的 Windows 客户端版本、Build 字符串、引导模式、内存完整性运行状态。服务器版请以 Build 为准 |
| fptVersion, meVersion, spiChip | 能识别的工具、固件版本及闪存型号 |
| stage, result, errorCode | hardware / precheck / probe / backup / write / verify，observed / success / failed，数字错误码或 null |

只统计实际阶段。probe 成功不代表可写，verify 成功也不代表重启通过。缺失项保留 null，禁止从日志补入用户名、路径、UUID、序列号、MAC、完整 PNP ID、备份或原始输出。

`common/flash-compat.ps1` 维护共用筛选逻辑。`--gui` 同步 Rust 内嵌的 `src-tauri/src/compat.ps1`，GUI 仅补充当前操作结果和允许的版本字段。Windows 上执行 `python tools/test_compat.py --gui ../SnowMod-X99-Safe-Flasher/source`，需要支持 TypeScript 去类型的 Node.js（已用 Node 24 测试）。

## 使用范围

普通板型解压可信套件后运行 `一键刷写BIOS.bat`。菜单只列本目录存在、已登记的 BIOS 镜像。先核对 PCB 丝印和批次，再按**文件名**选版本。`_DEF` 表示原版默认设置，其他调优项以该板 README 为准。`B` 备份，`I` 体检，`R` 扫描当前目录、“本机备份”以及旧版“备份”子目录中的 8 MiB BIOS 备份，按文件修改时间倒序显示。输入列表编号选择，输入 0 或直接回车返回主菜单，无可用项时自动返回。新版备份须匹配板号、UUID 和 SHA256。无 JSON 的旧版 BACKUP_*.BIN 会显示红色来源提醒，仅在确认来自本机时恢复。已有记录损坏或不匹配时跳过。结构检查和本次计算的哈希无法证明旧备份来源或原始完整性。UUID 可能重复，无法独立证明主板身份。保留 `本机备份`（或旧版 `备份`）和 `日志` 目录，日志可能包含硬件信息。

Windows 默认只写 8 MiB BIOS 区。只有 BIOS 区镜像的板型直接备份 BIOS 区。其余板型的 16 MiB 读取遇到 Error 26 时才允许继续读取 BIOS 区。Error 201 终止本次运行。中途写入或回读报错时不要重启。同一硬件版本的新旧 BIOS 可能使用不同 FID。对于经逐模块核验确认硬件同源的兼容批次，可在 `common/boards.json` 的 `flash_precheck.compatible_fids` 中登记（构建后导出为 `board.json` 的 `compatibleFids`，启动横幅显示 `(兼容: ...)`）；`Confirm-BoardId` 仅对**本机备份和恢复备份**传递 `-AllowCompatible` 静默放行这些兼容 FID，**待刷目标镜像（8 MiB BIOS 区或整片镜像）仍严格只校验主 `fid`**。仅写 BIOS 区时，当前备份或 R 菜单的本机恢复备份中找不到登记 FID（含兼容 FID）只显示黄色提醒。备份完成后核对型号、PCB 版本和批次，再输入 Y 或 YES，无法确认请取消。待刷套件镜像、本机整片备份或待刷整片镜像中找不到允许的 FID 时显示红色高风险提醒，仍可在最终确认时继续或取消。整片授权、非 BIOS 区校验和构建时的镜像登记检查保持不变。FID 相同也不能证明板型一致。非标准布局按板型限制，ASRock Extreme3 仅支持编程器。旧 DOS 脚本不受 Windows 策略约束。

## 维护与验收

主数据在 `common/boards.json`（人工安全预检规则 `expected_memory`、`expected_sockets`、正则、`danger_bios_date`、`pcb_check_note` 及可选 `compatible_fids` 的唯一事实来源；请勿在 `tools/board_pipeline.py` 中维护硬编码副本表）。顶层 `sockets`、`shared_fid_groups` 与 `shared_fid_siblings` 由 `tools/board_pipeline.py sync-manifest` 自动派生，`tools/board_metadata.py` 在 `sync-manifest`、`verify-all`、`flash_kit.py` 及 `--register` 入口统一校验（`compatible_fids` 须为合法 FID 列表、无重复、不含自身主 `fid`，且不得与其他主板的主 `fid` 或 `compatible_fids` 冲突）。新增主板骨架默认带 `precheck_reviewed: false` 且 `images` 白名单为空，完成人工核对并置为 `true`、再经 `--register` 登记后才允许构建与发布。构建器读取 CI 的发布标签和主板文件，生成各板 `board.json`、适用的 BAT 和根索引。公共源码为 `common/flash-header.bat.in` 及 `common/flash-*.ps1`。只改源码，生成物随仓库提交。SHA256 只能验证文件与清单一致，不能证明来源可信。

```powershell
# 已登记的固件换版
python tools/flash_kit.py --board Aigo-X99-D3MAX
# 新变体需明确登记。文件名示例，先放入已审核的实际镜像
python tools/flash_kit.py --board Aigo-X99-D3MAX --register D3MAXEN_8M.bin
# 批量同步
python tools/flash_kit.py
python tools/sync_readme_checksums.py
python tools/flash_kit.py --gui ../SnowMod-X99-Safe-Flasher/source
python tools/flash_kit.py --check --gui ../SnowMod-X99-Safe-Flasher/source
python tools/test_kits.py --gui ../SnowMod-X99-Safe-Flasher/source
python tools/test_new_board.py
powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/test_flash.ps1
```

新增主板同时登记 CI 的 `package_and_upload`。`images.all_8m` 使用 `*_8M.bin`，`images.all_rom` 使用 `*.ROM`。新增文件补双语 README 校验行，校验同步工具只刷新现有行。生成器不从用户备份推断变体。`--check --board ID --stage 空目录` 演练发布，其输出只包含清单指定的固件和配套文件。GUI 离线基线从根 manifest.json 同步，在线刷新工具还要求 Release 标签、URL、大小和 SHA256 一致。模拟 Release 测试不证明附件在线可用。

## 16 MB 高级操作

- `A → B` 仅保存完整 SPI，出错直接停止。只有 8 MB 登记镜像的板型不提供高级菜单。
- `A → E` 选择已登记的完整 ROM。脚本校验 SHA256、IFD 签名、区域表及 FREG1，只接受从 8 MiB 开始、到 16 MiB 结束的 BIOS 区，再对照注册的 8 MB 哈希。最终只写 BIOS。只有 ROM 时主菜单也提供提取选项。
- `python tools/flash_kit.py --board Aigo-X99-D3MAX --check --stage <空目录> --rom-only` 测试精简套件。仓库保留成对镜像用于独立交叉核对，发布流程默认保留全部镜像。非标准布局仍只允许编程器。
- `A → F` 为受限的整片写入。需逐板 `allow_full` 授权、明确产品匹配、无共享 FID、完整备份且本机非 BIOS 区和目标前缀逐字节等价（SHA256）。生成的 `windowsFull` 仅供 Windows 脚本，GUI 的 `full` 保持关闭。当前无授权板型，不能用此功能更新 ME 或更换 IFD。

## FPT 工具库

`python tools/fpt_library.py` 校验独立库。`--fetch` 按 `common/fpt-catalog.json` 的固定 URL 和哈希补齐文件，`--id ME-9.1` 限定单套。Windows 自带 tar 需能读取 7z。默认路径 `../FPT-Library`，本地 EVGA-208 依赖原厂包的解压目录。第三方镜像与本地工具只归档，禁止把未知版本自动当作兼容工具。主程序签名不覆盖未签名 DLL，哈希检查不等于实机兼容性认证。

随板默认 Windows FPT 为 9.1.10.1000。经实机确认后，可将候选集的 win64 文件放进对应主板的 tools 子目录，在 `windows_tools` 数组内登记 `folder`（如 tools/vendor）、`catalog`、`pch`（四位大写十六进制 LPC ID 列表）、`verified_on`（验证记录）。生成器校验工具组哈希并要求登记记录，运行时拒绝多重匹配。Error 201 不自动轮换版本。任何候选工具在发行前还要确认分发权限。

## EFI 实验构建

目前仅对 Angxun-X99-P8D3 登记一组厂商介质指纹。使用原厂 EFI 目录和空暂存目录，不包含厂商二进制的再分发。不要使用厂商自带自动刷写脚本。此流程仅做静态验收，未验证 Shell 命令、FPT 退出码、Secure Boot 兼容性或写入行为。

```powershell
python tools/efi_kit.py Angxun-X99-P8D3 <空暂存目录> --source <原厂EFI目录>
python tools/test_kits.py --source <原厂EFI目录>
```

第一阶段仅生成启动说明与手动双读 backup.nsh。维护者核对两份独立备份和板号后，可用 `--image P8D3ZH_8M.bin` 代替 `--source` 在同一目录生成实验脚本。脚本要求板型参数，先用 FPT 验证现有备份与目标机一致，仅写 BIOS 并回读。镜像哈希在主机构建时检查，介质修改后须重建，禁止将生成的介质当作通用发布包。实机验证通过前保持在常规 CI 之外。
