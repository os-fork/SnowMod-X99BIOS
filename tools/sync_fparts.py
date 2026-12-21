#!/usr/bin/env python3
"""Sync and verify unified fparts.txt from common/fparts.txt across all board dirs."""

from __future__ import annotations

import argparse
import hashlib
import pathlib
import sys


REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
CANONICAL = REPO_ROOT / "common" / "fparts.txt"


def normalize_crlf(data: bytes) -> bytes:
    text = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    if not text.endswith(b"\n"):
        text += b"\n"
    return text.replace(b"\n", b"\r\n")


def find_board_targets() -> list[pathlib.Path]:
    targets: list[pathlib.Path] = []
    for child in sorted(REPO_ROOT.iterdir()):
        if not child.is_dir() or child.name.startswith(".") or child.name in {"common", "tools", "docs"}:
            continue
        candidate = child / "fparts.txt"
        if candidate.exists():
            targets.append(candidate)
    return targets


def count_entries(data: bytes) -> int:
    text = data.decode("utf-8", errors="replace")
    return sum(1 for line in text.splitlines() if line.strip() and not line.strip().startswith(";"))


def is_pure_crlf(data: bytes) -> bool:
    return data.endswith(b"\r\n") and b"\n" not in data.replace(b"\r\n", b"") and b"\r" not in data.replace(b"\r\n", b"")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync or check unified fparts.txt across X99BIOS boards.")
    parser.add_argument("--check", action="store_true", help="Verify all targets match common/fparts.txt without writing.")
    parser.add_argument("--extra", action="append", default=[], help="Extra target fparts.txt path(s) to sync/check.")
    args = parser.parse_args()

    if not CANONICAL.exists():
        print(f"ERROR: canonical file not found: {CANONICAL}", file=sys.stderr)
        return 1

    raw = CANONICAL.read_bytes()
    canonical = normalize_crlf(raw)

    if args.check:
        if raw != canonical or not is_pure_crlf(raw):
            print(f"ERROR: {CANONICAL} is not normalized to pure CRLF.", file=sys.stderr)
            return 1
    else:
        if raw != canonical:
            CANONICAL.write_bytes(canonical)

    targets = find_board_targets()
    extra_targets = [pathlib.Path(p).resolve() for p in args.extra]
    all_targets = targets + extra_targets

    md5 = hashlib.md5(canonical).hexdigest()
    entries = count_entries(canonical)

    mismatches: list[pathlib.Path] = []
    updated = 0
    for target in all_targets:
        if args.check:
            if not target.exists() or target.read_bytes() != canonical:
                mismatches.append(target)
        else:
            if not target.exists() or target.read_bytes() != canonical:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(canonical)
                updated += 1

    if args.check:
        if mismatches:
            print(f"FAIL: {len(mismatches)} / {len(all_targets)} targets differ from {CANONICAL}:", file=sys.stderr)
            for m in mismatches:
                print(f"  - {m}", file=sys.stderr)
            return 1
        print(
            f"OK: {len(targets)} boards + {len(extra_targets)} extra target(s) match "
            f"{CANONICAL} (entries={entries}, md5={md5}, CRLF)"
        )
        return 0

    print(
        f"SYNCED: {updated} updated ({len(targets)} boards + {len(extra_targets)} extra target(s)) "
        f"from {CANONICAL} (entries={entries}, md5={md5}, CRLF)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
