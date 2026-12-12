# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The hero image must be discoverable before blocking stylesheets."""

import json
from html.parser import HTMLParser

import postbuild_fix as build


class Tags(HTMLParser):
    """Collect attributes without depending on generated whitespace."""

    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def test_responsive_hero_preload_matches_picture(tmp_path, monkeypatch):
    """Reuse the picture's exact candidates for English and translated pages."""
    mapping = tmp_path / "photos.json"
    mapping.write_text(json.dumps({"pages": {"try": "test-photo"}}))
    monkeypatch.setattr(build, "PAGE_PHOTO_MAP", mapping)
    monkeypatch.setattr(build, "band_path", lambda photo: "/img/" + photo)
    for route in ("try", "fr/try"):
        page = tmp_path / route / "index.html"
        page.parent.mkdir(parents=True)
        page.write_text('<html><head><link rel="stylesheet" href="/site.css">'
                        '</head><body><section class="page-hero"></section></body></html>')
    build.add_page_photos(tmp_path)
    for page in tmp_path.rglob("index.html"):
        tags = Tags()
        tags.feed(page.read_text())
        preloads = [a for t, a in tags.tags if t == "link" and a.get("as") == "image"]
        assert len(preloads) == 1
        preload = preloads[0]
        picture_source = next(a for t, a in tags.tags if t == "source")
        assert preload["rel"] == "preload"
        assert preload["type"] == picture_source["type"] == "image/avif"
        assert preload["imagesrcset"] == picture_source["srcset"]
        assert preload["imagesizes"] == picture_source["sizes"]
        assert preload["fetchpriority"] == "high"
        assert tags.tags.index(("link", preload)) < next(
            i for i, (t, a) in enumerate(tags.tags)
            if t == "link" and a.get("rel") == "stylesheet"
        )
        original = page.read_text()
        build.add_page_photos(tmp_path)
        assert page.read_text() == original


def test_preload_follows_the_viewport_meta(tmp_path, monkeypatch):
    """Before the viewport meta, imagesizes is read at the 980px default
    width, so a phone preloads the 1600px band instead of the 768px one."""
    mapping = tmp_path / "photos.json"
    mapping.write_text(json.dumps({"pages": {"try": "test-photo"}}))
    monkeypatch.setattr(build, "PAGE_PHOTO_MAP", mapping)
    monkeypatch.setattr(build, "band_path", lambda photo: "/img/" + photo)
    page = tmp_path / "try" / "index.html"
    page.parent.mkdir(parents=True)
    page.write_text('<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
                    '<link rel="stylesheet" href="/site.css"></head>'
                    '<body><section class="page-hero"></section></body></html>')
    build.add_page_photos(tmp_path)
    parser = Tags()
    parser.feed(page.read_text())
    order = [(t, a.get("name") or a.get("rel")) for t, a in parser.tags]
    assert order.index(("meta", "viewport")) < order.index(("link", "preload")) < order.index(("link", "stylesheet"))
    preload = next(a for t, a in parser.tags if t == "link" and a.get("rel") == "preload")
    assert preload["imagesizes"] == "(min-width: 78rem) 76rem, (min-width: 64rem) 58vw, (min-width: 48rem) 46vw, 85vw"
