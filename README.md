<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/pain001-web/v1/logos/pain001-web.svg" alt="pain001.com logo" width="128" />
</p>

<h1 align="center">pain001.com</h1>

<p align="center">
  The official website, documentation hub, and client-side WebAssembly validator for the Pain001 open-source ISO 20022 payment initiation suite.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/pain001.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/pain001.github.io/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://pain001.com"><img src="https://img.shields.io/badge/website-pain001.com-fc8d62?style=for-the-badge&logo=cloudflare" alt="Website: pain001.com" height="28" /></a>
  <a href="https://pain001.com/documentation/"><img src="https://img.shields.io/badge/docs-pain001.com-07172b?style=for-the-badge&labelColor=555555&logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/pain001.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/pain001.github.io?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001.github.io/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/Toolchain-Node%2024%2B%20%7C%20Python%203.12%2B-93450a.svg?style=for-the-badge&logo=nodedotjs" alt="Toolchain: Node 24+ | Python 3.12+" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/pain001-web/v1/images/demo-0.0.98.gif" alt="pain001.com homepage in light and dark themes showing ISO 20022 schemas, XSD validation, and browser sandbox" width="100%" />
</p>

---

## Contents

<!-- markdownlint-disable MD036 -->

**Getting started**

- [Install](#install): clone and pin the generator; there is no installable artifact
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): build the site and serve it locally

**The pain001.com ecosystem**

- [The pain001.com ecosystem](#the-pain001com-ecosystem): the fourteen repositories in the Pain001 suite

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what the built site contains
- [Ecosystem comparison](#ecosystem-comparison): why the comparison lives in the library
- [Benchmarks](#benchmarks): the performance budgets CI enforces
- [Features](#features): repository layout and what each directory owns
- [Configuration](#configuration): `ssg.toml`, the generator pin, the compliance declaration
- [Examples](#examples): regenerating the site from a library release

**Operational**

- [When not to use pain001.com](#when-not-to-use-pain001com): limitations
- [Development](#development): build, post-build passes, gates, content editing
- [Security](#security): reporting, hardening, supply chain
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): SemVer axis, URL durability, toolchain discipline
- [License](#license)

<!-- markdownlint-enable MD036 -->

---

## Install

### As a library

Not applicable: this repository builds <https://pain001.com> using the latest
[Static Site Generator (ssg)][00] release (**0.0.77**) and deploys the gated
output to Cloudflare Workers static assets via `ci.yml` and
`deploy-cloudflare.yml`. It produces a static website, not a command-line
binary (no `musl` static binary deliverable) or a library package tracked by
Repology. CI compiles the site using the `x86_64-unknown-linux-musl` static
binary of `ssg`, and `GNUmakefile` provides a staged `DESTDIR`/`PREFIX` target
for inspecting or archiving the built `site/` tree. To install the payment
library itself, see [pain001](https://github.com/sebastienrousseau/pain001). To
build the site from source, clone it and pin the generator:

```bash
git clone https://github.com/sebastienrousseau/pain001.github.io.git
cd pain001.github.io
cargo install ssg --locked --version 0.0.77
npm ci
```

Release archives of the built site are available from
[GitHub Releases](https://github.com/sebastienrousseau/pain001.github.io/releases)
for review or static hosting.

---

## Requirements

| Component | Floor | Enforced by |
| :--- | :--- | :--- |
| Node.js | 24+ (22 LTS and 24 tested) | `engines` in `package.json`; the `node-matrix` job runs the unit tests on Node 22 and 24 |
| Python | 3.12+ | `python-version` in `ci.yml`; generators, post-build passes, and 100% coverage validators |
| Static Site Generator (ssg) | 0.0.77, the latest release | `SSG_VERSION` and `SSG_SHA256` in `ci.yml` and `mise.toml` |
| Chrome or Chromium | any current | layout, print, accessibility, and Lighthouse gates |

**Minimum toolchain policy.** The minimum toolchain floor may rise only in a
documented release when an upstream end-of-life milestone, a security fix, a
parser correctness fix, or a required generator feature demands it; the reason
must appear in `CHANGELOG.md` and [`docs/MIGRATION.md`](docs/MIGRATION.md). Full
policy rules are in [`docs/POLICIES.md`](docs/POLICIES.md). No distro LTS
compatibility is claimed beyond those explicit floors.

---

## Quick Start

```bash
make build     # build, post-build repairs, publish to site/
make serve     # serve site/ on http://127.0.0.1:8099/
make verify    # reproduce the non-network CI gates
make deps      # audit npm advisories against the documented exceptions
```

---

## The pain001.com ecosystem

This website joined the Pain001 suite at 0.0.82. All fourteen repositories in
the ecosystem (core, companions, scaffold, native extension, website, and the
five typed SDKs for Go, Java, Rust, .NET, and C++) share one release version.
The package reference is in [`docs/ECOSYSTEM.md`](docs/ECOSYSTEM.md).

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [pain001](https://github.com/sebastienrousseau/pain001) | Core library, CLI and REST API; the validation pipeline everything else calls | Generate and validate pain.001 files in code or from the shell |
| [pain001-mcp](https://github.com/sebastienrousseau/pain001-mcp) | MCP server exposing the pipeline as tools for AI agents | Let an AI agent validate and build payment files |
| [pain001-lsp](https://github.com/sebastienrousseau/pain001-lsp) | Language server: diagnostics on payment files as you type | Editor feedback on CSV, JSON and XML payment inputs |
| [pain001-loader-mt101](https://github.com/sebastienrousseau/pain001-loader-mt101) | SWIFT MT101 bridge onto the ISO 20022 pipeline | Migrate MT101 batches to pain.001 |
| [pain001-loader-xlsx](https://github.com/sebastienrousseau/pain001-loader-xlsx) | Excel on-ramp with the spreadsheet hazards handled | Turn treasury spreadsheets into pain.001 |
| [pain001-mockbank](https://github.com/sebastienrousseau/pain001-mockbank) | Synthetic SFTP bank replies for integration tests; container distribution | Test a payment flow end to end without a bank |
| [pain001-plugin-template](https://github.com/sebastienrousseau/pain001-plugin-template) | Cookiecutter source scaffold for an external loader | Start a new input-format loader |
| [pain001-fast](https://github.com/sebastienrousseau/pain001-fast) | Experimental native validation helpers; source and wheels on GitHub | Try faster validation paths |
| **[pain001.com](https://github.com/sebastienrousseau/pain001.github.io)** | This website, documentation hub and client-side WebAssembly validator | Evaluate the suite and try it in the browser |
| [pain001-sdk-go](https://github.com/sebastienrousseau/pain001-sdk-go) | Go client for the REST API, tested against the core's conformance kit in CI | Call a `pain001 serve` instance from Go |
| [pain001-sdk-java](https://github.com/sebastienrousseau/pain001-sdk-java) | Java client for the REST API, tested against the core's conformance kit in CI | Call a `pain001 serve` instance from Java |
| [pain001-sdk-rust](https://github.com/sebastienrousseau/pain001-sdk-rust) | Rust client for the REST API, tested against the core's conformance kit in CI | Call a `pain001 serve` instance from Rust |
| [pain001-sdk-dotnet](https://github.com/sebastienrousseau/pain001-sdk-dotnet) | .NET client for the REST API, tested against the core's conformance kit in CI | Call a `pain001 serve` instance from .NET |
| [pain001-sdk-cpp](https://github.com/sebastienrousseau/pain001-sdk-cpp) | C++ client for the REST API, tested against the core's conformance kit in CI | Call a `pain001 serve` instance from C++ |

---

## Capabilities at a glance

Measured on the current build.

| Area | Capability | Status |
| :--- | :--- | :--- |
| Pages | 715 built pages; 407 canonical URLs in the sitemap (utility pages such as the 404, offline, redirect, and unindexed locale pages are noindexed and left out) | Shipped |
| Locales | 34, with an hreflang cluster per indexed localised page and RTL handling for 3 | Shipped |
| Browser demo | `/try/` runs the `pain001` library itself in WebAssembly, same-origin runtime, offline-capable; payment data never leaves the browser | Shipped |
| Example corpus | 42 scenarios, each on an English page and five translated pages (252 in all), with schema.org `Dataset` markup, downloadable inputs and expected output | Shipped |
| Agent discovery | `llms.txt`, `llms-full.txt` and a JSON search index | Shipped |
| Structured data | JSON-LD on every page: `WebSite` and `WebPage`, plus `BreadcrumbList` wherever a breadcrumb trail shows; the corpus scenario pages add `Dataset`, `DataCatalog`, `DataDownload` and `Organization` | Shipped |

---

## Ecosystem comparison

Not applicable to this repository. A comparison against other ISO 20022
tooling is a claim about the library, not about its website, so it is
maintained with the library and published at
<https://pain001.com/competitors-comparison/>. Reproducing it here would
create a second copy to drift.

---

## Benchmarks

`scripts/perf_budget.mjs` gates every push. Thirteen routes, one per layout
and generator, are measured under five Lighthouse profiles (mobile, tablet,
desktop, 4K and 8K), and **all four categories must score exactly 100**:
performance, accessibility, best practices and SEO. The performance score is
computed from the timing metrics (LCP, FCP, total blocking time, CLS, speed
index), so they are gated through it. A performance-only 99 is measured once
more and the second sample counts, because a shared CI runner makes single
samples noisy; a real regression fails both.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Byte budget: `/`, `/documentation/`, `/compliance-toolkit/`, `/example-corpus/`, `/why/`, `/for-banks/`, `/competitors-comparison/`, `/corpus-gb-fps-single/`, `/tags/iso-20022/`, `/fr/`, `/ar/` | 300 KiB | Lighthouse in CI, `ubuntu-24.04` runner |
| Byte budget: `/try/` (before the WebAssembly runtime, which loads on intent), `/message-spec-pain.001.001.09/` | 400 KiB | Lighthouse in CI, `ubuntu-24.04` runner |
| Lighthouse categories, five profiles | 100 | Lighthouse in CI, `ubuntu-24.04` runner |

---

## Features

| Path | Purpose |
| :--- | :--- |
| `_posts/` | Page content (Markdown + front matter), the source of truth. Corpus scenario pages (`corpus-*.md`, `<locale>-corpus-*.md`) and message-spec pages are **generated**; edit the generator, not the page |
| `_layouts/` | HTML templates and the PRISM design they load (`styles.css`, `main.js`, `theme-init.js` and the remit theme's `remit-prism.css` and `.js`), which ssg fingerprints with integrity hashes. `base` holds the head: the CSP meta, the security metas and the JSON-LD graph are declared once there and inherited by `index`, `page`, `contact` and `try` |
| `static/` | Copied verbatim into the output: the demo's ES modules (`js/`), the Pyodide runtime manifest (`pyodide/pain001-runtime.json`; the runtime and wheels it pins are fetched and hash-verified by `scripts/fetch_runtime.py` at build time, never committed), corpus files, schemas and samples (`corpus/`), the service worker, the vendored analytics beacon |
| `scripts/` | Generators, the post-build passes, translation tables and the validators CI runs |
| `tests/` | Node and Python tests: 100% coverage suites for shipped JavaScript and `scripts/*.py`, property fuzzing, and browser engine integration against the fetched runtime |
| `site/` | The built site, produced by `build.sh`; ignored by git and uploaded by CI for the Workers deploy |
| `.github/workflows/` | `ci.yml` (build, every gate, then the Workers deploy: a workers.dev preview from `feat/**`, pain001.com from `main`), `deploy-cloudflare.yml` (the deploy, and a wrangler dry run on pull requests), `release.yml` (signed-tag release: archive, SBOM, attestations), `release-backfill.yml` (completes the release of an existing tag: archive, SBOM, attestations), `regenerate.yml` (library-release regeneration, exports a source patch), `dated-claims.yml` (weekly check of dated regulatory claims), `codeql.yml`, `scorecard.yml`, `dco.yml`, `suite-consistency.yml` |

---

## Configuration

| File | What it controls |
| :--- | :--- |
| `ssg.toml` | Site name, description, language, base URL, and the content, template and output directories |
| `SSG_VERSION` in `.github/workflows/ci.yml` | The generator pin, single-sourced: it is both the install version and the release archive verified by `SSG_SHA256` |
| `.compliance.yml` | Declared compliance tier, criticality and owner, per the workspace standard |
| `scripts/perf_budget.mjs` | Routes, Lighthouse profiles and byte budgets |

---

## Examples

Everything derived from the library is regenerated from the installed version:

```bash
python3 scripts/generate_try_samples.py                 # demo corpus samples
python3 scripts/generate_corpus_page.py <path-to-pain001-checkout>
python3 scripts/stamp_version.py <version>              # version literals on pages
./build.sh
```

`regenerate.yml` does exactly this, pins the demo's pain001 wheel with
`scripts/library_release.py`, runs the gates, and uploads a source patch
with its SHA-256 checksum. Review and apply that patch in the existing
`feat/v<version>` suite iteration PR, then SSH-sign and DCO-sign the commit.
The workflow has read-only repository access and creates no additional PR.
It runs every six hours when PyPI is ahead of the demo. The library can also
send a `repository_dispatch` (`suite-release`) using its configured dispatch
token, or a maintainer can request a version manually. Every invocation
produces review artifacts; the legacy `dry_run` input remains accepted.

---

## When not to use pain001.com

Do not use this website as a bank connectivity service, legal or regulatory
advice, a substitute for your bank's implementation guide, or proof that a
file is eligible for a particular account and channel. The browser demo is a
local validation aid and never submits payments. Use the separate Pain001
library for production automation, and complete bank certification before
going live.

---

## Development

```bash
make build     # build the site into site/
make test      # Python and JavaScript tests with their 100% coverage floors, then the validators
make lint      # README, release notes, ruff, ESLint, markdownlint, codespell, REUSE
make verify    # lint, complexity, fuzz, test and the ssg audit: the local gate
make theme-sync THEME_DIR=<checkout>/themes/remit  # copy _layouts/ from the theme
```

`_layouts/` is a copy of `themes/remit` in
[ssg-themes.github.io](https://github.com/sebastienrousseau/ssg-themes.github.io),
which publishes it as a site theme in the gallery. Change a layout there
first, then run `make theme-sync` here and bump `THEME_SHA` in
`.github/workflows/ci.yml` in the same pull request; CI fails when the
two differ.

[DEVELOPMENT.md](DEVELOPMENT.md) is the single developer entry point:
toolchain setup, every CI gate reproduced locally, test layout and the
release model.

### Build

Prerequisites: the Rust toolchain with `cargo install ssg --locked --version 0.0.77`,
Node 22+ (Node 24+ recommended), Python 3.12 with the `pain001` library installed
for the generators and the snippet gate, and Chrome for the browser gates.

```bash
./build.sh          # build, post-build repairs, publish to site/
./build.sh --audit  # same, then ssg's audit gates at warn severity
```

`build.sh` takes a lock, then runs, in order: `scripts/fetch_runtime.py`,
`scripts/traction.py` (PyPI and GitHub figures into the governance page),
`scripts/claims.py refresh`, `ssg build`, `scripts/sbom_serial.py` (a
deterministic `serialNumber` for the SBOM), `scripts/postbuild_fix.py` (the
passes below), `scripts/breadcrumb_ld.py` (schema.org `BreadcrumbList` from
each page's visible, translated breadcrumb trail), `scripts/tag_descriptions.py`,
`scripts/author_copyright.py`, the `static/` copy,
`postbuild_fix.py --optimise-assets` (one SRI-protected stylesheet bundle per
layout, comments stripped from the site's own scripts), sample CSV generation,
`postbuild_fix.py --stamp-sw`, and `scripts/carry_forward_assets.py`, then
publishes the result to `site/`.

### The post-build passes

`scripts/postbuild_fix.py` runs once over the ssg output before the
`static/` copy, then with `--optimise-assets` and `--stamp-sw` after it. Each pass
exists because a specific defect shipped without it; the script's
docstrings say which.

| Pass | What it does |
| :--- | :--- |
| Per-page repairs | Unescape the head metas and body markup ssg entity-escaped; drop duplicate `description` and `viewport` metas; re-escape inline `<code>` so element names read as text; add heading ids, anchors, a Contents block and a reading time; wrap tables for horizontal scroll and stamp their column labels; flatten nested `<pre>`; strip `align` attributes; move body stylesheets to the head; strip `/try/`'s redundant second font preload |
| `add_version_requirements` | Version literals on the package pages, before the locale copies are made |
| `fix_tag_pages` | The taxonomy pages ssg emits outside the layouts: CSP, og:image, stylesheet, viewport, icon links and the measurement beacon |
| `fix_social_descriptions`, `fix_double_encoded_meta`, `fix_manifest` | Share-card descriptions aligned with the page, doubled entities undone, the web-app manifest colour |
| `fix_try_strip` | The status strip mirrored onto the demo page |
| `localise_pages`, `gen_try_locales`, `gen_journey_locales` | The 34 locale variants of the home page, the demo and the journey and docs pages, from the translation tables in `scripts/*_i18n/` |
| `relocate_corpus_locales` | The five-locale corpus scenario pages moved under `/<locale>/`, their six-way hreflang cluster, and the paths ssg derived from file names rewritten in feeds, tag pages and the search index |
| `inject_dataset_ld`, `write_llms` | schema.org Dataset markup per scenario page from `scripts/corpus_pages.json`; `llms.txt` and `llms-full.txt` for agents |
| `stamp_suite_version` | "Generated against pain001 X" inside every footer |
| `add_page_photos` | The photo band at the top of every page hero and tag page, AVIF first with WebP as the fallback and responsive tablet/desktop `sizes`, from `scripts/page_photos.json` |
| `mark_dated_content`, `retitle_tag_pages`, `defer_ssg_search`, `ensure_social_metadata` | Expired ribbons removed and timeline milestones marked by build date; ssg's tag-page titles rewritten; ssg's search script deferred off the first-paint path; share-card metadata on any page missing it |
| `mark_noindex_pages`, `regen_sitemap`, `gen_legacy_redirects` | The 404 page published at `/404.html` and noindexed with the offline and form-confirmation pages; the sitemap from what was built, without them; redirect stubs for the old localised-brief URLs |
| `taxonomy_language_and_index`, `name_table_regions`, `promote_bold_questions` | Language attributes and an index on the tag pages; an accessible name for each scrollable table region; bold-only question paragraphs promoted to headings |
| `normalise_site_shell` | One CSP on every page, carrying the hash of the theme script it inlines into the head (stored theme and motion choice applied before first paint, with no render-blocking request); taxonomy and redirect pages given the site header, footer and stylesheet |
| `--optimise-assets` | Each layout's stylesheets merged into one SRI-protected bundle, and block comments stripped from the site's own scripts |
| `--stamp-sw` | The legacy redirect map written into `/js/redirect.js` (the script redirects only to those paths), then the service worker's cache name derived from the bytes it caches, run after `static/` and the samples exist |

`build.sh` also runs `scripts/carry_forward_assets.py`, which fetches the
fingerprinted `/_csp/` assets the live pages still reference into the new
build, so cached HTML keeps working through the CDN's ten-minute window. It
fetches only what the live pages reference, so the set stays bounded.

### Gates

CI fails on any of these; run them locally before opening a PR.

| Gate | Command |
| :--- | :--- |
| ssg audit, warnings fail | `ssg audit -f ssg.toml -o site --severity warn --fail-on warn` |
| Unit tests, Node 22 and 24 | `npm test` |
| Dependency advisories, documented exceptions only | `make deps` (`scripts/audit_deps.py`) |
| README conforms to the workspace template | `make lint` (`scripts/validate_readme.py`) |
| Browser engine runs the library | `node tests/engine.integration.mjs` |
| Translation table integrity | `scripts/validate_try_i18n.py`, `scripts/validate_pages_i18n.py pages_i18n`, `scripts/validate_pages_i18n.py docs_i18n` |
| Translation keys still match the built pages | `scripts/validate_i18n_keys_live.py` |
| Content integrity (no eaten markup, no double encoding) | `scripts/validate_content_integrity.py` |
| Link integrity | `scripts/validate_links.py site` |
| Search titles at most 65 characters, descriptions 50 to 160, on every indexable page | `scripts/validate_seo_meta.py site` |
| Suite version currency | `scripts/validate_versions.py` |
| Documentation snippets reference the real API | `scripts/validate_snippets.py` (with `pain001` installed) |
| Layout and print integrity, real Chrome | `node scripts/layout_audit.cjs`, `node scripts/print_audit.cjs` |
| Masthead alignment with JavaScript on and off, real Chrome | `node scripts/masthead_audit.cjs` |
| Reading measure, real Chrome: no squashed column, title or paragraph, no sideways scroll, every page at four widths | `node scripts/measure_audit.cjs --all` |
| Dated regulatory claims still match their primary sources (weekly, `dated-claims.yml`) | `python3 scripts/check_dated_claims.py` (`scripts/dated_claims.json`) |
| Colour contrast 7:1 for text in both themes and Display P3 | `python3 scripts/validate_contrast.py` |
| Every page in both themes, WAVE-documented rules plus axe AAA | `CONCURRENCY=2 node scripts/audit_site.mjs` |
| Lighthouse 100 in all four categories: mobile, tablet, desktop, 4K and 8K (a performance-only 99 is measured once more; the second sample counts) | `node scripts/perf_budget.mjs http://127.0.0.1:8899` |
| Accessibility, WCAG 2.2 AAA, in system, light and dark modes on 13 key pages | `node scripts/a11y_modes.mjs` |

The browser gates need `site/` served the way CI serves it, with compression
and CDN-like caching: `node scripts/serve_audit.mjs site 8899`. They also need
`puppeteer-core` and `@axe-core/puppeteer` in `.a11y-tools/` (see the Layout
step in `ci.yml`).

### Editing content

Edit the Markdown in `_posts/`; keep `title`, `description` and `keywords`
unique per page; run the build and the gates; commit the source only. The
built `site/` is not tracked: CI rebuilds it on every push and deploys it
from `main`, so there is nothing to merge by hand.

Translated pages are produced at post-build from tables keyed by exact
fragments of the built English HTML (`scripts/pages_i18n`, `docs_i18n`,
`try_i18n`, `runtime_i18n`, `locale_strings.py`, `corpus_l10n.py`). A change
to an English sentence on a localised page needs the key re-extracted and the
34 tables migrated, or the live-key gate fails.

Photographs are assigned in `scripts/page_photos.json`: one per English
page and homepage section, never repeated, landscape only. Run
`uv run --with pillow python3 scripts/import_photos.py` after changing it;
it crops each photo, holds every band to a per-width byte budget, writes
AVIF and WebP, removes stale files and regenerates the credits in
`THIRD_PARTY_NOTICES.md`. Unsplash and Pexels photos live in separate
folders so REUSE annotates each under its own licence.

### Measurement and privacy

Page views are counted by Cloudflare Web Analytics from a beacon served from
this origin; the demo page carries none. What is counted, where the tag lives
and how to switch it off is in [`METRICS.md`](METRICS.md). The privacy and
trust pages state the same facts publicly.

---

## Security

Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md),
not in a public issue.

The site uses a restrictive Content-Security-Policy, same-origin vendored
runtime assets, non-networked payment-data processing, CodeQL, dependency
review, Dependabot, OpenSSF Scorecard, signed tags, SLSA release attestations,
and a CycloneDX SBOM. The project holds the
[OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/14961).
Every GitHub Action is pinned by commit SHA, and workflow tokens are read-only
except on the job that needs write scope. Node and Python dependencies are
installed from committed lockfiles, ratcheted downward by
`dependency-baseline.json`, and audited in CI.

Payment-file validation lives in the separately fuzzed and tested core
library. The demo's own input handling (CSV splitting and parsing,
delimiter detection, byte decoding and the error-report writer) is fuzzed
here with fast-check property tests and `fuzz/replay_corpus.py` on every push,
alongside browser integration and fixed regression cases. The browser demo
refuses input files larger than 2 MB.

**Framing and edge headers.** The enforcing Content-Security-Policy is
delivered in each page's `<meta http-equiv="Content-Security-Policy">`
element (where browsers ignore `frame-ancestors`), while the Cloudflare zone
owns HTTP response headers at the edge: responses carry a report-only
`Content-Security-Policy-Report-Only` header alongside `X-Frame-Options: DENY`
(which refuses framing), `Strict-Transport-Security`
(`max-age=31536000; includeSubDomains; preload`),
`X-Content-Type-Options: nosniff`,
`Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, and
cross-origin isolation headers (`Cross-Origin-Opener-Policy`,
`Cross-Origin-Resource-Policy`, `X-Permitted-Cross-Domain-Policies`). Always
Use HTTPS is active at the zone, a 301 redirect rule normalises `/index.html`
URLs to directory URLs and `/enterprise/` to `/for-banks/`, static assets
carry a seven-day browser cache TTL, and HTML is served dynamically at the
edge (`cf-cache-status: DYNAMIC`) with a ten-minute origin `max-age`. The
Cloudflare Worker (`wrangler.jsonc`, `html_handling: "auto-trailing-slash"`,
`not_found_handling: "404-page"`) canonicalises directory slashes and serves
the site's 404 page with status 404 on unknown paths. Per-site hosting and
zone checks are recorded in [docs/WEBSITE-RUNBOOK.md](docs/WEBSITE-RUNBOOK.md)
and [docs/cloudflare-audit.md](docs/cloudflare-audit.md). The site holds no
credentials, session state or authenticated actions.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

- [User manual and compliance hub](https://pain001.com/documentation/)
- [Library API reference](https://docs.pain001.com/)
- [Implementation plan](https://github.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN.md)
- [Toolchain, quality, and release policies](docs/POLICIES.md)
- [Developer documentation](DEVELOPMENT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Pain001 ecosystem map](docs/ECOSYSTEM.md)
- [Release process](docs/RELEASES.md)
- [Architecture decision records](docs/adr/)
- [Migration guide](docs/MIGRATION.md)
- [Website runbook](docs/WEBSITE-RUNBOOK.md)
- [Cloudflare audit](docs/cloudflare-audit.md)

---

## Stability guarantees

The website follows SemVer from v0.0.1. During the `0.x` series, a patch
release may change content, design, generated markup, browser storage, and
build tooling, but published URLs are preserved or redirected. A change to
the validator's interpreted input or generated output is treated as breaking
and belongs to the library's own version contract. Deprecated website URLs
remain redirected for at least two patch releases. Tags and release assets
are immutable.

---

## License

Project-authored work is dual-licensed under Apache-2.0 or MIT, at your option.
See `LICENSE-APACHE`, `LICENSE-MIT`, `REUSE.toml`, and
`THIRD_PARTY_NOTICES.md` for vendored components.

Copyright &copy; 2023-2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>.

[00]: https://docs.static-site-generator.com/ssg/ "Static Site Generator (ssg)"
