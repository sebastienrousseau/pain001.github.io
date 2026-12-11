#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Replay committed fuzz and regression corpus inputs against site validators.

Runs every JSON corpus fixture in ``fuzz/corpus/`` through the HTML/SEO and
post-build repair modules, asserting expected invariants and idempotency.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = Path(__file__).resolve().parent / "corpus"
sys.path.insert(0, str(ROOT / "scripts"))

import author_copyright  # noqa: E402
import tag_descriptions  # noqa: E402
import validate_seo_meta  # noqa: E402


def run_case(case: dict) -> str | None:
    """Execute one corpus case and return an error string on failure."""
    name = case["name"]
    kind = case["kind"]
    html = case["html"]
    if kind == "seo":
        got = validate_seo_meta.page_problems(case["rel"], html)
        if len(got) != case["expect_problems"]:
            return f"{name}: expected {case['expect_problems']} problem(s), got {len(got)}: {got}"
        return None
    if kind == "copyright":
        once = author_copyright.rewrite(html)
        twice = author_copyright.rewrite(once)
        if once != twice or case["expect_contains"] not in once:
            return f"{name}: copyright rewrite failed invariant or idempotency"
        return None
    if kind == "tag_description":
        once = tag_descriptions.rewrite(html)
        twice = tag_descriptions.rewrite(once)
        if once != twice or case["expect_contains"] not in once:
            return f"{name}: tag description rewrite failed invariant or idempotency"
        return None
    return f"{name}: unknown corpus kind {kind!r}"


def main() -> int:
    files = sorted(CORPUS_DIR.glob("*.json"))
    if not files:
        print("[fuzz] no corpus files found under fuzz/corpus/", file=sys.stderr)
        return 1
    total = 0
    failures: list[str] = []
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        for case in payload.get("cases", []):
            total += 1
            err = run_case(case)
            if err:
                failures.append(f"{path.name}::{err}")
    for failure in failures:
        print(f"  - {failure}", file=sys.stderr)
    if failures:
        print(f"[fuzz] {len(failures)} failure(s) across {total} corpus case(s)", file=sys.stderr)
        return 1
    print(f"[fuzz] replayed {total} corpus case(s) across {len(files)} file(s): all clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
