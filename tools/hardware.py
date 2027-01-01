"""校验按 BoardID 登记的选板资料。只读，不读取固件或调用刷写工具。"""
import json
from pathlib import Path
from urllib.parse import urlsplit

COMMON = Path(__file__).resolve().parents[1] / "common"


def validator(common):
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise SystemExit("请先运行 python -m pip install -r tools/requirements-hardware.txt") from exc
    schema = json.loads((common / "hardware.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"重复字段 {key}")
        result[key] = value
    return result


def field_paths(value, path):
    """对象数组按插槽展开，字符串或数值数组作为一项。"""
    if isinstance(value, dict):
        for key, item in value.items():
            yield from field_paths(item, f"{path}.{key}")
    elif isinstance(value, list) and isinstance(value[0], dict):
        for i, item in enumerate(value):
            yield from field_paths(item, f"{path}.{i}")
    else:
        yield path


def check_specs(hw, entry):
    missing = {path for key, value in hw.items() if key != "evidence"
               for path in field_paths(value, key)}
    for evidence in hw["evidence"]:
        url = urlsplit(evidence["source"])
        if not url.hostname or url.username is not None or url.password is not None:
            raise ValueError("来源需要公开的 HTTP(S) 链接")
        for field in evidence["fields"]:
            if field not in missing:
                raise ValueError(f"字段不存在或重复标注来源 {field}")
            missing.remove(field)
    if missing:
        raise ValueError("缺少来源 " + ", ".join(sorted(missing)))

    memory = hw.get("memory", {})
    expected = entry["flash_precheck"]["expected_memory"]
    if expected in ("DDR3", "DDR4") and "types" in memory and memory["types"] != [expected]:
        raise ValueError(f"memory.types 与 expectedMemory={expected} 冲突")
    if "slots" in memory and memory.get("channels", 0) > memory["slots"]:
        raise ValueError("memory.channels 超过插槽数")
    if {"slots", "maxPerSlotGiB", "maxGiB"} <= memory.keys():
        if memory["maxGiB"] > memory["slots"] * memory["maxPerSlotGiB"]:
            raise ValueError("memory.maxGiB 超过插槽总容量")
    for kind in ("pcie", "m2"):
        slots = hw.get(kind, [])
        if len(slots) > hw.get(kind + "Count", len(slots)):
            raise ValueError(f"{kind} 的明细超过总数")
        if len({s["slot"].strip().casefold() for s in slots}) != len(slots):
            raise ValueError(f"{kind} 插槽名称重复")
    for slot in hw.get("pcie", []):
        if "electrical" in slot and "physical" in slot and slot["electrical"] > slot["physical"]:
            raise ValueError(f"{slot['slot']} 电气通道数超过物理长度")
    size = hw.get("bios", {}).get("sizeMiB")
    if size and entry.get("flash_size_mb") and size != entry["flash_size_mb"]:
        raise ValueError("bios.sizeMiB 与登记的 SPI 容量冲突")


def read_record(path, entry, schema):
    try:
        if path.is_symlink() or not path.is_file():
            raise ValueError("仅允许普通文件")
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        error = next(schema.iter_errors(data), None)
        if error:
            raise ValueError(f"{error.json_path} {error.message}")
        if data["boardId"] != entry["board"]:
            raise ValueError("boardId 与主板目录名不一致")
        check_specs(data["hardware"], entry)
        return data["hardware"]
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def load_catalog(common, entries):
    """在写入任何套件文件之前校验全部资料，禁止按 FID 回填。"""
    directory = common / "hardware"
    if directory.is_symlink():
        raise ValueError(f"{directory}: 不能使用符号链接")
    if not directory.exists():
        return {}
    by_id = {entry["board"]: entry for entry in entries}
    result = {}
    schema = None
    for path in sorted(directory.iterdir()):
        if path.name == "README.md":
            continue
        if path.suffix != ".json" or path.stem not in by_id:
            raise ValueError(f"{path}: 需要已登记的 <BoardID>.json")
        if schema is None:
            schema = validator(common)
        result[path.stem] = read_record(path, by_id[path.stem], schema)
    return result


if __name__ == "__main__":
    entries = json.loads((COMMON / "boards.json").read_bytes())["boards"]
    try:
        records = load_catalog(COMMON, entries)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    print(f"PASS hardware: {len(records)}/{len(entries)}")
