# X99-BIOS 项目工作规范

## 1. 本机工具链与基准参考

- **UEFI/BIOS 工具链**：`G:\_x99_tools`（`bin\` 下 `UEFIExtract_win64.exe` / `UEFIFind_win64.exe` / `ifrextractor.exe` 优先 64 位，以及 `MCExtractor\MCE.py`；详细命令与只读工作副本约定见 `uefi-bios-analysis` Skill）。
- **本机基准参考 BIOS**：`g:\X99-BIOS\repo\Huananzhi-X99-TF-V3.0`（本机实机在用，含 `TFZH_V30.ROM` / `TFZH_V30_8M.bin` 等完整调试与实测产物）。分析、移植、排查或对比其他主板固件时，**优先以此目录作为参照基线**。

## 2. X99 魔改分工与 `dsh` 协作模式

单板及批量魔改统一采用 **主会话控高风险串行主干 + `dsh` 并行处理零变砖外围任务**（各阶段具体工艺、版本号与脚本命令详见 `x99-bios-mod` Skill）：

- **`dsh` 调用硬约束**：
  - 通过 `cospan` 调用时**默认省略 `--model`**（继承 `~/.dsh` 默认配置；切勿显式传 `--model v4.1-flash`，避免触发 `deepseek-official` 缺少 `DEEPSEEK_API_KEY` 报错）。
  - 统一使用 **`--effort high`**（只读终审加 `--readonly`），**禁止使用 `--effort max`**。
  - **严禁**将底层二进制改造或仓库级收口外包给 `dsh`。
- **主会话负责（高风险、强耦合）**：
  - 阶段 0 批量建档（下载、解压、`probe`、哈希去重与体检矩阵）；
  - 阶段 1–5.5 全部底层二进制改造（微码/`FIT`/`MPDT`、`A134C001`/S3/双路 `MpAll`、`PciBus` 原生 ReBAR、IFR/`$SPF` 解锁、四重默认与 `*_DEF` 伴随版、品牌印记与 Logo）；
  - 阶段 6 构建与整包机审（接回 `board_overrides.json`，执行 `x99_bios_localize.py build/verify` 与 `x99_rom_inspect.py verify`）；
  - 阶段 7 仓库级收口（`board_pipeline.py`、`common/boards.json`、根 `README*`、`docs/CONVERGENCE_MATRIX.md`、`CHANGELOG*`、CI 清单、Git 提交推送与 Discussions 草稿）。
- **`dsh` 并行负责（零变砖风险、每板独立）**：
  - **词条精译**：基于各板 `untranslated.json` 按 `terminology_rules.md` 生成 `board_overrides.json`（由主会话机审）；
  - **单板文档起草**：基于各板 `probe` JSON 与哈希清单起草单板 `README.md` / `README_EN.md`；
  - **独立只读终审（`--readonly`）**：交叉复核他板 `$FID`/型号残留、哈希四端对齐、`*_DEF` 一致性与 Discussion/Issue 诉求覆盖。

## 3. 固件复核与推送门禁

- **改完默认自动调 `dsh` 复核**：每当完成固件修改（包括单板魔改、Bug 修复、补丁重编或刷写包更新）后，**默认自动调用 `dsh`（`--readonly --effort high`，省略 `--model`）进行独立复核审查**，除非用户明确指明采用其他方式或跳过复核。
- **推送前复核提醒门禁**：在执行固件相关改动（`.ROM` / `.bin` 固件包、刷写工具包、Release 产物或对应文档/清单）的 `git push` 或对外发布前，若尚未完成必要复核（如 `x99_rom_inspect.py verify` 整包机审、哈希四端对齐校验、`dsh --readonly` 独立只读终审等），**必须先主动提醒用户尚未复核**，明确列出缺失项并等待用户确认是先补做复核还是直接推送。
- **禁止**未经提醒直接推送未复核的固件。

## 4. Issue 故障排查与回复规范

- **卡代码 / 无法开机禁止建议 Windows 刷写**：用户反馈刷写后卡 POST 代码（如 `02`、`4F`、`b7`、`FF` 等）、黑屏或无法进系统时，**禁止**再建议运行 `FLASH_WINDOWS.bat` 或 `fptw64`；直接引导使用**编程器**整片写入修复后的 16 MB 完整 `.ROM`（现代显卡用甜点版，无 GOP 老卡用 `_DEF.ROM`）或写回原机备份，并提醒核对新版 MD5 及刷后断电清 CMOS。
- **面向用户优先用白话**：回复 Issue 解释故障原因与修复方案时，用通俗语言讲清卡在哪个开机阶段、问题出在哪里以及具体操作步骤，避免堆砌生硬术语。

## 5. 根目录 README 主板一览表格规范

维护根目录 `README.md` 与 `README_EN.md` 的分品牌主板一览表时必须遵循：

- **固定像素列宽（总宽 `880px`）**：使用 GitHub 兼容的 HTML `<table>` 与 `<th align="left" width="...">`，禁止使用会被 GitHub 过滤的 `style="..."`：
  - `README.md`：`主板型号与说明（点击查看详情）` `380` ｜ `ReBAR 方案` `142` ｜ `验证状态` `166` ｜ `下载` `96` ｜ `反馈打卡` `96`
  - `README_EN.md`：`Motherboard &amp; Notes (click for details)` `370` ｜ `ReBAR` `132` ｜ `Status` `186` ｜ `Download` `96` ｜ `Feedback` `96`
- **单行与文案约束**：右侧 4 列尽量单行不换行（确保 `⚠️ 未实机测试` / `✅ 社区已实测` / `✅ 已实机验证` 单行显示）；反馈列不加 `↗` 箭头，统一写 `打卡反馈` / `Check-in`；第 1 列较长时允许自然双行。
- **HTML 写法约束**：`<td>` 内统一使用标准 HTML 标签（`<strong>`、`<code>`、`<a href="...">`），URL 中 `&` 转义为 `&amp;`，避免残留未解析的 Markdown 或 `[...][...]` 引用式链接。

## 6. Skill 与 `GEMINI.md` 自动同步规范

每当更新 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod` 或本项目 `GEMINI.md` 后，**必须自动执行同步与推送**（无需等待催促）：

1. 将 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod\` 的改动（排除 `__pycache__`）及 `g:\X99-BIOS\repo\GEMINI.md` 同步到 `g:\X99-BIOS\repo\x99-bios--skills\`；
2. 在 `g:\X99-BIOS\repo\x99-bios--skills` 内核对 `git status` / `git diff`（避免无意义的纯行尾噪声，且不暂存无关未跟踪文件），提交清晰 commit 并 `git push origin main` 至 `https://github.com/snow930/x99-bios--skills.git`。

## Windows 刷写套件 v6.5

以主项目 `common/boards.json` 与 `docs/flash-kit-v6.md` 为准。新增固件由 `tools/flash_kit.py --board <ID> --register <文件名>` 登记，统一生成 board.json、适用的 FLASH_WINDOWS.bat 和 manifest.json。不要手改生成物。仅编程器板型不得生成 Windows 入口。发布前执行全套件暂存测试与 Windows 模拟测试，实刷和发布须另有明确授权。
