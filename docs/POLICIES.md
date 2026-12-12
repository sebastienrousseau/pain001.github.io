<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Toolchain, quality, and release policies

## Minimum toolchain floor

| Toolchain | Supported floor | Enforced by |
| :--- | :--- | :--- |
| Node.js | 24+ (22 LTS and 24 tested in CI) | `node-matrix` job in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) and `engines` in [`package.json`](../package.json) |
| Python | 3.12+ | `repository-quality` job in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml); generators, post-build passes, and 100% line and branch coverage tests |
| Static Site Generator (`ssg`) | 0.0.77 (latest release) | `SSG_VERSION` and `SSG_SHA256` in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) and [`mise.toml`](../mise.toml) |
| Chrome / Chromium | Current stable | Layout, print, measure, axe AAA, WAVE, and Lighthouse browser gates |

The minimum toolchain floor may rise only in a documented release when an
upstream end-of-life milestone, a security advisory, a parser correctness fix,
or a required generator capability demands it. Every floor increase is recorded
in [`CHANGELOG.md`](../CHANGELOG.md) and [`docs/MIGRATION.md`](MIGRATION.md).
No operating-system distribution LTS package compatibility is claimed beyond
these explicit floors.

## Accessibility and Lighthouse floor

- **WCAG 2.2 AAA everywhere**: every built page must pass `ssg audit` at `warn`
  severity, WAVE error and alert rules, and full `axe` AAA checks in system,
  light, and dark modes, with 7:1 text contrast and 3:1 non-text contrast across
  sRGB and Display P3 (`scripts/validate_contrast.py`, `scripts/audit_site.mjs`,
  `scripts/a11y_modes.mjs`).
- **Lighthouse 100 / 100 / 100 / 100**: every audited route in
  [`scripts/perf_budget.mjs`](../scripts/perf_budget.mjs) must score **100** in
  performance, accessibility, best practices, and SEO across all five profiles
  (mobile, tablet, desktop, 4K, and 8K) while staying within its route transfer
  byte budget. Thresholds are never lowered to absorb a regression.
- **Test coverage and complexity**: shipped JavaScript (`static/js/`,
  `_layouts/*.js`, `static/sw.js`, `worker/*.js`) and Python scripts
  (`scripts/*.py`) are held to a **100% line and branch coverage floor**, and
  Python functions are held to cyclomatic 10, cognitive 15, Halstead difficulty
  30, and 60 lines against the downward-only ratchet in
  [`complexity-baseline.json`](../complexity-baseline.json).

## Release and security policy

- **Lockstep suite versioning**: `pain001.com` advances one `0.0.1` patch step
  at a time on a `feat/v<next-version>` branch in lockstep with the
  [Pain001 ecosystem](ECOSYSTEM.md). Historical tags and published release
  assets are immutable.
- **Signed provenance**: every commit carries an SSH signature and a Developer
  Certificate of Origin `Signed-off-by:` trailer (`git commit -S -s`). Every
  release is cut from a signed annotated tag (`pain001.com v<VERSION>`), titled
  `pain001.com <VERSION>`, and ships a reproducible site archive, CycloneDX
  SBOM, SHA-256 checksums, and GitHub SLSA provenance attestations.
- **Zero open alerts or issues**: releases are blocked while any Dependabot
  alert, code-scanning alert, secret-scanning alert, or repository issue is
  open. Third-party lockfile counts are ratcheted downward by
  [`dependency-baseline.json`](../dependency-baseline.json).
- **Private disclosure**: report security vulnerabilities privately under
  [`SECURITY.md`](../SECURITY.md). See [`CONTRIBUTING.md`](../CONTRIBUTING.md),
  [`GOVERNANCE.md`](../GOVERNANCE.md), and
  [`WEBSITE-RUNBOOK.md`](WEBSITE-RUNBOOK.md) for contributor and operational
  procedures.
