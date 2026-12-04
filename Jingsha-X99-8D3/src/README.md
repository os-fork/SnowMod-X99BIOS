# 劲鲨 JINGSHA X99-8D3 双路主板 双路驱动源码（`A134C001` + `Js8d3MpAll`）

本目录存放已合入 [`../JS8D3ZH_8M.bin`](../JS8D3ZH_8M.bin) 与 [`../JS8D3ZH.ROM`](../JS8D3ZH.ROM) 的双路超频与功耗墙同步驱动源码及编译产物：

- [`A134C001.c`](A134C001.c) / [`A134C001.efi`](A134C001.efi)（`11,264` B，MD5 `ec67691f0385a515a41511326931dbd8`）：Socket 0 主驱动，`DEPEX` 绑定 `EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID AND gEfiCpuCsrAccessProtocolGuid`，同步 `MSR 0x610` 与 Socket 0 PCU CSR `0x0A0040E8 / 0x0A0040EC`。
- [`Js8d3MpAll.c`](Js8d3MpAll.c) / [`Js8d3MpAll.efi`](Js8d3MpAll.efi)（`7,680` B，MD5 `e76ddffd2fdec082454768c83646b407`）：双路 Socket 1 伴随驱动（`425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`），在 AMI `MP_SERVICES (…3D08)` AP 回调内同步 Socket 1 MSR，并在 BSP 线程对 `SocId = 1` 同步 PCU CSR `0x0A0040E8 / 0x0A0040EC`。
- [`chkstk.asm`](chkstk.asm)：MSVC x64 `__chkstk` 辅助栈探测汇编。
