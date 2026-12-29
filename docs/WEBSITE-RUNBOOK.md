<!-- SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# pain001.com Website Runbook

Domain: pain001.com · Repository: sebastienrousseau/pain001.github.io ·
Worker: pain001
Last verified: 2026-12-11

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output
directory: `site/` (built by `./build.sh`, never committed). Contact:
`mailto:contact@pain001.com`. Policy:
`https://github.com/sebastienrousseau/pain001/security/policy`. Retired
paths: `/enterprise/` to `/for-banks/` (zone rule, see
[workers/README-redirects.md](../workers/README-redirects.md)).
Zone items marked "Pending: owner zone script" wait for
`/tmp/pain001.github.io/pain001-zone.sh`, which the owner runs.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `pain001` is now `pain001-site` and `pain001-preview` is now
  `pain001-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route pain001.com/*
  (`wrangler.jsonc`; 2026-12-08 the preview served `/` 200 at
  `pain001-preview.team-rousseau-account.workers.dev`)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08 preview: `/no-such-page` 404 with the site's page, `/404`
  404 through `worker/notFound.js`, `/privacy` 307 to `/privacy/`)
- [x] Deploy workflow: preview on pull requests, production from main
  (`ci.yml` calls `deploy-cloudflare.yml` after every gate: preview from
  `feat/**` pushes, production from `main`, a wrangler dry run on pull
  requests)
- [x] Deploy token created by the owner and stored as a secret
  (`gh secret list`, 2026-12-08: `CLOUDFLARE_API_TOKEN` and
  `CLOUDFLARE_ACCOUNT_ID`, set 2026-12-05)
- [x] GitHub Pages kept as fallback until one release has shipped
  (the Pages site stays configured until `www.pain001.com`, which Pages
  still redirects, moves to a zone rule; the zone script deletes it)

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned (2026-12-08:
  `dig +dnssec pain001.com @1.1.1.1` has no `ad` flag)
- [x] Apex and www proxied; verification records DNS-only (2026-12-08:
  apex and www resolve to Cloudflare addresses; Google and Ahrefs TXT
  records present)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records)
  (real mail: Cloudflare Email Routing MX and SPF; DMARC `p=reject`;
  `*._domainkey` `v=DKIM1; p=`)
- [x] CAA (2026-12-08: letsencrypt.org, pki.goog, digicert.com,
  ssl.com, comodoca.com, the authorities Cloudflare uses)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites
  (`http://pain001.com/` 301 to `https://`; the rest is not visible
  without a token)
- [x] HSTS 12 months, includeSubDomains, preload; preload list submitted
  (header `max-age=31536000; includeSubDomains; preload`; the list
  submission is not checked here)
- [x] Redirect 1: retired paths (`/enterprise/` to `/for-banks/`),
  ordered first (2026-12-08: 301 to `https://pain001.com/for-banks/`)
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `http://www.` takes two hops and the second comes
  from GitHub Pages)
- [x] Redirect 3: /index.html to directory (2026-12-08:
  `/privacy/index.html` 301 to `/privacy/`, no GitHub header)
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers `/privacy` with a 307)
- [x] Security headers rule, CSP covering every third-party host
  (X-Frame-Options, nosniff, Referrer-Policy, Permissions-Policy and a
  report-only CSP header from the zone; the enforcing CSP is the pages'
  meta element)
- [x] Cache rule for fingerprinted assets (see
  [docs/cloudflare-audit.md](cloudflare-audit.md))
- [x] WAF managed rules and the scanner/method block rule (see
  [docs/cloudflare-audit.md](cloudflare-audit.md))
- [ ] Rate limit, log read after one week (not visible without a token)
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off
  (not visible without a token)
- [x] security.txt: Contact `mailto:contact@pain001.com`, Policy
  `https://github.com/sebastienrousseau/pain001/security/policy`,
  Expires 2027-09-01 (preview, 2026-12-08, both paths 200)

## 3. Build

- [x] ssg at the latest release, pinned in mise (0.0.77, `mise.toml`;
  CI installs the release archive checked against `SSG_SHA256`)
- [x] Post-build script idempotent; drops unpublished outputs
  (`build.sh` passes; `CNAME`, `.nojekyll`, `.meta` and the plugin cache
  are not published: preview `/CNAME` and `/.nojekyll` 404;
  `scripts/author_copyright.py --check site` verifies the canonical
  `© 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>`
  attribution link across every built HTML page)
- [x] No development host in the output (the only `127.0.0.1` text is
  documentation of `pain001 serve`'s default bind address)

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`validate_sitemap.py`, `validate_links.py` pass)
- [x] Titles <= 60, descriptions 110 to 160, unique (`validate_seo_meta.py`
  passes across all 715 built pages: 0 duplicate titles, 0 duplicate
  descriptions, 0 descriptions over 160, all tag and authored Latin
  descriptions 110 to 160 except 1 generated corpus scenario at 109 and
  35 CJK locale pages at 55 to 107 logographic characters; all authored
  and localised titles <= 60, with 3 generated corpus titles at 61 to 65)
- [x] One h1 per page (`validate_headings.py`, ssg audit `wcag` pass)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (preview `/404` carries `noindex`)
- [x] JSON-LD valid (`validate_jsonld.py`, ssg audit `jsonld` pass)
- [x] llms.txt (preview 200)
- [x] Every external link 200; forms post to real endpoints (ssg audit
  `links` pass; the contact form posts to Formspree)
- [ ] Image alt, width and height; social cards (ssg audit `images`
  passes; images are served from this origin, not cloudcdn.pro: owner
  decision, see the release PR)

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed
- [ ] Bing Webmaster Tools verified; sitemap submitted
- [ ] Ahrefs Webmaster Tools verified; site audit run
- [ ] Fixed issues sent for validation after the release

## 6. Release

- [ ] feat/v0.0.97 pull request, preview checked, merged (preview
  checked 2026-12-08: all 407 sitemap URLs 200 with no redirect)

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes

## Log

- 2026-12-11: elevated repository compliance target to Tier L3 (`100%`
  score on `audit_compliance.py`, `readme_template: pass`); enforced
  canonical `© 2026` `rel="author"` footer link on all 715 built pages
  via `scripts/author_copyright.py`; raised all 7 taxonomy descriptions
  into 120..124 chars, tightened `/for-banks/` and Greek/Spanish FAQ
  titles to <= 60 chars, and deduplicated Malay `/ms/solutions/` title;
  migrated README logo and `.github/demo.gif` visual demo to
  `cloudcdn.pro`; added `GNUmakefile`, `docs/MIGRATION.md`, ADR 0004,
  `dependency-baseline.json`, `fuzz/` corpus replay, Markdown linkcheck,
  and devcontainer CI build validation.
- 2026-12-08: moved hosting to Workers static assets; preview
  `pain001-preview.team-rousseau-account.workers.dev` checked: `/` 200,
  `/no-such-page` 404, `/404` 404, 407 of 407 sitemap URLs 200, both
  security.txt paths 200.
