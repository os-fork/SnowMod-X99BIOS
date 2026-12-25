# 科脑 KOENAO ZX-D3M V1.2 — SnowMod-X99BIOS 魔改双语中文 BIOS（`SnowMod-D3M12-v5.5`）

> `兼容性体检.bat` 只读检测硬件，不运行 FPT。检查内容后按 C 复制。反馈时仅分享兼容性 JSON，切勿公开原始日志或备份。

> **Windows 套件 v6.5**　运行 `一键刷写BIOS.bat`，以 `board.json` 和实际文件名为准，菜单编号随文件变化。`B` 仅备份，`R` 恢复本机备份，`I` 查看信息。请保存 `backups/` 和 `logs/`。`A → B` 单独备份整片，`A → E` 从已登记 ROM 提取并仅写 BIOS 区。

### 选版必看（MBR 系统盘必选 `_DEF`）

| 版本 | 镜像文件 | 默认预设 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **原版默认版（`_DEF`）** | `D3M12ZH_DEF_8M.bin` | 保留全部魔改功能；开 CSM、关 4G/ReBAR、`0 mV` | **MBR 系统盘（传统 Legacy 引导）必选！** 老显卡（如 `R9 390` 等不支持 ReBAR 的老卡）/ 矿卡 / 无 UEFI GOP 亮机卡 / 不确定分区表或兼容性 |
| **甜点默认版** | `D3M12ZH_8M.bin` | 关 CSM、开 4G/ReBAR、鸡血甜点预设 | **仅限**：已确认 **GPT 分区系统盘（UEFI 引导）** + 支持纯 UEFI/GOP 且兼容 Above 4G/ReBAR 的主流显卡 |

> **相关文档**：[English Version](README_EN.md)

> [!WARNING]
> **⚠️ 未实机测试**：本固件已完成静态构建与哈希校验，刷前请务必先备份原机 BIOS，建议同时准备编程器。
>
> **适用范围红线**：请确认主板为科脑 ZX-D3M V1.2（DDR3，$FID=99D3M005，2023-10-25，8系桥 PCHSTRP0=0x0020D783，16MB SPI）；严禁与英捷 ZX-X99D3M V2.1 (9D3MR202) 或科脑其它 ZX-X99D3 型号混刷！

## 原厂底包基线
- **主板型号**：科脑 KOENAO ZX-D3M V1.2
- **内存类型**：`DDR3`
- **`$FID` / BIOS 日期**：`99D3M005` / `2023-10-25`
- **南桥 / `PCHSTRP0`**：8系拆机桥 (PCHSTRP0=0x0020D783)
- **Super-I/O**：`原厂默认`
- **`IntelSetup` / `Setup`**：`0x17CA` / `0x56`
- **ReBAR 方案**：原厂原生 `PciBus` Resizable BAR
- **S3 睡眠**：原厂 IFR 未暴露 S3 选项，`ACPI Sleep State` 保持 `Disabled (0)`
- **归档底包**：`bak/99D3M005.bin`（16 MB）

## 主要特性
- 精准移除 `0x306F2:0x43` 微码，保留 `0x406F0:0x14`、`0x406F1:0xB000036`、`0x306F0:0xFFFF0017`、`0x306F1:0x14`；注入 `A134C001` v5.5 动态全核睿频 + 三路负压（甜点版默认 `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`、`PL1 Tau = 56s`、`1.2x/1.4x TDP`、`C0/C1`）+ `PpmInitialize` 三点防覆写
- 解锁 `Platform` 隐藏菜单（`OverClocking Feature` / `Memory Timings` 等）
- 甜点版四重默认存储同步（`Above 4G` / `ReBAR` 开启、`CSM` 关闭、S3 保持 `Disabled (0)`、C0/C1 节能、MemTest 关闭、`Core/CLR/SA Offset Prefix = [-]`）；同步提供 `*_DEF` 原版默认伴随版（兼容无 GOP 老显卡）
- 双语专业汉化 & `SimSun 16px` 点阵字库（`0` 缺字）+ `SnowModBrandDxe` 品牌标识 + 配套 `微码开关工具.bat` 微码旁路脚本

## 镜像清单与哈希校验

| 文件名 | 说明 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---|---:|---|---|
| `D3M12ZH.ROM` | 甜点版 16MB 完整镜像（编程器） | `16,777,216` | `A6285180E460CA8985B38077F42057A5` | `3FD1CC678D86C806463372F89C7FAC1B7EC3B70A43EBF9205A3C743618224DD2` |
| `D3M12ZH_8M.bin` | 甜点版 8MB BIOS 区（Windows/DOS 刷写） | `8,388,608` | `734A82CAAB0419EE02AF508298BECEF5` | `3DDA9E4A3276541B02DD6C32A78BCD2629525DF84D8B8D22D49AD33829ABF9A2` |
| `D3M12ZH_DEF.ROM` | 原版默认伴随版 16MB（防黑屏/老卡） | `16,777,216` | `646DDF008F7BF0B890E03EA7BB80A8D7` | `E122807106E6D8BBA29B2B9E6F540889B63A23F8E38F74FC5653958C0B06B9CD` |
| `D3M12ZH_DEF_8M.bin` | 原版默认伴随版 8MB（防黑屏/老卡） | `8,388,608` | `A27970B28C82B011FF0FD3D48EEBBC4C` | `9FEB0754BC09AF6EE70E7D3A181097BFB64FA5F61911C5B9F27107C0C344686A` |

> **防乱码提示**：如使用 `*_DEF` 或在 CSM 开启状态下进 BIOS，开启 `Above 4G Decoding` 前必须先将 `Video OpROM` 设为 `UEFI` 并重启、禁用 `CSM Support`，否则中文界面会出现乱码。
