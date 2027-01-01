# 主板硬件资料贡献指南

请在本目录提交 `<BoardID>.json`。从 [boards.json](../boards.json) 复制 `boards[].board` 作为文件名和 `boardId`，保留大小写和 PCB 版本。每个 BoardID 独立建档。即使 FID 相同，也不要在不同型号之间套用规格。若同一目录对应多种 PCB，只填各批次共同确认的项目，差异写进带版本说明的 `quirks`。有冲突先在 [#88](https://github.com/snow930/SnowMod-X99BIOS/issues/88) 讨论。

## 最小工作示例

下面的 `Demo-A.json`、数值和链接均为演示。提交时换成真实板号和可核查的公开链接，文件用 UTF-8 保存。至少提供一个规格字段及其证据，未知项直接省略。不要用空串、空数组、`null`、`0` 或 `false` 代替未知。

~~~json
{
  "boardId": "Demo-A",
  "hardware": {
    "pcbRevision": "V1.0",
    "memory": { "types": ["DDR3"], "slots": 4 },
    "m2Count": 1,
    "m2": [{ "slot": "M2_1", "key": "M", "protocols": ["NVMe"] }],
    "s3": "menuOnly",
    "evidence": [
      {
        "fields": ["pcbRevision", "memory.types", "memory.slots", "m2Count", "m2.0.slot", "m2.0.key", "m2.0.protocols"],
        "source": "https://example.org/demo-a/manual.pdf",
        "confidence": "verified",
        "note": "V1.0 手册第 3 页及主板布局图"
      },
      {
        "fields": ["s3"],
        "source": "https://example.org/demo-a/setup",
        "confidence": "community",
        "note": "仅有同版本 BIOS 菜单照片"
      }
    ]
  }
}
~~~

## 证据与字段

- 每个已填字段在 `evidence[].fields` 中出现一次。同来源、同可信度的字段可以共用一条记录。对象数组从 0 编号，如 `pcie.0.electrical`。简单数组整体标注，如 `memory.types`。重新排列插槽时同步修改证据路径。
- `source` 填公开 HTTP(S) 链接。优先使用能确认版本的手册、PCB 正反面照片、原厂资料或实测报告。可在 `note` 中补充页码、BIOS 版本、CPU 和测试环境。不要提交带个人信息的截图或临时访问凭据。
- `verified` 表示有对应版本的直接证据，`community` 表示可追溯的社区反馈，`unverified` 表示有出处但尚待核实。校验程序只检查结构和一致性，链接内容与板型匹配情况由人工核实。
- 功能状态使用 `menuOnly`（仅菜单可见）、`testedWorking`（实测通过）、`testedFailed`（该环境实测失败）、`unsupported`（明确不支持）。实测请记录测试条件。不能从 PCH 型号推断通道数，或从 BIOS 菜单推断功能已通过实测。

完整类型和枚举见 [JSON Schema](../hardware.schema.json)。

| 类别 | 字段与单位 |
| --- | --- |
| 平台 | `pcbRevision`、`pch`（实际南桥型号或已确认的系列）、`cpuSupport`（字符串列表）、`formFactor`、`pcbSizeMm.width/height`（毫米） |
| 内存 | `memory.types`（DDR3、DDR4 列表，双规格不代表可混插）、`slots`、`channels`（整板总数）、`modules`、`ecc`、`maxPerSlotGiB`、`maxGiB`。若刷写预检明确指定单一代际，资料须一致。遇到冲突请提供证据，不要改预检绕过校验 |
| PCIe | `pcieCount` 为插槽总数。`pcie[]` 每项以 `slot` 标识，`physical` 和 `electrical` 分别表示物理长度和电气通道数（x16 填 16），另有 `generation`、`source`、`bifurcation`、`sharedWith` |
| 存储 | `m2Count` 为全部 M.2 槽数（含无线网卡槽），`m2[]` 记录 `slot`、`key`、`protocols`、`lengths`、`sharedWith`、`boot`。明细可不完整，不能从明细长度推断总数。`sata.sata3/sata2` 记录接口数，`sata.raid` 列出模式 |
| 供电 | `vrm.phases` 用文字说明实相、倍相或并联；另有 `mosfets`、`mosfetModel`、`controller`、`heatsink`、`cpuPower`。插头数量可写作 `["8pin x2"]` |
| 固件 | `bios.sizeMiB` 为 SPI 芯片容量，勿用 BIOS 区文件大小推断。原厂能力填 `bios.v4Support`、`nvmeBoot`、`rebarStock`、`above4gStock`。整机功能填 `s3`、`vtd` |
| 其他 | `lan`、`superIO`、`tpmHeader`、`lpcDebugHeader`、`postCodeDisplay`、`fanHeaders.fourPin/threePin`、`coolerMount`、`tags`、`quirks`。接口存在不保证协议或系统兼容 |

## 校验和生成

贡献者只需提交本目录对应的 JSON 文件。在仓库根目录执行下列命令，校验无需下载固件或运行 FPT。

~~~sh
python -m pip install -r tools/requirements-hardware.txt
python tools/hardware.py
python tools/test_hardware.py
~~~

维护者在合并资料前用完整仓库运行现有生成器，检查并一并提交更新后的主板清单和索引。只更新单板可在生成命令后追加 `--board <BoardID>`。

~~~sh
python tools/flash_kit.py --no-gui-sync
python tools/flash_kit.py --check
~~~

生成器按 BoardID 将 `hardware` 原样写入对应的 `board.json` 和 `manifest.json` 条目。删除资料后重新生成会移除该字段。没有资料的板型保持原样，索引仍为版本 1。硬件资料不参与刷写预检、镜像选择、哈希计算或放行判断。PR 工作流只读校验，不自动提交或发布。
