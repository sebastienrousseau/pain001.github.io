#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""No emoji doing structural work in CSS.

The theme toggle renders its icon with `content: "☀️"` and
`content: "\U0001F319"`. An emoji in a CSS `content` property is not a
design decision that survives contact with users:

- it rasterises from the platform's emoji font, so the control looks
  different on macOS, Windows, Android and in a Linux VM, and identical
  to nothing else on the page;
- it ignores every colour token, so it cannot follow the theme it exists
  to switch, and it cannot take a focus or hover colour;
- it carries its own implicit meaning to a screen reader unless
  suppressed, and its meaning is not the control's label.

An inline SVG that inherits `currentColor` does all three correctly.

This gate is deliberately narrow: emoji in page content is fine, and so
is an emoji in a comment. Only `content:` in a stylesheet is rejected.

Run against the stylesheet sources: static/css, and PRISM's in _layouts.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS_DIRS = (ROOT / "static" / "css", ROOT / "_layouts")

CONTENT_RE = re.compile(r"content\s*:\s*(['\"])(.*?)\1", re.S)

# Pictographic ranges plus the variation selector that makes a glyph
# render in colour. Deliberately excludes arrows, box drawing and
# typographic marks, which are legitimate in `content`.
EMOJI_RE = re.compile(
    "["
    "\U0001F000-\U0001FAFF"
    "☀-➿"
    "️"
    "]"
)


def main() -> int:
    for css_dir in CSS_DIRS:
        if not css_dir.is_dir():
            print(f"{css_dir} not found", file=sys.stderr)
            return 1

    hits: list[tuple[str, int, str]] = []
    files = sorted(f for css_dir in CSS_DIRS for f in css_dir.glob("*.css"))
    for css in files:
        body = css.read_text(encoding="utf-8", errors="replace")
        for match in CONTENT_RE.finditer(body):
            value = match.group(2)
            if EMOJI_RE.search(value):
                line = body.count("\n", 0, match.start()) + 1
                hits.append((css.name, line, value))

    print(f"scanned {len(files)} stylesheet(s)")
    if hits:
        print(f"FAIL {len(hits)} emoji in a CSS content property")
        for name, line, value in hits[:8]:
            print(f"     {name}:{line}  content: {value!r}")
        print("     use an inline SVG that inherits currentColor instead")
        return 1

    print("result: CLEAN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
