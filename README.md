<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 定制 BIOS（SnowMod-X99BIOS）</h1>

  <p>🌐 <strong>中英双语菜单</strong> · ⚡ <strong>全动态鸡血与 IA/CLR/SA 三路独立调压</strong> · 🔓 <strong>隐藏菜单解锁</strong> · 🚀 <strong>原生 ReBAR 开箱即用</strong> · 🛠️ <strong>一键刷写套件</strong></p>

  <p>
    <strong>系列简称</strong>：<strong>Snow X99</strong> ｜ <strong>GitHub 仓库</strong>：<a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>官网门户</strong>：<a href="https://snow930.github.io/">snow930.github.io</a>（<a href="https://snow930.github.io/boards/">固件库</a> · <a href="https://snow930.github.io/guides/">教程</a> · <a href="https://snow930.github.io/changelog/">更新公告</a>）<br>
    English version: <a href="README_EN.md">README_EN.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20玩家实测打卡-招募墙%20%2F%20反馈-2EA043?style=flat-square" alt="玩家实测打卡"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20支持项目-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

**Snow X99**（仓库名：`SnowMod-X99BIOS`）是专为 Intel LGA2011-3（X99）平台打造的深度定制开源 BIOS 系列。基于各品牌原厂 BIOS 进行重构与调优，**免去手动外挂 EFI 鸡血驱动的繁琐流程**，刷入后即可直接在 BIOS 菜单中调节核心/缓存负压与超频参数，提供开箱即用的双语定制固件与一键刷写套件。

---

### ✨ Snow X99 核心特性

* 🌐 **中英双语菜单（新版全面 0 缺字）**：提供完整中文/双语界面；主力及新近定制型号（如 AD3、2D3、DD31、精粤全系、科脑全系等）均内置 SimSun 16px 点阵字库，实现全量双语 0 缺字显示。
* ⚡ **全动态鸡血 + IA/CLR/SA 三路独立调压**：仓库中 **31 套方案**（含全部未实机测试板及已实机升级的 `TF V3R` / `BD3` / `F8` 等）默认搭载 **`A134C001` v5** 全动态睿频与三路调压引擎（双路主板 `DD41 V1.0` / `精粤 8D3/2.5G` / `劲鲨 8D3` / `劲鲨 X99 V1.0` 搭配 `Dd41MpAll` / `J8d3MpAll` / `Js8d3MpAll` 同步伴随驱动），支持在 BIOS 菜单内直接调节 **CPU 核心（IA）**、**缓存/环形总线（CLR）** 与 **非核心/系统代理（SA）** 三路 `[-]` 负压（`5–110 mV`）以及 IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` 功耗墙同步。**其余 8 款此前已获实机/社区稳定性验证的主板**（`X99-TF V3.0 初版`、`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）主镜像保留原实测版经典 **`A134C001`**（`IA/CLR` 双路独立负压，规避 [Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5) 等潜在回归风险）；其中除 `X99-QD4` 仅保留纯实测版外，其余 7 款均在各自目录与 Windows 刷写脚本中额外提供可选 `*_V5_8M.bin` / `*_V5.ROM`（⚠️ 暂未实机测试）。
* 🔓 **隐藏超频与内存菜单解锁**：开放 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 及 `Memory Timings & Voltage Override` 等隐藏选项，部分型号同步调优 PCIe ASPM/L1 与内存稳定性默认值。
* 🚀 **原生 ReBAR 为主（免工具）**：绝大多数型号保留或移植官方原生 `PciBus` 引擎，配合 `Above 4G Decoding` 开箱自动启用 Resizable BAR，清 CMOS 不失效；少数早期基底（`X99-TF V3.0` 初版、`X99-PF7`）采用 `ReBarDxe + ReBarState.exe` 方案。
* 🛠️ **微码精简与一键刷写套件**：多款型号已清理冗余 Haswell-EP（`0x306F2`）微码并同步更新 FIT 表（保留 Broadwell-EP V4 微码）；全系目录均随附 16MB `.ROM` 与 8MB `*_8M.bin` 双固件、FPT 工具、`*_BIOS_ONLY.bat` / `*_FULL.bat` 一键脚本及 `WIN11_MCUPDATE_TOGGLE.bat`（Win11 微码开关），`bak/` 目录保留原厂/初始底包供校验与回退。

---

### 🚀 3 步快速开始

1. **核对型号**：在下表点击你的主板型号，确认硬件版本与注意事项（**华南 TF V1/V2/V3 严禁与 V6.0 互刷**）。
2. **下载套件**：点击对应行的 **[刷写套件]** 下载 `*-flash-kit.zip`（内含 8MB/16MB 固件、FPT 工具及 Win11 微码开关）。
3. **一键刷写**：解压后**右键以管理员身份运行 `*_BIOS_ONLY.bat`**（仅刷 8MB BIOS 区，保留原机 ME/MAC 且风险最低），重启进 BIOS 载入默认设置即可。

> ✅ **玩家实测打卡与反馈入口**：刷入成功或遇到任何问题？欢迎反馈你的实机配置与点亮结果，帮助将 `⚠️ 未实机测试` 升级为 `✅ 社区已实测`！
> - **待实测主板招募墙（一键带模板打卡）**：[https://snow930.github.io/community/#untested-boards-title](https://snow930.github.io/community/#untested-boards-title)
> - **实机验证 / 晒图与 `.zip` 日志分享（GitHub Discussions）**：[提交实测打卡贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%0A-+FID%EF%BC%9A%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0)（支持直接拖拽截图与备份压缩包）
> - **提交原厂 BIOS 求适配**：[发起求适配贴 ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=ideas&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+%E4%B8%BB%E6%9D%BF%E4%BF%A1%E6%81%AF%0A-+%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7%EF%BC%9A%0A-+FID%EF%BC%88%E5%A6%82%E5%B7%B2%E6%9C%89%EF%BC%89%EF%BC%9A%0A-+PCB+%E5%9E%8B%E5%8F%B7%E4%B8%8E%E7%89%88%E6%9C%AC%EF%BC%9A%E8%AF%B7%E6%8F%90%E4%BE%9B+PCB+%E4%B8%9D%E5%8D%B0%E5%8F%8A%E6%B8%85%E6%99%B0%E7%85%A7%E7%89%87%0A-+CPU+%2F+%E5%86%85%E5%AD%98+%2F+%E6%98%BE%E5%8D%A1%E9%85%8D%E7%BD%AE%EF%BC%9A%0A%0A%23%23+%E5%8E%9F%E5%8E%82+BIOS%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%B8%8B%E8%BD%BD%E5%9C%B0%E5%9D%80%EF%BC%9A%0A-+%E5%8E%9F%E5%8E%82+BIOS+%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%0A-+%E5%BD%93%E5%89%8D+BIOS+%E5%AD%98%E5%9C%A8%E7%9A%84%E9%97%AE%E9%A2%98%EF%BC%9A%0A%0A%23%23+%E5%A4%87%E4%BB%BD%E4%B8%8E%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82%0A-+%E6%98%AF%E5%90%A6%E5%B7%B2%E4%BD%BF%E7%94%A8%E7%BC%96%E7%A8%8B%E5%99%A8%E5%AE%8C%E6%95%B4%E5%A4%87%E4%BB%BD%EF%BC%9A%0A-+%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%EF%BC%9A%E8%AF%B7%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E5%90%8E%E4%B8%8A%E4%BC%A0%EF%BC%8C%E5%88%B7%E5%86%99%E5%89%8D%E5%8A%A1%E5%BF%85%E4%BF%9D%E7%95%99%E5%8E%9F%E5%8E%82%E5%A4%87%E4%BB%BD%0A-+%E5%B8%8C%E6%9C%9B%E9%80%82%E9%85%8D%E7%9A%84%E5%8A%9F%E8%83%BD%EF%BC%9A%0A-+%E5%85%B6%E4%BB%96%E8%AF%B4%E6%98%8E%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A) ｜ **Bug / 异常反馈**：[提交 GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **图形化固件检索 & 教程站**：[固件库](https://snow930.github.io/boards/) · [防变砖图文教程](https://snow930.github.io/guides/) · [更新公告](https://snow930.github.io/changelog/)

---

### 🏷️ 命名与版本约定

本仓库所有 `V3.0` / `V3R` 等版本号均指**本仓库魔改版**，并非主板厂商原厂版本号：

* **固件镜像**：`<主板代号>ZH[_版本].ROM`（16MB 整片固件）与 `<主板代号>ZH[_版本]_8M.bin`（8MB 纯 BIOS 区，推荐优先刷写），例如 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`。
  * **原版默认版（`*_DEF.ROM` / `*_DEF_8M.bin`）**：仓库全部 38 款主板均额外提供 **`_DEF`** 伴随版——完整保留双语字库、`A134C001`/双路调压、微码精简、原生 ReBAR 与隐藏菜单解锁等全部魔改功能，同时**将四重默认存储全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。运行任意 `FLASH_WINDOWS_*.bat` 或 DOS `X_*.bat` 均可交互选择甜点默认版或原版默认版。
* **一键刷写套件**：`X99-<型号>-flash-kit.zip`（`*_BIOS_ONLY.bat` 仅刷 8MB BIOS 区；`*_FULL.bat` / `FLASH_WINDOWS.bat` 整片 16MB 刷写）。
* **ReBAR 方案**：
  * **原生（免工具）**：原生 `PciBus` 引擎，联动 `Above 4G Decoding` 开机自动生效。
  * **ReBarDxe + 工具**：外挂驱动方案，清 CMOS 后需重新运行 `ReBarState.exe`。
* **原厂基底备份（`bak/`）**：各主板目录内的 `bak/` 文件夹均存放对应原厂（或初始汉化底包）BIOS，供前 8MB IFD/ME 校验对比与回退使用。

---

### 📋 支持主板一览（共 10 品牌 / 38 款主板）

#### 华南金牌 (Huananzhi)（9）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md"><strong>X99-TF V3.0</strong>（⭐V3R 原生版 · TF V1/V2/V3 推荐 · 移植 V6.0 原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 已实机验证</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-TF+V3.0+%28Huananzhi-X99-TF-V3.0-ReBAR-Native%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-TF+V3.0%0A-+FID%EF%BC%9AHuananzhi-X99-TF-V3.0-ReBAR-Native%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-tf-v3-0-rebar-native%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%8D%8E%E5%8D%97+X99-TF+V1%2FV2%2FV3+%E4%B8%8E+V6.0+%E7%A1%AC%E4%BB%B6%E8%AE%BE%E8%AE%A1%E4%B8%8D%E5%90%8C%EF%BC%8C%E4%B8%A5%E7%A6%81%E4%BA%92%E5%88%B7%EF%BC%9B%E8%AF%B7%E6%8C%89+PCB+%E7%89%88%E6%9C%AC%E9%80%89%E6%8B%A9%E4%B8%93%E7%94%A8%E6%96%B9%E6%A1%88%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-T8+GAMING+V6.0+%28Huananzhi-X99-T8-V6.0%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-T8+GAMING+V6.0%0A-+FID%EF%BC%9AHuananzhi-X99-T8-V6.0%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-t8-v6-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%8D%8E%E5%8D%97+X99-TF+V1%2FV2%2FV3+%E4%B8%8E+V6.0+%E7%A1%AC%E4%BB%B6%E8%AE%BE%E8%AE%A1%E4%B8%8D%E5%90%8C%EF%BC%8C%E4%B8%A5%E7%A6%81%E4%BA%92%E5%88%B7%EF%BC%9B%E8%AF%B7%E6%8C%89+PCB+%E7%89%88%E6%9C%AC%E9%80%89%E6%8B%A9%E4%B8%93%E7%94%A8%E6%96%B9%E6%A1%88%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README.md"><strong>X99-T8 GAMING V2.0</strong>（老款初版 · <code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-T8+GAMING+V2.0+%28G3X99916%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-T8+GAMING+V2.0%0A-+FID%EF%BC%9AG3X99916%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-t8-v2-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README.md"><strong>X99-AD3</strong>（10相供电 V1/V2 通用 / V4.4 · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-AD3+%28X9AD3008%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-AD3%0A-+FID%EF%BC%9AX9AD3008%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-ad3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9AX99-AD3+V1%2FV2%EF%BC%8810+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8E+V3.0%EF%BC%886+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8D%E5%8F%AF%E4%BA%92%E5%88%B7%EF%BC%8C%E8%AF%B7%E6%A0%B8%E5%AF%B9+PCB+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%BE%9B%E7%94%B5%E8%A7%84%E6%A0%BC%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README.md"><strong>X99-AD3 V3.0</strong>（6相供电 · <code>X9AD3010</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-AD3+V3.0+%28X9AD3010%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-AD3+V3.0%0A-+FID%EF%BC%9AX9AD3010%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-ad3-v3-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9AX99-AD3+V1%2FV2%EF%BC%8810+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8E+V3.0%EF%BC%886+%E7%9B%B8%E4%BE%9B%E7%94%B5%EF%BC%89%E4%B8%8D%E5%8F%AF%E4%BA%92%E5%88%B7%EF%BC%8C%E8%AF%B7%E6%A0%B8%E5%AF%B9+PCB+%E7%89%88%E6%9C%AC%E4%B8%8E%E4%BE%9B%E7%94%B5%E8%A7%84%E6%A0%BC%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README.md"><strong>X99-BD3</strong>（<code>V1.35</code> / <code>X9BD3011</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-BD3+%28X9BD3011%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-BD3%0A-+FID%EF%BC%9AX9BD3011%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-bd3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4/README.md"><strong>X99-QD4 V1.0</strong>（<code>H81X9903</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-QD4+V1.0+%28H81X9903%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-QD4+V1.0%0A-+FID%EF%BC%9AH81X9903%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-qd4%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README.md"><strong>X99-F8 V5.0</strong>（<code>G3X99916</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-F8+V5.0+%28G3X99916%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-F8+V5.0%0A-+FID%EF%BC%9AG3X99916%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-f8-v5-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README.md"><strong>X99-CD4 GAMING V1.0</strong>（<code>X9CD4002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-CD4+GAMING+V1.0+%28X9CD4002%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8D%8E%E5%8D%97%E9%87%91%E7%89%8C+X99-CD4+GAMING+V1.0%0A-+FID%EF%BC%9AX9CD4002%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhuananzhi-x99-cd4-gaming%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 精粤 (Jingyue)（9）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README.md"><strong>X99M-PLUS D4 V4.1</strong>（<code>X9MP2009</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M-PLUS+D4+V4.1+%28X9MP2009%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M-PLUS+D4+V4.1%0A-+FID%EF%BC%9AX9MP2009%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d4-v4-1%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M-PLUS+D4+V5.X+%28X9MP2014%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M-PLUS+D4+V5.X%0A-+FID%EF%BC%9AX9MP2014%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d4-v5-x%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong>（<code>X9MP2004</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M-PLUS+D3+V3.1+%2F+V4.0+%28X9MP2004%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M-PLUS+D3+V3.1+%2F+V4.0%0A-+FID%EF%BC%9AX9MP2004%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d3-v4-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong>（<code>X9MP2009</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M-PLUS+D3+V4.1+%2F+V4.2+%28X9MP2009%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M-PLUS+D3+V4.1+%2F+V4.2%0A-+FID%EF%BC%9AX9MP2009%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-plus-d3-v4-1%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README.md"><strong>X99-8D3 / 2.5G</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99-8D3+%2F+2.5G+%28Jingyue-X99-8D3-2.5G%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99-8D3+%2F+2.5G%0A-+FID%EF%BC%9AJingyue-X99-8D3-2.5G%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99-8d3-2-5g%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong>（D4 兼容）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99-TI+D3+PLUS+%2F+TI+D4+PLUS+%28Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99-TI+D3+PLUS+%2F+TI+D4+PLUS%0A-+FID%EF%BC%9AJingyue-X99-TI-D3-PLUS-TI-D4-PLUS%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99-ti-d3-plus-ti-d4-plus%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M+GAMING+D3%2FARGB+%28X9MPS007%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M+GAMING+D3%2FARGB%0A-+FID%EF%BC%9AX9MPS007%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-gaming-d3-argb%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README.md"><strong>X99M GAMING D4</strong>（<code>X9MPA002</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M+GAMING+D4+%28X9MPA002%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M+GAMING+D4%0A-+FID%EF%BC%9AX9MPA002%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-gaming-d4%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README.md"><strong>X99M-H D3</strong>（<code>X99H8816</code> · 重定位原生 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%B2%BE%E7%B2%A4+X99M-H+D3+%28X99H8816%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%B2%BE%E7%B2%A4+X99M-H+D3%0A-+FID%EF%BC%9AX99H8816%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingyue-x99m-h-d3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 昂迅 (Angxun)（7）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Angxun-X99-XD3/README.md"><strong>X99-XD3</strong></a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-XD3+%28X9XD3003%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-XD3%0A-+FID%EF%BC%9AX9XD3003%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-xd3%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.02/README.md"><strong>X99-2D3 V1.02</strong></a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-2D3+V1.02+%28X92D3006%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-2D3+V1.02%0A-+FID%EF%BC%9AX92D3006%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-2d3-v1-02%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README.md"><strong>X99-DD31 V1.1</strong>（双路主板）</a></td>
      <td>原生（免工具）</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-DD31+V1.1+%28X9D31005%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-DD31+V1.1%0A-+FID%EF%BC%9AX9D31005%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-dd31-v1-1%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README.md"><strong>X99-DD41 V1.0</strong>（双路主板 / <code>X9D41005</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-DD41+V1.0+%28X9D41005%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-DD41+V1.0%0A-+FID%EF%BC%9AX9D41005%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-dd41-v1-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README.md"><strong>X99-P8D3</strong>（<code>V2.2</code> / <code>XP8D3005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-P8D3+%28XP8D3005%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-P8D3%0A-+FID%EF%BC%9AXP8D3005%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-p8d3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3/README.md"><strong>X99-P3</strong>（<code>V5.23</code> / <code>X99P3005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99-P3+%28X99P3005%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99-P3%0A-+FID%EF%BC%9AX99P3005%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99-p3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README.md"><strong>X99M-DM3 V3.2</strong>（<code>X9DM3008</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%98%82%E8%BF%85+X99M-DM3+V3.2+%28X9DM3008%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%98%82%E8%BF%85+X99M-DM3+V3.2%0A-+FID%EF%BC%9AX9DM3008%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fangxun-x99m-dm3-v3-2%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 科脑 (KOENAO)（3）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Koenao-X99D4M4/README.md"><strong>X99D4M4</strong>（<code>ZX-X99D4M4 V1.13</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%A7%91%E8%84%91+X99D4M4+%28X99M4004%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%A7%91%E8%84%91+X99D4M4%0A-+FID%EF%BC%9AX99M4004%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99d4m4%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README.md"><strong>X99-EV3</strong>（<code>ZX-99EV3 V1.51</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%A7%91%E8%84%91+X99-EV3+%28A9EV3403%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%A7%91%E8%84%91+X99-EV3%0A-+FID%EF%BC%9AA9EV3403%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99-ev3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README.md"><strong>X99-D3M4</strong>（<code>X99M4005</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%A7%91%E8%84%91+X99-D3M4+%28X99M4005%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%A7%91%E8%84%91+X99-D3M4%0A-+FID%EF%BC%9AX99M4005%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fkoenao-x99-d3m4%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 劲鲨 (JINGSHA)（3）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingsha-X99-8D3/README.md"><strong>X99-8D3</strong>（双路主板 / <code>KLX99017</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8A%B2%E9%B2%A8+X99-8D3+%28KLX99017%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8A%B2%E9%B2%A8+X99-8D3%0A-+FID%EF%BC%9AKLX99017%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-8d3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README.md"><strong>X99-D8I+</strong>（<code>X99-D007</code> · 同源移植 ReBAR）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8A%B2%E9%B2%A8+X99-D8I%2B+%28X99-D007%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8A%B2%E9%B2%A8+X99-D8I%2B%0A-+FID%EF%BC%9AX99-D007%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-d8i-plus%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README.md"><strong>X99 V1.0</strong>（<code>KLX99018</code> · 同源移植 ReBAR + <code>Js8d3MpAll</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%8A%B2%E9%B2%A8+X99+V1.0+%28KLX99018%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%8A%B2%E9%B2%A8+X99+V1.0%0A-+FID%EF%BC%9AKLX99018%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjingsha-x99-v1-0%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 火神革命 (HSGM)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="HSGM-X99-PF7/README.md"><strong>X99-PF7</strong>（NATIVE 版同源移植 ReBAR）</a></td>
      <td>原生（免工具）/ ReBarDxe 双版</td>
      <td>✅ 社区已实测</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%81%AB%E7%A5%9E%E9%9D%A9%E5%91%BD+X99-PF7+%28HSGM-X99-PF7%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%81%AB%E7%A5%9E%E9%9D%A9%E5%91%BD+X99-PF7%0A-+FID%EF%BC%9AHSGM-X99-PF7%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fhsgm-x99-pf7%2F%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 黑金刚 (KINGBOX)（2）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D4/README.md"><strong>X99 Ultra D4</strong>（<code>X9UD4001</code> · 仅 8MB BIOS 区）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E9%BB%91%E9%87%91%E5%88%9A+X99+Ultra+D4+%28X9UD4001%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E9%BB%91%E9%87%91%E5%88%9A+X99+Ultra+D4%0A-+FID%EF%BC%9AX9UD4001%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fkingbox-x99-ultra-d4%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E6%9C%AC%E6%96%B9%E6%A1%88%E4%BB%85%E6%8F%90%E4%BE%9B+8MB+%E7%BA%AF+BIOS+%E5%8C%BA%EF%BC%8C%E6%97%A0+16MB+%E6%95%B4%E7%89%87+ROM%EF%BC%9B%E8%AF%B7%E4%BB%85%E4%BD%BF%E7%94%A8+*_BIOS_ONLY.bat%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-D3/README.md"><strong>X99 D3</strong>（<code>X9UD3001</code> · 仅 8MB BIOS 区）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/Kingbox-X99-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E9%BB%91%E9%87%91%E5%88%9A+X99+D3+%28X9UD3001%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E9%BB%91%E9%87%91%E5%88%9A+X99+D3%0A-+FID%EF%BC%9AX9UD3001%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fkingbox-x99-d3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E6%9C%AC%E6%96%B9%E6%A1%88%E4%BB%85%E6%8F%90%E4%BE%9B+8MB+%E7%BA%AF+BIOS+%E5%8C%BA%EF%BC%8C%E6%97%A0+16MB+%E6%95%B4%E7%89%87+ROM%EF%BC%9B%E8%AF%B7%E4%BB%85%E4%BD%BF%E7%94%A8+*_BIOS_ONLY.bat%E3%80%82+%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 梅捷 (SOYO)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Soyo-X99E-D3/README.md"><strong>SY-X99E-D3</strong>（<code>X9P31003</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E6%A2%85%E6%8D%B7+SY-X99E-D3+%28X9P31003%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E6%A2%85%E6%8D%B7+SY-X99E-D3%0A-+FID%EF%BC%9AX9P31003%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fsoyo-x99e-d3%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 巨械师 (MACHINIST)（2）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Juxieshi-X99-K9/README.md"><strong>X99-K9 D4</strong>（<code>X9XK9008</code> / <code>V5.2</code> · 修复 FIT 偏移）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%B7%A8%E6%A2%B0%E5%B8%88+X99-K9+D4+%28X9XK9008%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%B7%A8%E6%A2%B0%E5%B8%88+X99-K9+D4%0A-+FID%EF%BC%9AX9XK9008%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjuxieshi-x99-k9%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README.md"><strong>F-X9D-D4</strong>（<code>FX9D1001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E5%B7%A8%E6%A2%B0%E5%B8%88+F-X9D-D4+%28FX9D1001%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E5%B7%A8%E6%A2%B0%E5%B8%88+F-X9D-D4%0A-+FID%EF%BC%9AFX9D1001%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Fjuxieshi-f-x9d-d4%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

#### 爱国者 (aigo)（1）

<table>
  <thead>
    <tr>
      <th align="left" width="380">主板型号与说明（点击查看详情）</th>
      <th align="left" width="142">ReBAR 方案</th>
      <th align="left" width="166">验证状态</th>
      <th align="left" width="96">下载</th>
      <th align="left" width="96">反馈打卡</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Aigo-X99-D3MAX/README.md"><strong>X99-D3MAX</strong>（<code>X9MD3001</code>）</a></td>
      <td>原生（免工具）</td>
      <td>⚠️ 未实机测试</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">刷写套件</a></td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=show-and-tell&amp;title=%5BX99+%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1%5D+%E7%88%B1%E5%9B%BD%E8%80%85+X99-D3MAX+%28X9MD3001%29&amp;body=%23%23+%E4%B8%BB%E6%9D%BF%E4%B8%8E%E5%9B%BA%E4%BB%B6%0A-+%E4%B8%BB%E6%9D%BF%EF%BC%9A%E7%88%B1%E5%9B%BD%E8%80%85+X99-D3MAX%0A-+FID%EF%BC%9AX9MD3001%0A-+%E5%9B%BA%E4%BB%B6%E9%A1%B5%EF%BC%9Ahttps%3A%2F%2Fsnow930.github.io%2Fboards%2Faigo-x99-d3max%2F%0A-+%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A1%B9%EF%BC%9A%E5%B0%9A%E6%9C%AA%E5%9C%A8%E5%AE%9E%E6%9C%BA%E5%AE%8C%E6%95%B4%E9%AA%8C%E8%AF%81%EF%BC%9B%E5%88%B7%E5%89%8D%E8%AF%B7%E5%A4%87%E4%BB%BD%E5%8E%9F%E5%8E%82%E5%9B%BA%E4%BB%B6%EF%BC%8C%E5%B9%B6%E5%BB%BA%E8%AE%AE%E5%A4%87%E5%A5%BD+CH341A+%E7%BC%96%E7%A8%8B%E5%99%A8%E3%80%82%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E9%85%8D%E7%BD%AE%0A-+CPU%EF%BC%9A%0A-+%E5%86%85%E5%AD%98%EF%BC%9A%E5%93%81%E7%89%8C+%2F+%E5%9E%8B%E5%8F%B7+%2F+%E5%AE%B9%E9%87%8F+%2F+%E9%A2%91%E7%8E%87+%2F+%E6%8F%92%E6%A7%BD%0A-+%E6%98%BE%E5%8D%A1%EF%BC%9A%0A-+%E7%94%B5%E6%BA%90%E4%B8%8E%E6%95%A3%E7%83%AD%EF%BC%9A%0A%0A%23%23+%E5%AE%9E%E6%B5%8B%E7%BB%93%E6%9E%9C%0A-+%E5%88%B7%E5%86%99%E6%96%B9%E5%BC%8F%E4%B8%8E%E5%8E%9F%E5%8E%82+BIOS+%E5%A4%87%E4%BB%BD%E6%83%85%E5%86%B5%EF%BC%9A%0A-+%E7%82%B9%E4%BA%AE%E7%BB%93%E6%9E%9C%EF%BC%9A%0A-+%E5%85%A8%E6%A0%B8%E7%9D%BF%E9%A2%91+%2F+%E9%99%8D%E5%8E%8B+%2F+ReBAR+%E7%AD%89%E5%8A%9F%E8%83%BD%E9%AA%8C%E8%AF%81%EF%BC%9A%0A-+%E7%A8%B3%E5%AE%9A%E6%80%A7%E6%B5%8B%E8%AF%95%E4%B8%8E%E8%B7%91%E5%88%86%EF%BC%9A%0A-+%E9%97%AE%E9%A2%98%E4%B8%8E%E6%97%A5%E5%BF%97%EF%BC%9A%E5%8F%AF%E5%B0%86+BIOS+%E5%A4%87%E4%BB%BD%E3%80%81%E9%85%8D%E7%BD%AE%E6%88%96%E6%97%A5%E5%BF%97%E6%89%93%E5%8C%85%E4%B8%BA+.zip+%E4%B8%8A%E4%BC%A0">打卡反馈</a></td>
    </tr>
  </tbody>
</table>

> **验证状态说明**：`已实机验证` = 作者本人实机刷写验证；`社区已实测` = B站网友 / 群友实机反馈通过；`未实机测试` = 暂无实机反馈。  
> 📢 **诚邀实机打卡**：如果你成功刷入并点亮了列表中标记 `⚠️ 未实机测试`（或任意型号）的固件，欢迎前往 **[待实测主板招募墙](https://snow930.github.io/community/#untested-boards-title)** 或 **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** 提交 CPU / 内存 / 显卡配置与截图（如支持 ReBAR、全核睿频、负压参数等），确认后将点亮标记为 `✅ 社区已实测`！

<details>
<summary>🔍 点击展开：各主板详细基底、微码、镜像直链与调优清单</summary>

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native**（`V3R`）— [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)，镜像 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- 主板：华南金牌 X99-TF V3.0 主板（社区反馈兼容 V1/V2，禁刷 V6）
- 下载：[8MB 镜像][V3R-8M] · [16MB 镜像][V3R-16M] · [完整刷写套件（一键刷写）][V3R-KIT]
- 基底：`TFV30JX.bin` + 移植官方 `TFV60` 的 `PciBus`；E5 v4 微码保留 `0x0B000038`
- ReBAR：原生引擎，开机自动生效；`高级 → PCI 子系统设置` 内有独立开关，免 `ReBarState.exe`
- 亮点：完整保留 V3.0 网卡 / NVMe / NCT5532D 风扇温度监控，已升级 **SnowMod v5**（`A134C001` v5 IA/CLR/SA 三路 `5–110 mV` 负压、默认 `[-]` 符号、IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` 同步、`PpmInitialize` 3 点防锁、解锁 `Form 0x3C0`/`CPU C State`，实机诊断 `TFV3RA134Dg = 0x000013BE`）并同步 V6.0 PCIe L1/ASPM 与内存稳定性默认项

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README.md)，镜像 `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V6.0 主板
- 下载：[8MB 镜像][T8-8M] · [16MB 镜像][T8-16M] · [完整刷写套件（一键刷写）][T8-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `T8V60.bin`（2026-04-17）；E5 v4 微码保留 `0x0B00002E`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：X99-T8 V6.0 专属魔改套件，随附新版 `fparts.txt`；原厂 `X99-T8` DMI 保留；`A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/降压与内存菜单

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README.md)，镜像 `AD3ZH.ROM` / `AD3ZH_8M.bin`
- 主板：华南金牌 X99-AD3（10相供电版，V1/V2 通用 / V4.4）主板
- 下载：[8MB 镜像][AD3-8M] · [16MB 镜像][AD3-16M] · [完整刷写套件（一键刷写）][AD3-KIT]（✅ 社区已实测：超频/鸡血、原生 ReBAR 及内存时序手动调节均已实测通过）
- 基底：官网 `AD3V44.bin`（2023-03-01，`$FID = X9AD3008`）；清理 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 双路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README.md)，镜像 `XD3ZH.ROM` / `XD3ZH_8M.bin`
- 主板：昂迅 X99-XD3 主板
- 下载：[8MB 镜像][XD3-8M] · [16MB 镜像][XD3-16M] · [完整刷写套件（一键刷写）][XD3-KIT]
- 基底：汉化底包 `X9XD3003_ZH_16M.bin`（V2.11）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：主镜像保留已实测全动态经典 `A134C001`（`IntelSetup=0x17EC`）+ IA/CLR 独立调压 + 原生 ReBAR + 解锁隐藏超频/降压与内存菜单；另附可选 `XD3ZH_V5.ROM` / `XD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README.md)，镜像 `2D3ZH.ROM` / `2D3ZH_8M.bin`
- 主板：昂迅 X99-2D3 V1.02 主板
- 下载：[8MB 镜像][2D3-8M] · [16MB 镜像][2D3-16M] · [完整刷写套件（一键刷写）][2D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X92D3006.bin`（V1.02 TPM，2026-07-08）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存菜单

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README.md)，镜像 `DD31ZH.ROM` / `DD31ZH_8M.bin`
- 主板：昂迅 X99-DD31 V1.1 双路主板
- 下载：[8MB 镜像][DD31-8M] · [16MB 镜像][DD31-16M] · [完整刷写套件（一键刷写）][DD31-KIT]
- 基底：官方 `X9D31005.bin`（V1.1 高跑分互刷，2026-01-23）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + 主镜像保留已实测经典 `A134C001` & `Dd31MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，社区双路 E5-2696 v3 关三核/-70 mV 实测 PVE 双路全核 3.6 GHz 正常）+ 解锁隐藏超频/内存菜单；另附可选 `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin`（`A134C001` v5 + `Dd31MpAll_v5` 三路 IA/CLR/SA 负压与双路 PCU CSR，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README.md)，镜像 `DD41ZH.ROM` / `DD41ZH_8M.bin`
- 主板：昂迅 X99-DD41 V1.0 双路主板（`$FID = X9D41005`）
- 下载：[8MB 镜像][DD41-8M] · [16MB 镜像][DD41-16M] · [完整刷写套件（一键刷写）][DD41-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `X9D41005.bin`（V1.0，2024-06-02）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：同源移植 `Angxun-X99-DD31` 原生 `PciBus`（`GetPolicy` 按 `Setup` 长度 `0x7E→0x7D` 与 33 处字段偏移整体 `-1` 重定位，ReBAR 绑定至 `大于 4G 地址解码`；菜单无独立 ReBAR 选项属正常设计，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` v5 & `Dd41MpAll` 双路全动态鸡血/负压（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 5–110 mV + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` + 四重默认值同步调优

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README.md)，镜像 `PF7ZH.ROM` / `PF7ZH_8M.bin`（`ReBarDxe` 版）及 `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin`（原生 `PciBus` 版）
- 主板：火神革命 X99-PF7 主板
- 下载：[8MB 镜像][PF7-8M] · [16MB 镜像][PF7-16M] · [完整刷写套件（一键刷写）][PF7-KIT]
- 基底：汉化底包 `火神革命X99_PF7_ZH_16M.rom`（2021-06-28）；E5 v4 微码保留 `0x0B000038`
- ReBAR：`PF7ZH_NATIVE` 版已移植同源原生 `PciBus` 并绑定 `Above 4G`（免 `ReBarState.exe`，⚠️ 暂未实机测试）；原 `PF7ZH` 版保留 `ReBarDxe` + `ReBarState.exe`（清 CMOS 后需重新运行工具）
- 亮点：按 TF V3.0 / V3R 体系集成经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 独立调压）+ 双方案 ReBAR（主镜像保留已实测设置）；另附可选 `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`，⚠️ 暂未实机测试）

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README.md)，镜像 `X99MZH.ROM` / `X99MZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V5.X 主板
- 下载：[8MB 镜像][X99M-8M] · [16MB 镜像][X99M-16M] · [完整刷写套件（一键刷写）][X99M-KIT]（⚠️ 暂未实机测试）
- 基底：官网 2024-06-14 版套件原厂 `JGINYUE_X99M.bin`（`$FID = X9MP2014`，同步 `JX_BIOS.bin` 微码清理）；E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + 16px 点阵 0 缺字 + `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）替换原固定 -30 mV 驱动 + 解锁隐藏超频/内存菜单 + 默认关闭 ASPM / L1

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README.md)，镜像 `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- 主板：精粤 X99M-PLUS D3 V3.1 / V4.0 主板（`$FID = X9MP2004`）
- 下载：[8MB 镜像][X99MD3-V40-8M] · [16MB 镜像][X99MD3-V40-16M] · [完整刷写套件（一键刷写）][X99MD3-V40-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X9D33104.bin`（2022-02-23，`$FID = X9MP2004`，SMBIOS `V3.1`）；修复错位 `FIT[3..4]` 指针并保留 `MPDT` 与 E5 v4 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：默认启用且禁用 CSM，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（918 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，取代原包 `XFModE5-30Dxe`，支持 IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存时序菜单（`$SPF` `+15` 平移）+ 四重默认值同步调优

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README.md)，镜像 `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- 主板：精粤 X99M-PLUS D3 V4.1/V4.2 主板
- 下载：[8MB 镜像][X99MD3-8M] · [16MB 镜像][X99MD3-16M] · [完整刷写套件（一键刷写）][X99MD3-KIT]（✅ 社区已实测：V4.2 实测一键开启原生 ReBAR 正常）
- 基底：官网 2024-07-03 版套件原厂未鸡血 `JGINYUE_X99M.bin`（`$FID = X9MP2009`，SMBIOS `V4.2`）；移除 `0x306F2 rev 0x3D` 微码并前移对齐后更新 FIT（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `X9MP2014` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CB`，IA/CLR 双路负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `X99MD3ZH_V5.ROM` / `X99MD3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README.md)，镜像 `8D3ZH.ROM` / `8D3ZH_8M.bin`
- 主板：精粤 X99-8D3/2.5G 双路主板
- 下载：[8MB 镜像][8D3-8M] · [16MB 镜像][8D3-16M] · [完整刷写套件（一键刷写）][8D3-KIT]（⚠️ 暂未实机测试）
- 基底：官方 `J9984301.bin`（2024-09-20）；E5 v4 微码保留 `0x0B00002E`，清理 `0x306F2` 微码并同步更新 FIT
- ReBAR：官方原生 `PciBus`（免工具）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` v5 & `J8d3MpAll` v5 双路全动态鸡血/负压（`IntelSetup=0x17C5`，IA/CLR/SA 三路 `[-]` 负压 + 双路 PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存菜单

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)，镜像 `TID3ZH.ROM` / `TID3ZH_8M.bin`
- 主板：精粤 X99-TI D3 PLUS 主板（兼容 X99-TI D4 PLUS：D4 PLUS 可直接刷入本 D3 PLUS 固件正常使用）
- 下载：[8MB 镜像][TID3-8M] · [16MB 镜像][TID3-16M] · [完整刷写套件（一键刷写）][TID3-KIT]（✅ 社区已实测：TI D3 PLUS 点亮可用；社区反馈 TI D4 PLUS 亦可直接刷入正常使用）
- 基底：官网 2025-08-14 版原厂 `J99TI302.bin`（支持安全启动）；清理 `0x306F2 rev 0x43` 微码与 `FIT[5]`，保留 E5 v4 `0x406F1 rev 0x0B000036`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + 主镜像保留已实测经典 `A134C001`（`IntelSetup=0x17CA`，IA/CLR 全动态鸡血/负压）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override` + 四重默认值同步调优；另附可选 `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin`（v5 IA/CLR/SA 三路负压 + PCU CSR `0x0A0040E8/EC`，⚠️ 暂未实机测试）

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README.md)，镜像 `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- 主板：精粤 X99M GAMING D3/ARGB 主板（`X9MPS007` / `V3.1`）
- 下载：[8MB 镜像][MGD3-8M] · [16MB 镜像][MGD3-16M] · [完整刷写套件（一键刷写）][MGD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网 `X9MPS007.bin`（2026-03-18，`V3.1`）；移除 `0x306F2 rev 0x3D` 微码并更新 `FIT`（保留 `MPDT`），E5 v4 微码保留 `0x0B000038`
- ReBAR：官方原生 `PciBus` 开箱默认启用（免 `ReBarDxe` 与 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）取代固定 `Ser8989_DXETurboHack` + 解锁 `OverClocking Feature`/`XE Ratio Limit` + 四重默认值同步调优

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README.md)，镜像 `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- 主板：科脑 X99D4M4（`ZX-X99D4M4 V1.13` / `X99M4004`）主板
- 下载：[8MB 镜像][D4M4-8M] · [16MB 镜像][D4M4-16M] · [完整刷写套件（一键刷写）][D4M4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99D4M4.ROM`（2023-10-30）；清理 `0x306F2 rev 0x43` 微码，保留 `0x406F1 rev 0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README.md)，镜像 `EV3ZH.ROM` / `EV3ZH_8M.bin`
- 主板：科脑 / PlexHD X99-EV3（`ZX-99EV3 V1.51` / `A9EV3403`）主板
- 下载：[8MB 镜像][EV3-8M] · [16MB 镜像][EV3-16M] · [完整刷写套件（一键刷写）][EV3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `ZX-99EV3_V1.51.rom`（2023-03-31）；清理 `0x306F2 rev 0x43` 微码（保留 `MPDT`），保留 `0x406F1 rev 0x0B000036`
- ReBAR：移植 `TF_V3R` 原生 `PciBus`（直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字 + `A134C001` v5（`IntelSetup=0x17CA`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁 `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` 及 `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README.md)，镜像 `BD3ZH.ROM` / `BD3ZH_8M.bin`
- 主板：华南金牌 X99-BD3（`V1.35` / `X9BD3011`）主板
- 下载：[8MB 镜像][BD3-8M] · [16MB 镜像][BD3-16M] · [完整刷写套件（一键刷写）][BD3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X9BD3011.bin`（2023-11-18）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（915 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单与四重默认同步

**Huananzhi-X99-QD4** — [`Huananzhi-X99-QD4/`](Huananzhi-X99-QD4/README.md)，镜像 `QD4ZH.ROM` / `QD4ZH_8M.bin`（`SnowMod-QD4-12`，✅ 社区已实测）
- 主板：华南金牌 X99-QD4 V1.0（`H81X9903`）主板
- 下载：[8MB 镜像][QD4-8M] · [16MB 镜像][QD4-16M] · [完整刷写套件（一键刷写）][QD4-KIT]（✅ 社区实机验证：`E5-2660 v3` 鸡血 + 原生 ReBAR 均正常）
- 基底：官网 `X99-QD4V1.022-10-10.rar` 内 `QD4V10.bin`（2022-10-10）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源原生 `PciBus`（`TF V3R` 同源；该板原厂 `PciBus` 与 `TF V3.0`/`PF7` 逐字节相同且不含 ExtCap `0x15`，故走路径 B），直接绑定至 `大于 4G 地址解码 / Above 4G Decoding` 单开关联动：BIOS 菜单中“大于 4G 地址解码”下方无独立 ReBAR 选项属正常设计，默认已开启且禁用 CSM，进系统看 GPU-Z 即可验证，免 `ReBarState.exe`
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（918 字形）+ 经典 `A134C001` 动态鸡血/IA·CLR 负压 + 原厂 `PpmInitialize` 完整保留（规避 1.2 GHz 锁频）+ 解锁隐藏超频菜单（原厂已开放 `0x0081` 内存时序，`$SPF` 零改动）+ 四重默认同步

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README.md)，镜像 `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- 主板：昂迅 X99-P8D3（`V2.2` / `XP8D3005`）主板
- 下载：[8MB 镜像][P8D3-8M] · [16MB 镜像][P8D3-16M] · [完整刷写套件（一键刷写）][P8D3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `XP8D3005.bin`（2025-12-30）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（919 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ 解锁隐藏超频菜单（原厂已开放内存时序）

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README.md)，镜像 `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- 主板：科脑 X99-D3M4（`X99M4005`）主板
- 下载：[8MB 镜像][D3M4-8M] · [16MB 镜像][D3M4-16M] · [完整刷写套件（一键刷写）][D3M4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99D3M4_dump.bin`（2024-03-06）；移除末条 `0x306F2` 并更新 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000036`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（888 字形）+ `A134C001` v5（`IntelSetup=0x17CA`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,187 处指针 `+15` 平移）

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README.md)，镜像 `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin`
- 主板：劲鲨 X99-8D3 双路主板（`KLX99017`）
- 下载：[8MB 镜像][JS8D3-8M] · [16MB 镜像][JS8D3-16M] · [完整刷写套件（一键刷写）][JS8D3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `X99-8D3.rom`（2019-09-10）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（909 字形）+ `A134C001` v5 + `Js8d3MpAll` 双路伴随驱动（AP MSR + BSP 双路 PCU CSR `0x0A0040E8/EC` 同步 + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,110 处指针 `+15` 平移）

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README.md)，镜像 `D8IZH.ROM` / `D8IZH_8M.bin`
- 主板：劲鲨 X99-D8I+（`X99-D007`）主板
- 下载：[8MB 镜像][D8I-8M] · [16MB 镜像][D8I-16M] · [完整刷写套件（一键刷写）][D8I-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `Jingsha_X99-D8I-PLUS_orig.rom`（2020-10-17）；移除 2 份 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000021`
- ReBAR：移植同源 `Koenao-X99D4M4` 原生 `PciBus`（绑定 `Above 4G Decoding` 单开关联动，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（906 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，PCU CSR + `PpmInitialize` 3 补丁）+ 开放 `0x0081` 内存时序（`$SPF` 2,028 处指针 `+15` 平移）

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README.md)，镜像 `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- 主板：华南金牌 X99-F8 V5.0（`G3X99916`）主板
- 下载：[8MB 镜像][F8V50-8M] · [16MB 镜像][F8V50-16M] · [完整刷写套件（一键刷写）][F8V50-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `99F8V50.bin`（`G3X99916`，SMBIOS `HUANANZHI / X99-F8 GAMING`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：移植同源 `TF V3R` 原生 `PciBus` 并重定位 `Setup[0x1E]`（绑定 `Above 4G Decoding`，默认开启且禁用 CSM，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（906 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC` + `PpmInitialize` 3 补丁）+ SnowMod 三层品牌印记 + 解锁隐藏超频菜单与四重默认同步

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README.md)，镜像 `KBUD4ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99 Ultra D4（`X9UD4001`，仅 8 MB 纯 BIOS Region）
- 下载：[8MB 镜像][KBUD4-8M] · [完整刷写套件（一键刷写）][KBUD4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 8 MB 提取底包 `X9UD4001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D4`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（917 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Kingbox-X99-D3** — [`Kingbox-X99-D3/`](Kingbox-X99-D3/README.md)，镜像 `KBD3ZH_8M.bin`
- 主板：黑金刚 KINGBOX X99 D3（`X9UD3001`，仅 8 MB 纯 BIOS Region）
- 下载：[8MB 镜像][KBD3-8M] · [完整刷写套件（一键刷写）][KBD3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 8 MB 底包 `X9UD3001_8M.rom`（SMBIOS `KINGBOX / X99Ultra-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus` 开箱默认启用（免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（913 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁 `OverClocking` 双门防灰显 + 反向 `Overclocking Lock = 1` + SnowMod 三层品牌印记（重渲染 `1920×1080 24bpp` Logo）

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README.md)，镜像 `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- 主板：梅捷 SOYO SY-X99E-D3（`X9P31003`）
- 下载：[8MB 镜像][X99ED3-8M] · [16MB 镜像][X99ED3-16M] · [完整刷写套件（一键刷写）][X99ED3-KIT]（⚠️ 暂未实机测试）
- 基底：原厂 `x9p31003-soyo.bin`（2025-03-26，SMBIOS `SOYO / X99E-D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`，E5 v4 微码保留 `0x0B000038`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 双开关开箱启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（907 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，三路 `[-]` 负压 + PCU CSR + `PpmInitialize` 3 补丁）+ 解锁隐藏超频/内存/RAPL 菜单 + 反向 `Overclocking Lock = 1` + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记（`1920×1080 8bpp` 灰度 Logo）

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README.md)，镜像 `CD4ZH.ROM` / `CD4ZH_8M.bin`
- 主板：华南金牌 X99-CD4 GAMING V1.0（`X9CD4002`，2025-02-12）
- 下载：[8MB 镜像][CD4-8M] · [16MB 镜像][CD4-16M] · [完整刷写套件（一键刷写）][CD4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂量产底包 `X9CD4002.bin`（SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（906 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README.md)，镜像 `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin`
- 主板：华南金牌 X99-AD3 V3.0（6 相供电版，`X9AD3010`，2023-11-21）
- 下载：[8MB 镜像][AD3V3-8M] · [16MB 镜像][AD3V3-16M] · [完整刷写套件（一键刷写）][AD3V3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99AD3-V4.52023-11-21.rar` 内 `X9AD3010.bin`（SMBIOS `HUANANZHI / X99-AD3 / V4.5`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（907 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频/内存/XE 倍频限制菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README.md)，镜像 `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- 主板：精粤 X99M-PLUS D4 V4.1（`X9MP2009`，2022-06-15）
- 下载：[8MB 镜像][MD4V41-8M] · [16MB 镜像][MD4V41-16M] · [完整刷写套件（一键刷写）][MD4V41-KIT]（⚠️ 暂未实机测试）
- 基底：官网原厂底包 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `X9MP2009` 原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（910 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ `Platform` IFR 注入超频菜单与 `$SPF` 全表偏移重算（+15B，2,110 项）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99-P3** — [`Angxun-X99-P3/`](Angxun-X99-P3/README.md)，镜像 `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99-P3 V5.23（DDR4，`X99P3005`，2025-11-05）
- 下载：[8MB 镜像][AXP3-8M] · [16MB 镜像][AXP3-16M] · [完整刷写套件（一键刷写）][AXP3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-P3V5.23_X99_005_2025-11-5.rar` 内 `X99P3005.bin`（SMBIOS `INTEL / X99-P3 / V5.23`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README.md)，镜像 `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- 主板：昂迅 ANGXUN X99M-DM3 V3.2（DDR3，`X9DM3008`，2024-07-19）
- 下载：[8MB 镜像][AXDM3-8M] · [16MB 镜像][AXDM3-16M] · [完整刷写套件（一键刷写）][AXDM3-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99M_DM3V3.2_008_2024-7-19.rar` 内 `X9DM3008.bin`（SMBIOS `INTEL / X99-DM3 / V3.2`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（912 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README.md)，镜像 `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST X99-K9 D4（`X9XK9008`，`V5.2`，2025-05-05）
- 下载：[8MB 镜像][K9D4-8M] · [16MB 镜像][K9D4-16M] · [完整刷写套件（一键刷写）][K9D4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `X99K9D450.bin`（SMBIOS `MACHINST / X99-K9 / V5.2`）；修复原厂 `FIT` Type 0x01 指针 `-0x110` 错位并完整保留 `MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README.md)，镜像 `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- 主板：巨械师 MACHINIST F-X9D-D4（`FX9D1001`，`V1.0`，2026-06-02）
- 下载：[8MB 镜像][FX9D4-8M] · [16MB 镜像][FX9D4-16M] · [完整刷写套件（一键刷写）][FX9D4-KIT]（⚠️ 暂未实机测试）
- 基底：原厂提取底包 `YBIOS.rom`（SMBIOS `MACHINIST / F-X9D / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README.md)，镜像 `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- 主板：爱国者 aigo X99-D3MAX（DDR3，`X9MD3001`，2024-11-05）
- 下载：[8MB 镜像][D3MAX-8M] · [16MB 镜像][D3MAX-16M] · [完整刷写套件（一键刷写）][D3MAX-KIT]（⚠️ 暂未实机测试）
- 基底：原厂提取底包 `fullbackup_020826_115501.bin`（SMBIOS `aigo / X99M D3 MAX / V1.1`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（910 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README.md)，镜像 `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- 主板：华南金牌 X99-T8 GAMING V2.0（初版老款 DDR3，`G3X99916`，2022-10-29）
- 下载：[8MB 镜像][T8V20-8M] · [16MB 镜像][T8V20-16M] · [完整刷写套件（一键刷写）][T8V20-KIT]（⚠️ 暂未实机测试）
- 基底：官网包 `X99-T8V2.022-10-29.rar` 内 `99T8V20.bin`（SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `G3X99916`（`X99-F8 V5.0`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（921 字形）+ `A134C001` v5（`IntelSetup=0x17CB`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README.md)，镜像 `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- 主板：精粤 X99M GAMING D4（DDR4，`X9MPA002`，2024-10-09）
- 下载：[8MB 镜像][MGD4-8M] · [16MB 镜像][MGD4-16M] · [完整刷写套件（一键刷写）][MGD4-KIT]（⚠️ 暂未实机测试）
- 基底：官网官方套件 `JGINYUE_X99M.bin`（SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：原厂原生 `PciBus`（`Above 4G` + `Re-Size BAR` 开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（911 字形）+ `A134C001` v5（`IntelSetup=0x17EC`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README.md)，镜像 `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- 主板：精粤 X99M-H D3（DDR3，`X99H8816`，2023-07-21）
- 下载：[8MB 镜像][MHD3-8M] · [16MB 镜像][MHD3-16M] · [完整刷写套件（一键刷写）][MHD3-KIT]（⚠️ 暂未实机测试）
- 基底：官网套件内原厂还原底包 `X99MHD3HY.rom`（SMBIOS `JGINYUE / X99M-H D3`）；移除 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：`capstone` 反汇编重定位原生 `PciBus`（`+0x16` 平移全部 33 处 `Setup[0x6C]` 策略读取，绑定 `Above 4G = Setup[0x34]`，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（903 字形）+ `A134C001` v5（`IntelSetup=0x17A4`，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 解锁隐藏超频菜单 + 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README.md)，镜像 `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- 主板：劲鲨 JINGSHA X99 V1.0（DDR3/ECC，`KLX99018` 2023 新版，2023-04-21）
- 下载：[8MB 镜像][JSV10-8M] · [16MB 镜像][JSV10-16M] · [完整刷写套件（一键刷写）][JSV10-KIT]（⚠️ 暂未实机测试）
- 基底：原厂底包 `jingsha_x99_orig.bin`（SMBIOS `X99-D3 / 1.0`）；移除 3 份 `0x306F2` 并维护 `FIT`/`MPDT`
- ReBAR：移植同源 `KLX99017`（`Jingsha-X99-8D3`）原生 `PciBus` 并绑定 `Above 4G Decoding`（开箱默认启用，免 `ReBarState.exe`）
- 亮点：全量双语 + SimSun 16px 点阵 0 缺字（914 字形）+ `A134C001` v5 + `Js8d3MpAll`（兼容单/双路识别，IA/CLR/SA 三路 `[-]` 负压 + PCU CSR `0x0A0040E8/EC`，保留原厂 `PpmInitialize`）+ 四重默认同步（含 `_DEF` 伴随版）+ SnowMod 三层品牌印记

</details>

<!-- Release 下载链接 -->
[V3R-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[DD41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH_8M.bin
[DD41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH.ROM
[DD41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip
[PF7-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[X99M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-V40-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40_8M.bin
[X99MD3-V40-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40.ROM
[X99MD3-V40-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[MGD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH_8M.bin
[MGD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH.ROM
[MGD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip
[BD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH_8M.bin
[BD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH.ROM
[BD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip
[QD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH_8M.bin
[QD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH.ROM
[QD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip
[P8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH_8M.bin
[P8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH.ROM
[P8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip
[D3M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH_8M.bin
[D3M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH.ROM
[D3M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip
[JS8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH_8M.bin
[JS8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH.ROM
[JS8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip
[D8I-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH_8M.bin
[D8I-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH.ROM
[D8I-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip
[F8V50-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50_8M.bin
[F8V50-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50.ROM
[F8V50-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip
[KBUD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/KBUD4ZH_8M.bin
[KBUD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-D3/Kingbox-X99-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
[AXDM3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH_8M.bin
[AXDM3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH.ROM
[AXDM3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip
[K9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH_8M.bin
[K9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH.ROM
[K9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip
[FX9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH_8M.bin
[FX9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH.ROM
[FX9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip
[D3MAX-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH_8M.bin
[D3MAX-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH.ROM
[D3MAX-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip
[T8V20-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH_8M.bin
[T8V20-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH.ROM
[T8V20-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip
[MGD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH_8M.bin
[MGD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH.ROM
[MGD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip
[MHD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH_8M.bin
[MHD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH.ROM
[MHD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip
[JSV10-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH_8M.bin
[JSV10-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH.ROM
[JSV10-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip

---

### ⚠️ 注意事项与风险提示

> **X99主板批次兼容性说明（社区实践经验）**：按以往社区实机实践经验，华南金牌 **X99-TF V1.0 / V2.0 / V3.0** 属于同代兼容架构，**V1 / V2 主板均可刷入 V3.0（及基于 V3.0 的 `V3R`）BIOS**（强烈建议先备份原片并优先仅刷 8MB BIOS 区）；但 **V1 / V2 / V3 均严禁刷入后期 `V6.0` 的 BIOS**（`V6.0` 同样不能刷 V3 BIOS），硬件设计不同会导致无法点亮或外设失灵。同理华南ad3 V1 / V2通刷，但V3，v4只能刷专用版。具体区分请自行查询。

> **风险提示**：刷写 BIOS 存在风险，请务必在刷写前备份原片并核对主板具体型号（16 MB SPI Flash）。在 X99-TF V3.0（含同代 V1/V2）主板上体验 **`V3R`** 时，请优先使用 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](Huananzhi-X99-TF-V3.0-ReBAR-Native/FLASH_WINDOWS_V3R_BIOS_ONLY.bat) 仅刷 8MB BIOS 区；其他型号同样推荐优先使用对应目录下的 `*_BIOS_ONLY.bat`。

### 🖥️ 显卡 Resizable BAR 与纯 UEFI（默认关闭 CSM）兼容性说明

> **版本选择建议**：
> - **显卡确认支持 UEFI GOP（且系统为 GPT 纯 UEFI 引导）**：可直接刷入**默认主版本**（开箱即开启纯 UEFI + 原生 ReBAR + 优化甜点设置）；
> - **显卡不支持 UEFI GOP（如老卡/矿卡）、系统为 MBR 传统引导，或不确定自己显卡/系统是否支持**：**优先刷入“保持原厂默认设置”的 `_DEF` 伴随版本**（`*_DEF.ROM` / `*_DEF_8M.bin`，保留原厂 CSM 等出厂默认配置），确保安全亮机进 BIOS 后再按需自行修改各项设置。

如遇 **开机黑屏** 或 **GPU-Z 显示 ReBAR 关闭**，请先按以下两张表排查显卡与系统条件，**切勿误判为主板 BIOS 未生效**：

#### 1. 哪些显卡不支持 Resizable BAR？

> **硬性前提**：Resizable BAR 必须同时满足 **`CSM = 禁用`** + **`大于 4G 地址解码 = 启用`** + **GPT 分区纯 UEFI 引导** + **显卡硬件与 VBIOS 支持**。**只要在 BIOS 中手动打开了 CSM，GPU-Z 就必然显示 `Resizable BAR: Disabled`**（点开 GPU-Z 的 `Resizable BAR` 按钮可查看具体哪一项为 `No`）。

| 品牌 | 典型型号与说明 | 支持情况 |
| :--- | :--- | :--- |
| **NVIDIA** | **RTX 20 系及更老全系**（Turing `RTX 20xx / GTX 16xx`、Pascal `GTX 10xx`、Maxwell `GTX 9xx` 等）；**矿卡 / 计算卡**（如 **CMP 30HX / 40HX / 50HX**、`P106 / P104 / P102`、`Tesla P40 / M40` 等）——此类显卡 VBIOS 本身无 ReBAR 能力，GPU-Z 会提示 BIOS/VBIOS 不支持，属显卡自身限制 | ❌ 不支持 |
| **NVIDIA** | **RTX 30 系首发早期批次**（如部分早期 RTX 3060 Ti / 3070 / 3080 / 3090）需先刷卡厂官方新版支持 ReBAR 的 VBIOS；**RTX 3060 / 40 / 50 系**出厂原生支持 | ⚠️ 需升级 VBIOS |
| **AMD** | **RX 6000 / 7000 / 9000 系（RDNA 2+）** 原生完整支持；**RX 5000 系（RDNA 1）** 需较新驱动与 VBIOS | ✅ 原生支持 |
| **AMD** | **RX 400 / 500 系（Polaris，如 RX 580）与 Vega** 依赖具体卡厂 VBIOS（部分原厂卡可开，大量矿卡改版 VBIOS 不支持）；**R9 300 / HD 7000 及更老架构**不支持 | ⚠️ 视卡而定 / 不支持 |
| **Intel** | **Arc A / B 系列（锐炫独显）** 原生支持且高度依赖 ReBAR，开启后性能提升显著 | ✅ 强烈推荐开启 |

#### 2. 哪些显卡 / 环境在纯 UEFI（关闭 CSM）下容易开机黑屏？

| 常见类型 | 典型例子 | 现象与原因 | 处理建议 |
| :--- | :--- | :--- | :--- |
| **无 UEFI GOP 的老显卡** | GTX 600 / 早期 GTX 700（如 GTX 650/660/760）、早期 HD 7000 / R7 / R9 | 仅含传统 Legacy VBIOS，关闭 CSM 后无 UEFI 显示输出 | 直接改刷 **`_DEF` 伴随版本**（保持原厂默认设置），或在主版本中开启 `CSM 兼容支持`（必要时关闭 `大于 4G 地址解码`）；也可给显卡刷入带 GOP 的 VBIOS |
| **矿卡 / 魔改 VBIOS 卡** | **CMP 30HX / 40HX / 50HX**、`P106 / P104`、刷过挖矿/魔改 VBIOS 的 RX 470/570/580/590 或魔改显存卡 | VBIOS 缺少、精简或损坏了 UEFI GOP 模块（部分矿卡本身无显示输出接口） | 直接改刷 **`_DEF` 伴随版本**，或在主版本中手动开启 `CSM 兼容支持` 亮机，或搭配一张支持 UEFI GOP 的亮机卡；注意开启 CSM 后 ReBAR 会自动关闭 |
| **双卡混插（亮机卡 + 算力卡）** | **AMD 亮机卡 + CMP 40HX / P104 等无头算力卡** | 若算力卡插在第一条主 PCIe x16 槽（优先初始化），纯 UEFI 关 CSM 下常找不到有效 GOP 输出导致黑屏；即使亮机，在 GPU-Z 中也表现为 **AMD 亮机卡 ReBAR 正常开启、40HX 提示 BIOS 原因关闭** | **将带 UEFI GOP 的 AMD/N 卡亮机卡插在第一条主 PCIe x16 槽，40HX 等算力卡插副槽**；仅单卡环境或副卡本身兼容时保持 CSM 禁用即可；40HX 提示 BIOS 原因属显卡自身 VBIOS 不支持 ReBAR，非主板故障 |
| **DP 固件老旧的 N 卡** | GTX 700 / 900 / 10 系（Maxwell / Pascal）及极少数早期 20 系，使用 **DP 1.3/1.4 线** | 关 CSM 下 DP 口黑屏（看不到 BIOS Logo），但 **HDMI 口正常** | 先改插 **HDMI 线** 进系统，运行 NVIDIA 官方 `DisplayPort Firmware Update Tool` 升级显卡 DP 固件即可恢复 DP 亮机 |
| **MBR 传统分区系统盘** | 旧机迁移过来的 Legacy + MBR 分区 Windows 系统 | 关 CSM 后找不到 UEFI 启动项，直接进 BIOS 或黑屏无引导 | 可直接刷入 **`_DEF` 伴随版本** 保持原厂引导兼容性；或先开启 CSM 进系统，使用 Windows 自带 `mbr2gpt` 无损转为 GPT 分区后再关闭 CSM |

> **提示**：总结而言，**确认支持 UEFI 的显卡可刷默认主版本；不支持 UEFI 或不了解自身硬件/系统情况的玩家，优先刷入“保持原厂默认设置”的 `_DEF` 伴随版本（`*_DEF.ROM` / `*_DEF_8M.bin`）后再自行修改设置**。若已刷主版本遇到黑屏，请优先尝试 **更换 HDMI 线**（或双卡将 GOP 亮机卡插到首槽），或在可亮机状态下进 BIOS 手动开启 `CSM 兼容支持`。

---

## ❤️ 支持项目 | Support This Project

如果本项目对您有所帮助，欢迎自愿支持项目的持续维护。赞助将用于固件研究、硬件测试、兼容性验证、双语文档完善及后续维护。

<p align="center">
  <a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/爱发电-Afdian-946CE6?style=for-the-badge" alt="爱发电"/></a>
</p>

### 微信支付 | WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="微信支付赞助二维码"/></p>
<p align="center"><sub>扫码自愿支持项目 / Scan to support voluntarily</sub></p>

**所有 BIOS 文件及项目资源均免费开放。赞助完全自愿，不与下载权限、服务承诺或特殊权限绑定。**

详细支持方式：[docs/SUPPORT.md](docs/SUPPORT.md)。


## 📄 开源协议与免责声明

### 1. 开源协议与版权边界
* **本项目原创及修改部分**：本仓库中的自研/定制 EFI 驱动配置、IFR 菜单修改、中英双语界面补丁、一键刷写批处理脚本（`*.bat`）及配套文档，均基于 **[MIT License](LICENSE)** 开源。
* **第三方与原厂组件**：各主板原厂固件基底（`bak/` 目录及 ROM 中的原厂模块）、Intel CPU 微码（Microcode）、Intel Management Engine（ME）固件、Intel Flash Programming Tool（FPT）及第三方开源工具（如 `ReBarDxe` 等）的版权归各自原厂及原作者所有，仅作技术研究、硬件兼容性修复与个人学习用途提供，不包含在本项目的 MIT 授权范围内。

### 2. 二次修改与引用规范
欢迎社区开发者、UP 主及折腾爱好者基于本项目进行二次修改、适配新主板或研究学习。根据 **MIT License** 要求，二改分发时请遵守以下约定：
1. **保留版权与协议**：在二改仓库或发布包的显眼位置（如 `README` 或 `LICENSE` 文件中）保留原仓库名称（**SnowMod-X99BIOS / Snow X99**）、原作者署名（**snow930**）及 MIT 许可声明。
2. **标注修改内容与出处**：若基于本项目的双语字库、IFR 菜单、一键刷写脚本或定制驱动进行二次开发并公开发布，请注明修改自本项目并附上原仓库链接：`https://github.com/snow930/SnowMod-X99BIOS`。
3. **非商用与防倒卖提示**：本项目免费开源初衷是服务广大 X99 玩家；若发现有人直接搬运本仓库固件用于闲鱼/淘宝等平台有偿代刷或倒卖，请玩家注意甄别，切勿上当。

### 3. 硬件风险与刷写免责声明
> ⚠️ **使用前请务必阅读以下风险提示：**
1. **刷写风险自担**：刷写第三方修改版 UEFI/BIOS 固件属于高风险底层操作。如因型号核对错误、硬件批次不符、供电异常、刷写过程断电或操作不当导致主板无法开机（“变砖”）、NVRAM/MAC 地址丢失或需使用编程器救砖，**所有后果及维修成本均由使用者自行承担**。
2. **超频与调压风险**：本系列固件开放了全动态睿频、功耗墙（PL1/PL2）解锁及核心/缓存/非核心（IA/CLR/SA）电压偏移调节功能。不当的功耗或电压设置可能导致系统不稳定、数据损坏甚至硬件永久性损伤，请在充分了解硬件规格与散热能力的前提下循序渐进调试。
3. **未实机测试版本提示**：标注为 `⚠️ 未实机测试` 的方案基于对应原厂固件构建，作者未在物理主板上完整验证，刷写前强烈建议自备 CH341A 等 SPI 编程器及原厂备份（`bak/`）。
4. **按原样提供（AS IS）**：本仓库所有固件、工具与文档均按“现状”提供，不附带任何明示或暗示的适销性、特定用途适用性或无故障担保。下载或使用本仓库内容即视为您已完全理解并同意上述条款。
