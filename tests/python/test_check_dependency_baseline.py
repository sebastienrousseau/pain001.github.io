# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for scripts/check_dependency_baseline.py (AGENTS.md section 11.4)."""

import json

import check_dependency_baseline as cdb


def _fixture_repo(root):
    (root / "package-lock.json").write_text(
        json.dumps({"packages": {"": {"name": "root"}, "node_modules/a": {}, "node_modules/b": {}}}),
        encoding="utf-8",
    )
    req = root / "requirements"
    req.mkdir()
    (req / "test.txt").write_text(
        "# comment\npytest==9.1.1 \\\n    --hash=sha256:abc\nradon==6.0.1\n",
        encoding="utf-8",
    )


def test_update_and_verify_baseline(tmp_path, monkeypatch, capsys):
    _fixture_repo(tmp_path)
    monkeypatch.setattr(cdb, "ROOT", tmp_path)

    assert cdb.main(["--bad"]) == 2
    capsys.readouterr()

    assert cdb.main([]) == 1
    assert "missing" in capsys.readouterr().err

    assert cdb.main(["--update"]) == 0
    assert "2 lockfile(s), 4 total packages" in capsys.readouterr().out

    assert cdb.main([]) == 0
    assert "within baseline (4 packages)" in capsys.readouterr().out


def test_detects_growth_shrink_unrecorded_and_removed(tmp_path, monkeypatch, capsys):
    _fixture_repo(tmp_path)
    monkeypatch.setattr(cdb, "ROOT", tmp_path)
    assert cdb.main(["--update"]) == 0
    capsys.readouterr()

    # Grow npm, shrink pip, add unrecorded pip, and inject stale baseline entry.
    (tmp_path / "package-lock.json").write_text(
        json.dumps(
            {
                "packages": {
                    "": {},
                    "node_modules/a": {},
                    "node_modules/b": {},
                    "node_modules/c": {},
                }
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "requirements" / "test.txt").write_text("pytest==9.1.1\n", encoding="utf-8")
    (tmp_path / "requirements" / "extra.txt").write_text("ruff==0.15.0\n", encoding="utf-8")
    data = json.loads((tmp_path / cdb.BASELINE_NAME).read_text(encoding="utf-8"))
    data["lockfiles"]["requirements/gone.txt"] = 1
    (tmp_path / cdb.BASELINE_NAME).write_text(json.dumps(data), encoding="utf-8")

    assert cdb.main([]) == 1
    err = capsys.readouterr().err
    assert "package-lock.json: dependency count rose from 2 to 3" in err
    assert "requirements/test.txt: dependency count shrank from 2 to 1" in err
    assert "requirements/extra.txt: unrecorded lockfile (1 packages)" in err
    assert "requirements/gone.txt: removed lockfile still in baseline" in err
