# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build test pytest complexity audit lint deps verify check serve theme-sync demo fuzz clean

all: verify

build:
	./build.sh

test: build pytest
	npm run coverage
	python3 scripts/css_minify.py
	python3 scripts/validate_try_i18n.py
	python3 scripts/validate_pages_i18n.py pages_i18n
	python3 scripts/validate_pages_i18n.py docs_i18n
	python3 scripts/validate_runtime_i18n.py
	python3 scripts/validate_i18n_keys_live.py
	python3 scripts/validate_content_integrity.py
	python3 scripts/validate_headings.py
	python3 scripts/validate_fonts.py
	python3 scripts/validate_css_content.py
	python3 scripts/validate_contrast.py
	python3 scripts/validate_proof.py
	python3 scripts/validate_security_txt.py
	python3 scripts/validate_sitemap.py
	python3 scripts/validate_jsonld.py
	python3 scripts/validate_seo_meta.py site
	python3 scripts/validate_links.py site
	python3 scripts/validate_versions.py
	python3 scripts/validate_no_commercial.py
	python3 scripts/validate_claims.py
	python3 scripts/validate_locale_index.py
	python3 scripts/author_copyright.py --check site

# Regression tests for the build and release scripts. They run in their own
# virtualenv, built once from the hash-pinned requirements/test.txt.
.venv/.installed: requirements/test.txt
	python3 -m venv .venv
	.venv/bin/python -m pip install --quiet --require-hashes -r requirements/test.txt
	touch $@

# Fails below 100% line and branch coverage of scripts/ (see .coveragerc).
pytest: .venv/.installed
	.venv/bin/python -m pytest tests/python -q -p no:cacheprovider --cov=scripts --cov-report=term

audit: build
	ssg audit -f ssg.toml -o site --severity warn --fail-on warn

lint:
	./scripts/verify_release_version.sh
	python3 scripts/validate_readme.py
	python3 scripts/validate_markdown_links.py
	python3 scripts/check_dependency_baseline.py
	python3 scripts/release_notes.py --check
	ruff check scripts tests fuzz
	npm run lint
	npx --no-install markdownlint-cli2
	codespell
	reuse lint
	python3 scripts/validate_spdx_headers.py

# Separate from lint: this one talks to the npm registry.
deps:
	python3 scripts/audit_deps.py

# Per-function ceilings (cyclomatic 10, cognitive 15, Halstead 30, 60
# lines; 500 lines per file) against complexity-baseline.json, which may
# only shrink. See scripts/check_complexity.py.
complexity: .venv/.installed
	.venv/bin/python scripts/check_complexity.py

fuzz:
	python3 fuzz/replay_corpus.py
	node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON --test tests/try-demo.property.test.js

verify: lint complexity fuzz test audit

# The workspace name for the full local gate.
check: verify

serve: build
	cd site && python3 -m http.server 8099 --bind 127.0.0.1

demo:
	./scripts/render_demo.sh

# The layouts come from themes/remit in ssg-themes.github.io. Copy them
# over _layouts/ and show what changed; CI runs the same target against
# the commit pinned in ci.yml (THEME_SHA).
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	rm -rf output Pain001 site
