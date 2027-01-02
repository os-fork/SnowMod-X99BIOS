"""Shared metadata definitions, FID grouping, merge logic, and validation for common/boards.json.

Pure standard library (zero firmware-parsing imports) so sparse CI checkouts of `common/` + `tools/`
can run this module directly.
"""
from __future__ import annotations

import json
import pathlib
import re
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMMON = ROOT / "common"
BOARDS_JSON = COMMON / "boards.json"

CURATED_PRECHECK_KEYS: tuple[str, ...] = (
    "expected_memory",
    "expected_sockets",
    "expected_product_regex",
    "danger_product_regex",
    "danger_version_regex",
    "danger_bios_date",
    "pcb_check_note",
)
OPTIONAL_CURATED_PRECHECK_KEYS: tuple[str, ...] = ("compatible_fids",)
DERIVED_PRECHECK_KEYS: tuple[str, ...] = (
    "fid",
    "shared_fid_siblings",
    "static_smbios_sample",
)
ALLOWED_PRECHECK_KEYS: frozenset[str] = (
    frozenset(CURATED_PRECHECK_KEYS)
    | frozenset(OPTIONAL_CURATED_PRECHECK_KEYS)
    | frozenset(DERIVED_PRECHECK_KEYS)
)
PRESERVED_BOARD_KEYS: tuple[str, ...] = (
    "images",
    "flash_script_prefix",
    "windows_tools",
    "allow_full",
)
VALID_EXPECTED_MEMORY: frozenset[str] = frozenset(("DDR3", "DDR4", "ANY", "Unknown"))
VALID_STATUS: frozenset[str] = frozenset(("verified", "community", "untested"))
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def is_valid_fid(fid: Any) -> bool:
    return isinstance(fid, str) and bool(fid.strip()) and fid.strip() != "-"


def _is_valid_sockets(val: Any) -> bool:
    return type(val) is int and val in (1, 2)


def derive_shared_fid_groups(entries: list[dict[str, Any]]) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """Derive symmetric, sorted shared FID groups and per-board sibling lists across all entries."""
    seen_boards: set[str] = set()
    by_fid: dict[str, list[str]] = {}
    board_fids: list[tuple[str, str]] = []

    for entry in entries:
        board = entry.get("board")
        if not isinstance(board, str) or not board.strip():
            raise ValueError(f"Invalid or missing board name in entry: {entry!r}")
        if board in seen_boards:
            raise ValueError(f"Duplicate board ID in manifest: {board}")
        seen_boards.add(board)

        fid = entry.get("fid")
        if not is_valid_fid(fid):
            raise ValueError(f"{board}: invalid or missing fid {fid!r}")
        by_fid.setdefault(fid, []).append(board)
        board_fids.append((board, fid))

    groups = {
        fid: sorted(names)
        for fid, names in sorted(by_fid.items())
        if len(names) >= 2
    }
    siblings = {
        board: [name for name in groups.get(fid, []) if name != board]
        for board, fid in board_fids
    }
    return groups, siblings


def new_board_precheck_skeleton(
    *,
    fid: str,
    static_smbios: list[str],
    shared_siblings: list[str] | None = None,
) -> dict[str, Any]:
    if not is_valid_fid(fid):
        raise ValueError(f"Invalid fid for new board skeleton: {fid!r}")
    return {
        "fid": fid,
        "shared_fid_siblings": list(shared_siblings or []),
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": "",
        "danger_product_regex": "",
        "danger_version_regex": "",
        "danger_bios_date": "",
        "pcb_check_note": "",
        "static_smbios_sample": list(static_smbios),
    }


def merge_board_precheck(
    old_entry: dict[str, Any] | None,
    *,
    fid: str,
    static_smbios: list[str],
    shared_siblings: list[str] | None = None,
    allow_fid_change: bool = False,
) -> tuple[dict[str, Any], bool | None]:
    """Merge curated precheck fields from an existing entry with refreshed firmware-derived fields.

    Returns (merged_flash_precheck, precheck_reviewed_value_or_None).
    """
    if not is_valid_fid(fid):
        raise ValueError(f"Invalid fid: {fid!r}")

    if old_entry is None:
        return (
            new_board_precheck_skeleton(
                fid=fid,
                static_smbios=static_smbios,
                shared_siblings=shared_siblings,
            ),
            False,
        )

    board = old_entry.get("board", "<unknown>")
    old_pc = old_entry.get("flash_precheck")
    if not isinstance(old_pc, dict):
        raise ValueError(f"{board}: existing entry missing dict flash_precheck")

    unknown = sorted(set(old_pc) - ALLOWED_PRECHECK_KEYS)
    if unknown:
        raise ValueError(f"{board}: unknown flash_precheck keys: {unknown}")

    missing = [k for k in CURATED_PRECHECK_KEYS if k not in old_pc]
    if missing:
        raise ValueError(f"{board}: existing flash_precheck missing curated keys: {missing}")

    old_fid = old_entry.get("fid")
    if is_valid_fid(old_fid) and old_fid != fid and not allow_fid_change:
        raise ValueError(
            f"{board}: FID changed {old_fid} -> {fid}; pass --allow-fid-change and review precheck"
        )

    merged: dict[str, Any] = {
        "fid": fid,
        "shared_fid_siblings": list(shared_siblings or []),
    }
    for k in CURATED_PRECHECK_KEYS:
        val = old_pc[k]
        merged[k] = list(val) if isinstance(val, list) else val
    for k in OPTIONAL_CURATED_PRECHECK_KEYS:
        if k in old_pc:
            val = old_pc[k]
            merged[k] = list(val) if isinstance(val, list) else val
    merged["static_smbios_sample"] = list(static_smbios)

    reviewed = old_entry.get("precheck_reviewed")
    if reviewed is not None and type(reviewed) is not bool:
        raise ValueError(f"{board}: precheck_reviewed must be bool, got {reviewed!r}")
    return merged, reviewed


def _validate_danger_bios_date(val: Any) -> str | None:
    if isinstance(val, str):
        if val == "" or DATE_RE.match(val):
            return None
        return f"invalid danger_bios_date string {val!r}"
    if isinstance(val, list):
        if not val:
            return "danger_bios_date list must not be empty"
        for item in val:
            if not isinstance(item, str) or not DATE_RE.match(item):
                return f"invalid danger_bios_date item {item!r}"
        return None
    return f"invalid danger_bios_date type {type(val).__name__}"


def validate_entry(
    entry: dict[str, Any],
    *,
    require_reviewed: bool = True,
    expected_siblings: list[str] | None = None,
    strict_order: bool = True,
) -> list[str]:
    errs: list[str] = []
    board = entry.get("board")
    if not isinstance(board, str) or not board.strip():
        return [f"Invalid or missing board name: {entry!r}"]

    def fail(msg: str) -> None:
        errs.append(f"{board}: {msg}")

    fid = entry.get("fid")
    if not is_valid_fid(fid):
        fail(f"invalid fid {fid!r}")

    status = entry.get("status")
    if status not in VALID_STATUS:
        fail(f"invalid status {status!r}")

    if "precheck_reviewed" in entry:
        reviewed = entry["precheck_reviewed"]
        if type(reviewed) is not bool:
            fail(f"precheck_reviewed must be bool, got {reviewed!r}")
        elif require_reviewed and reviewed is False:
            fail("precheck_reviewed is false (must be reviewed before build/release)")

    pc = entry.get("flash_precheck")
    if not isinstance(pc, dict):
        fail("flash_precheck must be a dict")
        return errs

    unknown = sorted(set(pc) - ALLOWED_PRECHECK_KEYS)
    if unknown:
        fail(f"unknown flash_precheck keys: {unknown}")

    missing = [k for k in CURATED_PRECHECK_KEYS if k not in pc]
    if missing:
        fail(f"flash_precheck missing required keys: {missing}")

    exp_mem = pc.get("expected_memory")
    if "expected_memory" in pc and exp_mem not in VALID_EXPECTED_MEMORY:
        fail(f"invalid expected_memory {exp_mem!r}")

    exp_sock = pc.get("expected_sockets")
    if "expected_sockets" in pc and not _is_valid_sockets(exp_sock):
        fail(f"invalid expected_sockets {exp_sock!r} (must be int 1 or 2)")

    if "sockets" not in entry:
        fail("missing top-level sockets")
    elif not _is_valid_sockets(entry["sockets"]):
        fail(f"invalid top-level sockets {entry['sockets']!r} (must be int 1 or 2)")
    elif _is_valid_sockets(exp_sock) and entry["sockets"] != exp_sock:
        fail(f"sockets mismatch: entry.sockets={entry['sockets']} != flash_precheck.expected_sockets={exp_sock}")

    for rk in ("expected_product_regex", "danger_product_regex", "danger_version_regex"):
        if rk in pc:
            rv = pc[rk]
            if not isinstance(rv, str):
                fail(f"{rk} must be str, got {type(rv).__name__}")
            else:
                try:
                    re.compile(rv)
                except re.error as exc:
                    fail(f"invalid regex in {rk} ({rv!r}): {exc}")

    if "danger_bios_date" in pc:
        d_err = _validate_danger_bios_date(pc["danger_bios_date"])
        if d_err:
            fail(d_err)

    if "pcb_check_note" in pc and not isinstance(pc["pcb_check_note"], str):
        fail(f"pcb_check_note must be str, got {type(pc['pcb_check_note']).__name__}")

    if "compatible_fids" in pc:
        cf = pc["compatible_fids"]
        if not isinstance(cf, list):
            fail(f"compatible_fids must be list[str], got {type(cf).__name__}")
        else:
            invalid_cf = [x for x in cf if not is_valid_fid(x) or x != x.strip()]
            if invalid_cf:
                fail(f"compatible_fids contains invalid entries: {invalid_cf!r}")
            if len(cf) != len(set(cf)):
                fail(f"compatible_fids contains duplicates: {cf!r}")
            if is_valid_fid(fid) and fid in cf:
                fail(f"compatible_fids must not contain primary fid {fid!r}")

    sibs = pc.get("shared_fid_siblings")
    if not isinstance(sibs, list) or not all(isinstance(s, str) and s.strip() for s in sibs):
        fail(f"shared_fid_siblings must be list[str], got {sibs!r}")
    else:
        if len(sibs) != len(set(sibs)):
            fail(f"shared_fid_siblings contains duplicates: {sibs!r}")
        if board in sibs:
            fail("shared_fid_siblings must not contain board itself")
        if expected_siblings is not None:
            if set(sibs) != set(expected_siblings) or len(sibs) != len(expected_siblings):
                fail(f"shared_fid_siblings mismatch: got {sibs!r}, expected {expected_siblings!r}")
            elif strict_order and sibs != expected_siblings:
                fail(f"shared_fid_siblings order mismatch: got {sibs!r}, expected {expected_siblings!r}")

    programmer = bool(entry.get("programmer_only"))
    if programmer:
        all_8m = (entry.get("images") or {}).get("all_8m") or []
        if all_8m:
            fail(f"programmer_only board must not register images.all_8m: {all_8m!r}")
        if entry.get("windows_tools"):
            fail("programmer_only board must not define windows_tools")
        if entry.get("allow_full") is True:
            fail("programmer_only board must not set allow_full=true")
    else:
        if "fid" in pc and pc["fid"] != fid:
            fail(f"flash_precheck.fid mismatch: {pc['fid']!r} != {fid!r}")
        elif "fid" not in pc:
            fail("standard board missing flash_precheck.fid")
        if not isinstance(pc.get("static_smbios_sample"), list):
            fail("standard board must have list flash_precheck.static_smbios_sample")

    if entry.get("allow_full") is True and not programmer and isinstance(sibs, list) and sibs:
        fail(f"allow_full=true conflicts with shared_fid_siblings={sibs!r}")

    return errs


def validate_manifest(
    data: dict[str, Any],
    *,
    require_reviewed: bool = True,
    check_top_level: bool = False,
    strict_order: bool = True,
) -> None:
    if not isinstance(data, dict):
        raise ValueError("boards manifest must be a JSON object")
    boards = data.get("boards")
    if not isinstance(boards, list) or not boards:
        raise ValueError("boards manifest must contain a non-empty 'boards' list")

    errs: list[str] = []
    if "board_count" in data and data["board_count"] != len(boards):
        errs.append(f"board_count mismatch: {data['board_count']!r} != {len(boards)}")

    groups, siblings = derive_shared_fid_groups(boards)

    if check_top_level or "shared_fid_groups" in data:
        actual_groups = data.get("shared_fid_groups")
        if not isinstance(actual_groups, dict):
            errs.append("shared_fid_groups must be a dict")
        else:
            if set(actual_groups.keys()) != set(groups.keys()):
                errs.append(
                    f"shared_fid_groups keys mismatch: extra={sorted(set(actual_groups) - set(groups))}, "
                    f"missing={sorted(set(groups) - set(actual_groups))}"
                )
            for fid in sorted(set(actual_groups) & set(groups)):
                act = actual_groups[fid]
                exp = groups[fid]
                if not isinstance(act, list) or not all(isinstance(x, str) for x in act):
                    errs.append(f"shared_fid_groups[{fid}] must be list[str]")
                elif len(act) != len(set(act)) or set(act) != set(exp):
                    errs.append(f"shared_fid_groups[{fid}] mismatch: got {act!r}, expected {exp!r}")
                elif strict_order and act != exp:
                    errs.append(f"shared_fid_groups[{fid}] order mismatch: got {act!r}, expected {exp!r}")

    primary_by_fid: dict[str, list[str]] = {}
    compat_by_fid: dict[str, list[str]] = {}
    for entry in boards:
        b = entry.get("board")
        if not isinstance(b, str) or not b.strip():
            continue
        efid = entry.get("fid")
        if is_valid_fid(efid):
            primary_by_fid.setdefault(efid, []).append(b)
        pc = entry.get("flash_precheck")
        if isinstance(pc, dict) and isinstance(pc.get("compatible_fids"), list):
            for cfid in pc["compatible_fids"]:
                if is_valid_fid(cfid) and cfid == cfid.strip():
                    compat_by_fid.setdefault(cfid, []).append(b)

    for entry in boards:
        board = entry["board"]
        errs.extend(
            validate_entry(
                entry,
                require_reviewed=require_reviewed,
                expected_siblings=siblings[board],
                strict_order=strict_order,
            )
        )
        pc = entry.get("flash_precheck")
        if isinstance(pc, dict) and isinstance(pc.get("compatible_fids"), list):
            seen_cf: set[str] = set()
            for cfid in pc["compatible_fids"]:
                if not is_valid_fid(cfid) or cfid != cfid.strip() or cfid in seen_cf:
                    continue
                seen_cf.add(cfid)
                primary_others = sorted(x for x in primary_by_fid.get(cfid, []) if x != board)
                if primary_others:
                    errs.append(f"{board}: compatible_fid {cfid!r} collides with primary fid of {primary_others}")
                compat_others = sorted(x for x in compat_by_fid.get(cfid, []) if x != board)
                if compat_others:
                    errs.append(f"{board}: compatible_fid {cfid!r} also registered on {compat_others}")

    if errs:
        raise ValueError("board_metadata validation failed:\n  - " + "\n  - ".join(errs))


def main() -> int:
    data = json.loads(BOARDS_JSON.read_bytes())
    validate_manifest(data, require_reviewed=True, check_top_level=True)
    groups, _ = derive_shared_fid_groups(data["boards"])
    print(f"PASS board_metadata: {len(data['boards'])} boards, {len(groups)} shared FID groups")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
