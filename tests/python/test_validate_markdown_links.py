# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for scripts/validate_markdown_links.py (C2.L3 linkcheck gate)."""

import validate_markdown_links as vml


def test_valid_and_broken_markdown_links(tmp_path, capsys):
    (tmp_path / "LICENSE").write_text("ok", encoding="utf-8")
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "GUIDE.md").write_text("# Guide\n\nSee [root](/LICENSE) and [anchor](#guide).\n", encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "# Project\n\n"
        "- [Guide](docs/GUIDE.md#guide)\n"
        "- [Web](https://pain001.com/)\n"
        "- [Empty]()\n"
        "- `[Ignored](missing-inline.md)`\n"
        "```markdown\n[Ignored](missing-fenced.md)\n```\n",
        encoding="utf-8",
    )

    assert vml.main([str(tmp_path)]) == 0
    assert "verified relative links across 2 Markdown file(s)" in capsys.readouterr().out

    (docs / "BROKEN.md").write_text("See [missing](nope.md).\n", encoding="utf-8")
    assert vml.main([str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert "docs/BROKEN.md: broken relative link -> nope.md" in err


def test_without_docs_dir_and_bad_usage(tmp_path, capsys, monkeypatch):
    (tmp_path / "README.md").write_text("# Solo\n", encoding="utf-8")
    monkeypatch.setattr(vml, "ROOT", tmp_path)
    assert vml.main([]) == 0
    assert "1 Markdown file(s)" in capsys.readouterr().out

    assert vml.main(["a", "b"]) == 2
    assert vml.main([str(tmp_path / "missing")]) == 2
    capsys.readouterr()
