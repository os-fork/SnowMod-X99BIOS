# SnowMod-X99BIOS 固件架构收敛与稳定性审计基线

> 本文件由 `python tools/audit_convergence.py --markdown docs/CONVERGENCE_MATRIX.md` 自动扫描全部 114 款标准主板二进制镜像生成（另 3 款 `programmer_only` 板不在矩阵内，全仓共 117 款）。

## 一、核心收敛指标汇总

- **覆盖主板**：114 款标准板（已验证 46 款 / 未实机测试 68 款；另 3 款 `programmer_only` 非标准/锁写板 `ASRock-X99-Extreme3`、`Gigabyte-GA-X99-UD4-V1.0`、`Supermicro-X10DRi` 不在矩阵内，全仓共 117 款）
- **容器 / FIT / 微码 / `_DEF` 一致性**：异常镜像 **0** 款（114 款全部通过 `IFD/ME`、`8M==ROM[8M:]`、`FIT`、`0x306F2` 清除、`MPDT` 与 LZMA 校验）
- **`A134C001` 主线**：`v5.5` 主镜像 **0** 款 / `v5.6` 主镜像 **114** 款（其余 **0** 款）；存在 `MSR 0x620`（`MIN/MAX` 字节序互换）缺陷的主镜像：**0** 款
- **`PpmInitialize (3FFCAE95)` 策略收敛**：已打 3 点补丁 **107** 款（PE CheckSum 未更新：**0** 款）；保留原厂 `PpmInitialize` 的 `v5.5`/`v5.6` 主镜像：**7** 款（`Angxun-X99M-DM3-V3.2`、`Huananzhi-X99-QD3`、`Huananzhi-X99-QD4-V1.0`、`Huananzhi-X99-QD4-V3.0`、`Koenao-X99-D3M4`、`Koenao-X99D4M4`、`Koenao-ZX-X99D4M4-V1.11`）
- **活跃 NVRAM 未同步风险**：检出 **0** 款主板存在活跃 `FV0/FV1` 或活跃 `Setup`/`IntelSetup` 尾节点与 `StdDefaults` 不一致

## 二、全 114 款标准主板逐项审计矩阵

| 主板目录 | 状态 | 主镜像 | `A134C001` | EndOfDxe | 诊断变量 | `620`缺陷 | `PpmInitialize` | `CheckSum` | 活跃 NVRAM 问题 | `_DEF`一致性 | 可选 `_V5` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Aigo-X99-D3MAX` | 社区 | `D3MAXZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Aigo-X99L-D3` | 未测 | `X99LD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `AgldA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Aigo-X99M-D3` | 未测 | `AGMD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `AgMd3A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Aigo-X99M-D4-MAX-V1.0` | 未测 | `D4MAXZH_8M.bin` | `v5.6(19968B)` | 有 | `D4mA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-2D3` | 未测 | `2D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-2D3-V1.0` | 未测 | `2D3V10ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-A3-V1.2` | 未测 | `A3V12ZH_8M.bin` | `v5.6(19968B)` | 有 | `A3v1A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DD31-V1.1` | 社区 | `DD31ZH_8M.bin` | `v5.6(19968B)` | 有 | `AngxuA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DD41-V1.0` | 未测 | `DD41ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DS3-V4.0` | 社区 | `AXDS3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-DS4-V1.6` | 未测 | `AXDS4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-P3-V1.6` | 未测 | `AXP3V16ZH_8M.bin` | `v5.6(19968B)` | 有 | `P316A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-P3-V5.23` | 未测 | `AXP3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-P3-V9.01` | 未测 | `AXP3V901ZH_8M.bin` | `v5.6(19968B)` | 有 | `P390A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Angxun-X99-P8D3` | 社区 | `P8D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `P8d3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-QD3-V2.0` | 未测 | `QD3V20ZH_8M.bin` | `v5.6(19968B)` | 有 | `Qd32A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-XD3` | 社区 | `XD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `AngxuA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-XD4` | 未测 | `XD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Xd4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99-XD4-V2.12` | 未测 | `XD4V2ZH_8M.bin` | `v5.6(19968B)` | 有 | `Xd4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Angxun-X99M-DM3-V3.2` | 未测 | `AXDM3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Js8d3A134Dig` | 无 | Orig(sigA) | OK | 正常 | OK | - |
| `EVGA-X99-FTW-K` | 未测 | `E097ZH_8M.bin` | `v5.6(19968B)` | 有 | `E097A134Dig` | 无 | Patched(other) | OK | 正常 | OK | - |
| `HSGM-X99-CF4` | 未测 | `CF4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Cf4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `HSGM-X99-PF4` | 未测 | `PF4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Pf4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `HSGM-X99-PF7` | 社区 | `PF7ZH_8M.bin` | `v5.6(19968B)` | 有 | `Pf7A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `HSGM-X99-S680` | 社区 | `HSS680ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `HSGM-X99-YF3` | 社区 | `YF3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Yf3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-4MF` | 未测 | `X94MFZH_8M.bin` | `v5.6(19968B)` | 有 | `X94MFA134Dg` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-4MT-PLUS-V1.0` | 未测 | `X94TPZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-8M-T-V1.3` | 社区 | `8MTZH_8M.bin` | `v5.6(19968B)` | 有 | `H8mtA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD3` | 社区 | `AD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `HuanaA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD3-V3.0` | 社区 | `AD3V3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD4-V2.0` | 未测 | `AD4V20ZH_8M.bin` | `v5.6(19968B)` | 有 | `Ad420A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-AD4-V2.3` | 社区 | `AD4V23ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-BD3` | 社区 | `BD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Bd3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-BD4-V1.35` | 未测 | `BD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Bd4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-CD3-GAMING` | 未测 | `CD3GZH_8M.bin` | `v5.6(19968B)` | 有 | `Cd3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-CD4-GAMING` | 社区 | `CD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-CH8-V3.0` | 未测 | `CH8ZH_8M.bin` | `v5.6(19968B)` | 有 | `Ch8A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8-V5.0` | 社区 | `F8ZH_V50_8M.bin` | `v5.6(19968B)` | 有 | `F8V50A134Dg` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8D-PLUS-V1.2` | 未测 | `F8DPV12ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8D-PLUS-V1.3` | 社区 | `F8DPZH_8M.bin` | `v5.6(19968B)` | 有 | `F8dpA134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-F8D-V2.0` | 未测 | `F8DV2ZH_8M.bin` | `v5.6(19968B)` | 有 | `F8dv2A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-QD3` | 未测 | `QD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Qd3A134Dig` | 无 | Orig(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-QD4-V1.0` | 社区 | `QD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `HuanaA134Dig` | 无 | Orig(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-QD4-V3.0` | 未测 | `QD4V30ZH_8M.bin` | `v5.6(19968B)` | 有 | `HuanaA134Dig` | 无 | Orig(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8-V2.0` | 未测 | `T8V20ZH_8M.bin` | `v5.6(19968B)` | 有 | `Js8d3A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8-V6.0` | 社区 | `T8ZH_V60_8M.bin` | `v5.6(19968B)` | 有 | `Sm17A4A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8-V7.0` | 未测 | `T8V70ZH_8M.bin` | `v5.6(19968B)` | 有 | `HnT8v70A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-T8D-V2.4` | 未测 | `T8DV24ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V1.0` | 社区 | `TFV10ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V3.0` | 自测 | `TFZH_V30_8M.bin` | `v5.6(19968B)` | 有 | `TFV30A134Dg` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V6.0` | 社区 | `TFZH_V60_8M.bin` | `v5.6(19968B)` | 有 | `Sm17A4A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Huananzhi-X99-TF-V7.0` | 社区 | `TFV70ZH_8M.bin` | `v5.6(19968B)` | 有 | `Tf7A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-8D3` | 未测 | `JS8D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Js8d3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-D8I-PLUS` | 社区 | `D8IZH_8M.bin` | `v5.6(19968B)` | 有 | `D8iA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99-V1.0` | 社区 | `JSV10ZH_8M.bin` | `v5.6(19968B)` | 有 | `Js8d3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingsha-X99SE-D3` | 未测 | `JSSED3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Jssed3A134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99-8D3-2.5G` | 社区 | `8D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17C5A134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-8D4-2.5G-V1.41` | 未测 | `JY8D4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Jy8d4A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-9D3` | 未测 | `J9D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99-GAMING8-D3` | 未测 | `GM8D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Gm8d3A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-GAMING9` | 未测 | `GM9ZH_8M.bin` | `v5.6(19968B)` | 有 | `Gm9A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS` | 社区 | `TID3ZH_8M.bin` | `v5.6(19968B)` | 有 | `JingyA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-TITANIUM-D3-V1.21` | 未测 | `TID3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Tid3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99-TITANIUM-D4-V1.21` | 社区 | `TID4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Tid4A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99I-SERVER` | 未测 | `X99ISZH_8M.bin` | `v5.6(19968B)` | 有 | `XisA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-D-D3` | 未测 | `X99MDZH_8M.bin` | `v5.6(19968B)` | 有 | `XmdA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-G-D3-ARGB-V2.2` | 未测 | `MG3V2ZH_8M.bin` | `v5.6(19968B)` | 有 | `Mg3v2A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-G-D4-ARGB-V2.3` | 社区 | `MGV23ZH_8M.bin` | `v5.6(19968B)` | 有 | `Mgv23A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D3` | 未测 | `MGD304ZH_8M.bin` | `v5.6(19968B)` | 有 | `Mgd304A134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D3-ARGB` | 社区 | `MGD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D4` | 未测 | `MGD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-GAMING-D4-ARGB` | 社区 | `MGD4AZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-H-D3` | 社区 | `MHD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Mhd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-ARGB` | 未测 | `JYMPD3AZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-V4.0` | 社区 | `X99MD3ZH_V40_8M.bin` | `v5.6(19968B)` | 有 | `Md3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-V4.1` | 社区 | `X99MD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `JingyA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D3-V5.1` | 社区 | `JYMPD3V5ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D4-V4.1` | 未测 | `MD4V41ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-D4-V5.X` | 未测 | `X99MZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Jingyue-X99M-PLUS-V1.0` | 未测 | `JYMPV10ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-F-X9D-D4` | 社区 | `FX9D4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-X99-K9` | 未测 | `K9D4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-X99-K9-D3` | 未测 | `JXK9D3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17ECA134D` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Juxieshi-X99-MR9D-PLUS-V2.1` | 未测 | `MR9DPZH_8M.bin` | `v5.6(19968B)` | 有 | `Mr9A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Juxieshi-X99-V9S` | 未测 | `JXV9SZH_8M.bin` | `v5.6(19968B)` | 有 | `JxV9sA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Juxieshi-X99-V9S-MV872000` | 未测 | `V9SMVZH_8M.bin` | `v5.6(19968B)` | 有 | `V9sMvA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Kingbox-X99-Ultra-D3` | 社区 | `KBD3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Dd41A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Kingbox-X99-Ultra-D4` | 社区 | `KBUD4ZH_8M.bin` | `v5.6(19968B)` | 有 | `X9Ud4A134Dig` | 无 | Patched(sigA) | OK | 正常 | OK | - |
| `Koenao-X99-D3M4` | 社区 | `D3M4ZH_8M.bin` | `v5.6(19968B)` | 有 | `D3m4A134Dig` | 无 | Orig(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3` | 社区 | `EV3ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CAA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3-V1.23` | 未测 | `EV3V123ZH_8M.bin` | `v5.6(19968B)` | 有 | `Ev3vA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-EV3-V2.0` | 未测 | `EV3V2ZH_8M.bin` | `v5.6(19968B)` | 有 | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-KLX99114` | 未测 | `KL114ZH_8M.bin` | `v5.6(19968B)` | 有 | `Kl114A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-KLX99115` | 未测 | `KL115ZH_8M.bin` | `v5.6(19968B)` | 有 | `Kl115A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99-Turbo-V1.31` | 未测 | `TB131ZH_8M.bin` | `v5.6(19968B)` | 有 | `Tb131A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99D4M4` | 社区 | `D4M4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CAA134D` | 无 | Orig(sigB) | OK | 正常 | OK | - |
| `Koenao-X99E3-V1.4` | 未测 | `X99E3ZH_8M.bin` | `v5.6(19968B)` | 有 | `X99E3A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99Z-V102` | 社区 | `X99ZZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CBA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-X99Z-V102-C612RD25` | 未测 | `X99Z25ZH_8M.bin` | `v5.6(19968B)` | 有 | `X9z25A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-D3M-V1.2` | 社区 | `D3M12ZH_8M.bin` | `v5.6(19968B)` | 有 | `D3mA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-DU99D4-V1.41` | 未测 | `DU99D4ZH_8M.bin` | `v5.6(19968B)` | 有 | `Du99A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V1.2` | 社区 | `ZXD3V12ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CAA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V1.5` | 未测 | `ZXD3V15ZH_8M.bin` | `v5.6(19968B)` | 有 | `Zd15A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V2.0` | 社区 | `ZXD3V2ZH_8M.bin` | `v5.6(19968B)` | 有 | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3-V2.0-X99D3201` | 未测 | `XD3201ZH_8M.bin` | `v5.6(19968B)` | 有 | `Zxd3A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3M-V1.21` | 社区 | `D3M121ZH_8M.bin` | `v5.6(19968B)` | 有 | `D3m121A134Dg` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D3T-V1.01` | 未测 | `ZXD3T101ZH_8M.bin` | `v5.6(19968B)` | 有 | `Sm17CAA134D` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Koenao-ZX-X99D4M4-V1.11` | 未测 | `D4M411ZH_8M.bin` | `v5.6(19968B)` | 有 | `D4m411A134D` | 无 | Orig(sigB) | OK | 正常 | OK | - |
| `PASN-X99-I9T-V1.3` | 未测 | `I9TV13ZH_8M.bin` | `v5.6(19968B)` | 有 | `PasnI9tA134Dig` | 无 | Patched(other) | OK | 正常 | OK | - |
| `PASN-X99-I9T-V1.3-GUI` | 未测 | `I9TGUIZH_8M.bin` | `v5.6(19968B)` | 有 | `I9tA134Dig` | 无 | Patched(other) | OK | 正常 | OK | - |
| `Soyo-X99E-D3` | 未测 | `X99ED3ZH_8M.bin` | `v5.6(19968B)` | 有 | `SoyoA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `TG-X99G581` | 未测 | `G581ZH_8M.bin` | `v5.6(19968B)` | 有 | `G581A134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |
| `Yingjie-ZX-X99D3M-V2.1` | 社区 | `YJD3MZH_8M.bin` | `v5.6(19968B)` | 有 | `Yj3mA134Dig` | 无 | Patched(sigB) | OK | 正常 | OK | - |

## 三、收敛状态与实机验证闭环

1. **`A134C001` `MSR 0x620` 修复与 `v5.5`/`v5.6` 基线**
   - 全部 **114** 款标准主板已统一升级至 `A134C001 v5.6` / `A134S3Pei v5.6`（含 `SmPwrSnap v2` 遥测、`EndOfDxe` 采样、16-bit `Tau` 修复与 `SmPerfMode` 支持）；双路主板同步升级 `X99MpAll v5.6`（默认甜点参数保持一致）。
2. **活跃 NVRAM（`FV0/FV1` 与链表尾节点）全同步与归零恢复**
   - 全部 114 款主板活跃 `FV0/FV1` 的 `StdDefaults` 与 `Setup`/`IntelSetup` 活跃尾节点均已全量恢复并对齐 `StdDefaults`（清除实机备份尾节点残留的旧机历史设置，0 字节差异），首刷即可按干净默认生效无需依赖清 CMOS。
3. **`PpmInitialize` 与 PE CheckSum 统一收口**
   - 全部 107 款适用主板主镜像已统一应用 3 点补丁并重算 PE OptionalHeader `CheckSum`；仅 7 款特殊兼容性主板（`Angxun-X99M-DM3-V3.2`、`Huananzhi-X99-QD3`、`Huananzhi-X99-QD4-V1.0`、`Huananzhi-X99-QD4-V3.0`、`Koenao-X99-D3M4`、`Koenao-X99D4M4`、`Koenao-ZX-X99D4M4-V1.11`）保留原厂 `PpmInitialize` 搭配 `A134C001 v5.5`/`v5.6`。
4. **使用 `tools/运行态诊断.bat` 打通实机反馈闭环**
   - 玩家在 Windows 下以管理员运行 `tools/运行态诊断.bat` 即可免 UEFI Shell 读取 `*A134D`/`*Dig`/`*Log` 运行态变量、GPT/UEFI 与 `mcupdate` 旁路状态，用于加速完成剩余 68 款未实机主板的验证。
