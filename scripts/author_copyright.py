#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce and verify the canonical author copyright link across built pages.

AGENTS.md section 7.1.2 requires every website page to link the copyright
line that names Sebastien Rousseau to https://sebastienrousseau.com/ with
``rel="author"`` on the name alone:

    © 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>

Usage:
    python3 scripts/author_copyright.py <site-dir>          # normalise built pages
    python3 scripts/author_copyright.py --check <site-dir>  # validate built pages
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHOR_LINE = '© 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>'
FOOTER_NOTE = (
    f'<p class="footer-note">{AUTHOR_LINE}. '
    "Core dual-licensed Apache-2.0 / MIT; companion packages Apache-2.0.</p>"
)
NOTE_RE = re.compile(r'<p class="footer-note">.*?</p>', re.DOTALL)
FOOTER_RE = re.compile(r"<footer\b[^>]*>(.*?)</footer>", re.DOTALL)


def html_pages(site: Path) -> list[Path]:
    """Every built HTML page outside the extracted CSP asset folder."""
    return [p for p in sorted(site.rglob("*.html")) if "_csp" not in p.parts]


def rewrite(html: str) -> str:
    """Ensure the page footer carries the canonical copyright line."""
    if NOTE_RE.search(html):
        return NOTE_RE.sub(FOOTER_NOTE, html, count=1)
    if "</footer>" in html:
        return html.replace("</footer>", FOOTER_NOTE + "</footer>", 1)
    return html


def check(site: Path) -> list[str]:
    """Return every built page whose footer lacks the canonical author link."""
    problems: list[str] = []
    for page in html_pages(site):
        rel = page.relative_to(site).as_posix()
        match = FOOTER_RE.search(page.read_text(encoding="utf-8"))
        if not match or AUTHOR_LINE not in match.group(1):
            problems.append(f"{rel}: missing canonical © 2026 author link in footer")
    return problems


def normalise(site: Path) -> int:
    """Rewrite every built page in ``site`` to carry the canonical author link."""
    changed = 0
    for page in html_pages(site):
        html = page.read_text(encoding="utf-8")
        fixed = rewrite(html)
        if fixed != html:
            page.write_text(fixed, encoding="utf-8")
            changed += 1
    print(f"[author_copyright] normalised {changed} page(s)")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    is_check = "--check" in args
    rest = [a for a in args if a != "--check"]
    target = Path(rest[0]) if rest else ROOT / "site"
    if len(rest) > 1 or not target.is_dir():
        print("usage: author_copyright.py [--check] [site-dir]", file=sys.stderr)
        return 2
    if not is_check:
        return normalise(target)
    problems = check(target)
    for item in problems:
        print(item, file=sys.stderr)
    if problems:
        print(f"[author_copyright] {len(problems)} page(s) failed", file=sys.stderr)
        return 1
    print(f"[author_copyright] verified {len(html_pages(target))} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
