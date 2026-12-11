#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce a non-increasing third-party dependency baseline (AGENTS.md 11.4).

Counts resolved third-party packages in every committed npm and pip lockfile
against ``dependency-baseline.json``. Fails when any lockfile gains packages,
when a new lockfile is unrecorded, or when a count shrank without ``--update``.

Usage:
    python3 scripts/check_dependency_baseline.py
    python3 scripts/check_dependency_baseline.py --update
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE_NAME = "dependency-baseline.json"
NPM_LOCKS = ("package-lock.json", "tools/a11y/package-lock.json")
PIP_GLOB = "requirements/*.txt"
PIP_PIN = re.compile(r"^[A-Za-z0-9_.-]+==[^\s\\]+")


def count_npm(path: Path) -> int:
    """Count resolved non-root package entries in an npm lockfile v3."""
    packages = json.loads(path.read_text(encoding="utf-8")).get("packages", {})
    return sum(1 for key in packages if key != "")


def count_pip(path: Path) -> int:
    """Count pinned package entries in a hash-pinned requirements lockfile."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return sum(1 for line in lines if PIP_PIN.match(line.strip()))


def measure(root: Path) -> dict[str, int]:
    """Return ``{relative_lockfile: package_count}`` across npm and pip."""
    counts: dict[str, int] = {}
    for rel in NPM_LOCKS:
        path = root / rel
        if path.is_file():
            counts[rel] = count_npm(path)
    for path in sorted(root.glob(PIP_GLOB)):
        counts[path.relative_to(root).as_posix()] = count_pip(path)
    return counts


def compare(current: dict[str, int], baseline: dict[str, int]) -> list[str]:
    """Return every ratchet violation between ``current`` and ``baseline``."""
    problems: list[str] = []
    for key, count in sorted(current.items()):
        if key not in baseline:
            problems.append(f"{key}: unrecorded lockfile ({count} packages)")
        elif count > baseline[key]:
            problems.append(f"{key}: dependency count rose from {baseline[key]} to {count}")
        elif count < baseline[key]:
            problems.append(
                f"{key}: dependency count shrank from {baseline[key]} to {count}; run --update"
            )
    for key in sorted(set(baseline) - set(current)):
        problems.append(f"{key}: removed lockfile still in baseline; run --update")
    return problems


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args not in ([], ["--update"]):
        print("usage: check_dependency_baseline.py [--update]", file=sys.stderr)
        return 2
    baseline_path = ROOT / BASELINE_NAME
    current = measure(ROOT)
    if args == ["--update"]:
        payload = {"lockfiles": dict(sorted(current.items())), "total": sum(current.values())}
        baseline_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(f"[deps-baseline] wrote {len(current)} lockfile(s), {payload['total']} total packages")
        return 0
    if not baseline_path.is_file():
        print(f"[deps-baseline] {BASELINE_NAME} is missing", file=sys.stderr)
        return 1
    baseline = json.loads(baseline_path.read_text(encoding="utf-8")).get("lockfiles", {})
    problems = compare(current, baseline)
    for item in problems:
        print(f"  - {item}", file=sys.stderr)
    if problems:
        return 1
    print(f"[deps-baseline] {len(current)} lockfile(s) within baseline ({sum(current.values())} packages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
