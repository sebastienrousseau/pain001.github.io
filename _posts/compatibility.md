---
author: "contact@pain001.com (Sebastien Rousseau)"
banner_alt: "A compatibility matrix listing every ISO 20022 message version, input format, and scheme rulebook the Pain001 suite supports."
banner_height: 500
banner_width: 1200
banner: "https://pain001.com/og/pain001-card.jpg"
cdn: "https://pain001.com"
changefreq: "monthly"
charset: utf-8
cname: pain001.com
copyright: "© 2023 - 2026 Sebastien Rousseau. Dual Apache-2.0 / MIT."
date: "2026-07-26T08:00:00+00:00"
description: "What Pain001 supports: every message definition with generate, validate and migrate coverage, input formats, rulebooks, address models and known limits."
download: "https://pypi.org/project/pain001/"
format-detection: telephone=no
hreflang: en
icon: "https://pain001.com/img/pain001.svg"
id: "https://pain001.com/compatibility/"
image_alt: "A question-and-answer session on ISO 20022 payment file generation, covering the questions treasury, operations, engineering, and audit teams actually ask."
image_height: 120
image_width: 120
image: "https://pain001.com/img/pain001.svg"
keywords: "pain001 compatibility, pain.001 versions supported, pain.008 support, input formats, SEPA schemes, MT101 fields, supported message definitions"
language: en-GB
layout: page
locale: en_GB
logo_alt: "Pain001 Logo"
logo_height: 36
logo_width: 36
logo: "https://pain001.com/img/pain001.svg"
menu: active
name: Pain001
permalink: "https://pain001.com/compatibility/"
rating: general
referrer: no-referrer
revisit-after: "7 days"
robots: "index, follow"
short_name: pain001
subtitle: "The exact support surface (message versions, formats, schemes, and the limitations), verified against shipped code, not marketing."
tags: "ISO 20022, pain001, payments, python, banking, CBPR+, SEPA"
theme_color: "#0b0e14"
title: "Compatibility Matrix"
url: "https://pain001.com/compatibility/"
viewport: "width=device-width, initial-scale=1, shrink-to-fit=no"
atom_link: "https://pain001.com/compatibility/rss.xml"
category: Technology
docs: "https://validator.w3.org/feed/docs/rss2.html"
generator: "Static Site Generator (SSG) (version 0.0.77)"
item_description: "What Pain001 supports: every message definition with generate, validate and migrate coverage, input formats, rulebooks, address models and known limits."
item_guid: "https://pain001.com/compatibility/rss.xml"
item_link: "https://pain001.com/compatibility/rss.xml"
item_pub_date: "Sun, 26 Jul 2026 08:00:00 +0000"
item_title: "Compatibility Matrix"
last_build_date: "Sun, 26 Jul 2026 08:00:00 +0000"
managing_editor: "contact@pain001.com (Sebastien Rousseau)"
pub_date: "Sun, 26 Jul 2026 08:00:00 +0000"
ttl: 60
type: website
webmaster: contact@pain001.com
apple_mobile_web_app_orientations: portrait
apple_touch_icon_sizes: 192x192
apple-mobile-web-app-capable: yes
apple-mobile-web-app-status-bar-inset: black
apple-mobile-web-app-status-bar-style: black-translucent
apple-mobile-web-app-title: "Compatibility Matrix"
apple-touch-fullscreen: yes
msapplication-navbutton-color: "rgb(2, 132, 199)"
twitter_card: summary_large_image
twitter_creator: "@wwdseb"
twitter_description: "What Pain001 supports: every message definition with generate, validate and migrate coverage, input formats, rulebooks, address models and known limits."
twitter_image: "https://pain001.com/og/pain001-card.jpg"
twitter_image_alt: "Pain001 Logo"
twitter_site: "@wwdseb"
twitter_title: "Compatibility Matrix"
twitter_url: "https://pain001.com/compatibility/"
author_website: "https://sebastienrousseau.com"
author_twitter: "@wwdseb"
author_location: "London, UK"
thanks: "Thank you for using Pain001 Suite!"
site_last_updated: 2026-11-07
site_standards: "ISO 20022, WCAG 2.2 AAA, SWIFT CBPR+, W3C HTML5, CSS3, RSS, Atom, JSON-LD"
site_components: "Pain001 Core, pain001-mcp, pain001-lsp, loader-mt101, loader-xlsx"
site_software: "Static Site Generator (SSG), Python 3.12, Rust, FastMCP, PyGLS"
eyebrow: "Compatibility"
excerpt: "Pain001's compatibility matrix: every supported message definition with per-capability coverage for generation, validation, and migration; seven input formats and their gates; the scheme rulebooks; structured and hybrid address support; response-side parsers; and the known limitations stated as plainly as the capabilities."
last_reviewed: "2026-11-07"


brand_name: "Pain001"
brand_url: "https://pain001.com/"
og_image: "https://pain001.com/og/pain001-card.jpg"
og_image_width: "1200"
og_image_height: "630"
brand_icon: "/img/pain001.svg"
csp_script_origins: "https://www.google.com/recaptcha/ https://www.gstatic.com/recaptcha/"
csp_frame_origins: "https://www.google.com/recaptcha/ https://recaptcha.google.com/recaptcha/"
csp_connect_origins: "https://cloudflareinsights.com"
form_origin: "https://formspree.io"
storage_prefix: "pain001"
analytics_script: "/js/pain001-analytics.js"
analytics_token: "7e7c74d9aa9046ff8d3bf7c56e5a510d"
events_script: "/js/pain001-events.js"
mcp_name: "pain001-mcp"
mcp_url: "/pain001-mcp/"
lsp_name: "pain001-lsp"
lsp_url: "/pain001-lsp/"
mt101_url: "/pain001-loader-mt101/"
xlsx_url: "/pain001-loader-xlsx/"
repo_url: "https://github.com/sebastienrousseau/pain001"
repo_label: "GitHub"
footer_note: "© 2023–2026 <a href=\"https://sebastienrousseau.com/\" rel=\"external author\">Sebastien Rousseau</a>. Core dual-licensed Apache-2.0 / MIT; companion packages Apache-2.0."
footer_independence: "Pain001 is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
footer_origin: "Made in London."
---

Everything on this page is verified against the shipped code of **pain001 v0.0.98** and its companions, held to the same discipline as the [technical reference](/documentation/). If a cell says no, that is a statement, not an omission.

## 01. Message definitions

| Message definition | Generate | XSD-validate | Migrate to/from | Notes |
| :--- | :--- | :--- | :--- | :--- |
| pain.001.001.03 | Yes | Yes | Yes | SEPA/CGI workhorse; `<BIC>` element naming |
| pain.001.001.04 – .08 | Yes | Yes | Yes | Channel-specific maintenance versions |
| pain.001.001.09 | Yes | Yes | Yes | CBPR+ version; MT101-relay successor; `<BICFI>` |
| pain.001.001.10 – .12 | Yes | Yes | Yes | Post-2019 refinements |
| pain.001.001.13 | Yes | Yes | Yes | Published by ISO 19 Mar 2026. Adds optional `UnqTxIdr` (UETR) and `DbtCdtRptgInd`. Generated and XSD-validated; **no bank channel we track accepts it yet** |
| pain.008.001.02 | Yes | Yes | n/a | The 2009 direct debit version many SEPA channels still take |
| pain.008.001.08 | Yes | Yes | n/a | The 2019 version the EPC 2025 SEPA Direct Debit rulebooks and CBPR+ carry |
| pain.002 (responses) | Test reports only | n/a | n/a | **Parsed** for status and reason extraction; the generator builds reports for testing your own handling, since a real pain.002 comes from the bank |
| camt.053 (statements) | No | n/a | n/a | **Parsed** for reconciliation |

## 02. Input formats

| Format | Support | Gate |
| :--- | :--- | :--- |
| CSV | Built-in | Field-alias normalisation, JSON Schema per record |
| JSON / JSONL | Built-in | Same pipeline |
| SQLite (`.db`/`.sqlite`) | Built-in | Table `pain001` by default |
| Parquet | `pain001[parquet]` extra | PyArrow |
| PGP-encrypted (`.gpg`/`.asc`) | `pain001[gpg]` extra | Decrypted in-process |
| Excel `.xlsx`/`.xlsm` | [`pain001-loader-xlsx`](/pain001-loader-xlsx/) | IBAN safety guard; formulas resolve, macros never execute; `.xls` (legacy BIFF) **not** supported |
| SWIFT MT101 | [`pain001-loader-mt101`](/pain001-loader-mt101/) | Sequence A/B field map published; out-of-scope tags refuse rather than guess |

## 03. Scheme rulebooks

SEPA (`sepa-sct`, `sepa-inst`, `sepa-sdd`, `sepa-b2b`), Swift CBPR+ (`cbpr-cross-border`), generic cross-border (`xborder-ct`), national rails (UK Faster Payments, CHAPS and Bacs; US ACH, RTP and wires; Swiss, German, Swedish, Hong Kong, Singapore, Malaysian, Qatari and UAE rails), purpose-code mandates and cross-record duplicate detection (`anti-duplicate`). `pain001 plugins list` names every rulebook the installed build carries, with its source. Each supports `--explain`, which prints a remediation hint for every violation. These are public rail rules; a profile derived from your own bank's guideline is not shipped.

## 04. Outputs beyond the XML file

| Output | Support | Notes |
| :--- | :--- | :--- |
| Business Application Header envelope | `--envelop-bah` | `head.001.001.03` header with `head.003.001.01` `BizData` |
| XML Digital Signature | `--xml-sign-key`, `pain001 verify-signature` | RSA-SHA256, RSA-PSS and ECDSA (P-256, P-384) XML-DSig; verified against the signer's certificate; `pain001[sign]` extra |
| Faces (JSON projections) | `pain001 face` | UK Open Banking v4.0.1 domestic payment, Berlin Group NextGenPSD2 v1.3.16, ISO 20022 element names; refuses rather than invents a missing required element |
| SFTP delivery | `pain001 upload` | `pain001[upload]` extra; host key trusted explicitly, atomic rename on the server |
| Schematron business rules | `--schematron` | `sepa`, `fednow` and `cbpr` presets, or your own `.sch` file |

## 05. Address models

Structured and hybrid postal address elements are generated today, meeting the [CBPR+ structured-address requirement](/iso20022-roadmap/), whose November 2026 date Swift has deferred. Unstructured `AdrLine` output remains available for channels that still accept it.

## 06. Known limitations

- **No bank connectivity beyond SFTP delivery**: `pain001 upload` delivers a file to an SFTP server you have trusted; EBICS, FileAct and bank portals are your channel (by design, as explained under [scope](/competitors-comparison/)).
- **pain.008 is two versions**: `.001.02` and `.001.08`.
- **MT101 loader excludes** `:23E:`, `:25:`, `:28D:`, `:33B:`, `:36:`, `:21F:`, `:56a:`, `:51A:`, `:77B:`, `:25A:`, because instruction codes and FX routing need human judgement.
- **Streaming semantics**: `--streaming` emits one independently valid file per chunk with recomputed totals, not a single monolithic document.
- **Python 3.11 or later**: CI tests 3.11 through 3.14.
- **The browser demo** implements the fail-fast layer plus the official XSD gate for v09; the full JSON-Schema/rulebook pipeline is CLI-side.

Corrections are welcome. This page follows the [corrections policy](/governance/#corrections-and-editorial-policy).
