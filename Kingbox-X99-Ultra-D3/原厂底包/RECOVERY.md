# X99Ultra-D3 原厂底包与 16MB 救砖镜像

- 仅适用于 **KINGBOX X99Ultra-D3 / X99Ultra-V2.0-D3，$FID = X9UD3001，原厂日期 2025-09-09，16MB SPI 芯片**。
- `X9UD3001_8M.rom`：仓库原有 8MB 原厂 BIOS Region，保持不变，仍用于仅 BIOS 区恢复。
- `X9UD3001_16M_recovery.rom`：2026-12-30 社区提供的 16MB 编程器备份经核查后生成的**原厂组合救砖底包**，不是投稿者逐字节实机备份，也不是魔改版。前 8MB 为投稿镜像原有 IFD + ME（与仓库已公开的 [X9AD3010 原厂底包](../../Huananzhi-X99-AD3-V3.0/bak/X9AD3010.bin) 前 8MB 逐字节相同；此比较不代表两板完整 BIOS 兼容）；后 8MB 使用本目录原有 X9UD3001 原厂 BIOS Region，以避免发布投稿实机的新增 NVRAM 启动记录及不同 Logo。

## 校验

| 项目 | 值 |
|---|---|
| 救砖镜像大小 | 16,777,216 bytes |
| SHA-256 | `8f3ea8a30e7b183357448fcea9784f9d01417c0dd6a162e964f0343c74ed0802` |
| MD5 | `d808aa258a840e6aa4b10e1169c9eceb` |
| 前 8MB IFD/ME SHA-256 | `b5c3cc2c5f029bad3b2dba84f927717cc10ec73dda22ba2dd85b6bcc2e5e46fe` |
| 后 8MB BIOS SHA-256 | `f50cbd2f949932242b8eda6783fc5c119efd8d1482b2a0f6521558a1203cd9f0` |

原投稿镜像与仓库 8MB 底包的 275 个 FFS 模块集合一致，所有提取到的 PE 内容一致；两者均通过 FV/FFS 结构核查。组合镜像 Intel Flash Descriptor 布局为 Descriptor 0–0xFFF、ME 0x1000–0x7FFFFF、BIOS 0x800000–0xFFFFFF，无独立 GbE 区；FIT/MPDT 与四个 FV 头校验正常，保留原厂微码 0x306F2 rev 0x3D。

**警告：此 16MB 组合镜像尚未实机烧录验证，仅作对应板型编程器整片救砖参考。** 优先备份并使用本机原始完整镜像恢复，确认 PCB/FID/芯片容量后再决定是否采用本文件，勿把 8MB BIOS Region 直接写入 16MB 芯片，禁止跨板刷写。本次只追加备份目录，不改变正式 SnowMod 8MB 固件或刷写套件。

