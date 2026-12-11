# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for scripts/author_copyright.py (AGENTS.md section 7.1.2)."""

import author_copyright as ac


def test_rewrite_replaces_existing_footer_note_and_appends_when_missing():
    old = (
        '<footer><p class="footer-note">© 2023–2026 '
        '<a href="https://sebastienrousseau.com/" rel="external author">Sebastien Rousseau</a>.</p></footer>'
    )
    assert ac.rewrite(old) == f"<footer>{ac.FOOTER_NOTE}</footer>"
    assert ac.rewrite("<footer><p>credit</p></footer>") == f"<footer><p>credit</p>{ac.FOOTER_NOTE}</footer>"
    assert ac.rewrite("<p>fragment</p>") == "<p>fragment</p>"


def test_normalise_and_check_across_site_tree(tmp_path, capsys):
    (tmp_path / "_csp").mkdir()
    (tmp_path / "_csp" / "ignored.html").write_text("<html></html>", encoding="utf-8")
    (tmp_path / "a.html").write_text(
        '<html><body><footer><p class="footer-note">old</p></footer></body></html>',
        encoding="utf-8",
    )
    (tmp_path / "b.html").write_text(
        f"<html><body><footer>{ac.FOOTER_NOTE}</footer></body></html>",
        encoding="utf-8",
    )
    assert ac.main(["--check", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert "a.html: missing canonical © 2026 author link in footer" in err

    assert ac.main([str(tmp_path)]) == 0
    assert "[author_copyright] normalised 1 page(s)" in capsys.readouterr().out

    assert ac.main(["--check", str(tmp_path)]) == 0
    assert "[author_copyright] verified 2 page(s)" in capsys.readouterr().out


def test_check_flags_page_without_footer_and_bad_usage(tmp_path, capsys, monkeypatch):
    (tmp_path / "bare.html").write_text("<html><body>no footer</body></html>", encoding="utf-8")
    assert ac.main(["--check", str(tmp_path)]) == 1
    assert "bare.html" in capsys.readouterr().err

    assert ac.main(["a", "b"]) == 2
    assert ac.main([str(tmp_path / "missing")]) == 2
    monkeypatch.setattr(ac, "ROOT", tmp_path)
    assert ac.main(["--check"]) == 2
    capsys.readouterr()
