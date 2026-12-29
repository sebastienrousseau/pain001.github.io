<!-- SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# ADR 0004: Cloudflare Workers static assets and deterministic ssg pipeline

- Status: accepted
- Date: 2026-12-08

## Context

`pain001.com` was originally served from GitHub Pages. GitHub Pages offered
limited control over 404 status handling on extensionless paths, required
repository-level Pages origin routing rather than explicit preview and
production Worker environments, and could not run an isolated preview origin
per `feat/v*` release branch alongside production.

At the same time, compiling `ssg` from crates.io on every CI run added
multi-minute Rust compilation latency and depended on crates.io availability
during site deploys.

## Decision

1. Serve `pain001.com` from Cloudflare Workers static assets (`wrangler.jsonc`),
   with two environments:
   - Default preview Worker `pain001-site-preview` on `workers.dev`, deployed
     automatically from gated `feat/**` branch runs.
   - Production Worker `pain001-site` under `env.production`, bound to
     `pain001.com/*` and deployed only from gated `main` runs.
2. Set `assets.not_found_handling` to `"404-page"` and `assets.html_handling`
   to `"auto-trailing-slash"`, backed by `worker/notFound.js` so `/404` and
   unknown paths return HTTP 404 with the site's 404 page rather than a soft
   200.
3. Install `ssg` in CI from its published `x86_64-unknown-linux-musl` static
   binary archive, verified against `SSG_SHA256` before extraction, and keep
   `mise.toml`, `README.md`, and `.devcontainer/devcontainer.json` pinned to
   the exact same `SSG_VERSION`.
4. Never commit the generated `site/` tree; build and audit once in
   `build-and-audit`, prune generator-only sidecars (`.meta`,
   `.ssg-plugin-cache.json`), and pass the exact verified artifact to
   `deploy-cloudflare.yml`.

## Consequences

- Every preview and production deploy serves the exact bytes that passed
  `ssg audit`, 100% Python/JavaScript test coverage, link checking, SEO
  metadata checks, WCAG 2.2 AAA axe/WAVE scans, and five-profile Lighthouse
  100% budgets.
- `CNAME` and `.nojekyll` are removed during `build.sh` so GitHub Pages
  artefacts are never published as static files on the Worker origin.
- Release builds (`release.yml`) remain reproducible via `SOURCE_DATE_EPOCH`,
  verified by building twice from clean trees and comparing `SHA256SUMS`
  before signing SLSA provenance and CycloneDX SBOM attestations.
