#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check local relative links across repository Markdown documentation (C2.L3).

Scans primary documentation files (root ``*.md`` and ``docs/**/*.md``) and
verifies that every relative Markdown target resolves to an existing file or
directory inside the repository. Fenced code blocks are ignored.

Usage:
    python3 scripts/validate_markdown_links.py [repo-root]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCED_RE = re.compile(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#")


def doc_files(root: Path) -> list[Path]:
    """Return every root and ``docs/`` Markdown file to check."""
    files = list(root.glob("*.md"))
    docs = root / "docs"
    if docs.is_dir():
        files.extend(docs.rglob("*.md"))
    return sorted(set(files))


def check_file(path: Path, root: Path) -> list[str]:
    """Return broken relative link descriptions in ``path``."""
    stripped = INLINE_CODE_RE.sub("", FENCED_RE.sub("", path.read_text(encoding="utf-8")))
    rel_doc = path.relative_to(root).as_posix()
    broken: list[str] = []
    for raw in LINK_RE.findall(stripped):
        target = raw.strip("<>")
        if not target or target.startswith(EXTERNAL_PREFIXES):
            continue
        file_part = target.split("#", 1)[0].split("?", 1)[0]
        resolved = (root / file_part.lstrip("/")) if file_part.startswith("/") else (path.parent / file_part)
        if not resolved.exists():
            broken.append(f"{rel_doc}: broken relative link -> {target}")
    return broken


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]).resolve() if args else ROOT
    if len(args) > 1 or not root.is_dir():
        print("usage: validate_markdown_links.py [repo-root]", file=sys.stderr)
        return 2
    files = doc_files(root)
    problems = [item for doc in files for item in check_file(doc, root)]
    for item in problems:
        print(f"  - {item}", file=sys.stderr)
    if problems:
        print(f"[linkcheck] {len(problems)} broken link(s) across {len(files)} Markdown file(s)", file=sys.stderr)
        return 1
    print(f"[linkcheck] verified relative links across {len(files)} Markdown file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
