---
author: "contact@pain001.com (Sebastien Rousseau)"
banner_alt: "A payment batch moving through origination, validation, bank submission, acknowledgement, and statement reconciliation: the lifecycle Pain001 instruments end to end."
banner_height: 500
banner_width: 1200
banner: "https://pain001.com/og/pain001-card.jpg"
cdn: "https://pain001.com"
changefreq: weekly
charset: utf-8
cname: pain001.com
copyright: "© 2023 - 2026 Sebastien Rousseau. Dual Apache-2.0 / MIT."
date: "2026-07-26T08:00:00+00:00"
description: "From ERP export to pain.002 acknowledgement to camt.053 reconciliation: batch, streaming and API payment pipelines built around validation gates."
download: "https://pypi.org/project/pain001/"
format-detection: telephone=no
hreflang: en
icon: "https://pain001.com/img/pain001.svg"
id: "https://pain001.com/payments/"
image_alt: "A payment batch moving through origination, validation, bank submission, acknowledgement, and statement reconciliation: the lifecycle Pain001 instruments end to end."
image_height: 120
image_width: 120
image: "https://pain001.com/img/pain001.svg"
keywords: "payment initiation pipeline, pain.002 status report, camt.053 reconciliation, payment batch processing, payment file automation, rejection handling"
language: en-GB
layout: page
locale: en_GB
logo_alt: "Pain001 Logo"
logo_height: 36
logo_width: 36
logo: "https://pain001.com/img/pain001.svg"
menu: active
name: Pain001
permalink: "https://pain001.com/payments/"
rating: general
referrer: no-referrer
revisit-after: "7 days"
robots: "index, follow"
short_name: pain001
subtitle: "From ERP export to pain.002 acknowledgement to camt.053 reconciliation: the full lifecycle, with validation gates at every step."
tags: "ISO 20022, pain001, payments, python, banking, CBPR+, SEPA"
theme_color: "#0b0e14"
title: "Payment Initiation End to End with Pain001"
url: "https://pain001.com/payments/"
viewport: "width=device-width, initial-scale=1, shrink-to-fit=no"
atom_link: "https://pain001.com/payments/rss.xml"
category: Technology
docs: "https://validator.w3.org/feed/docs/rss2.html"
generator: "Static Site Generator (SSG) (version 0.0.77)"
item_description: "From ERP export to pain.002 acknowledgement to camt.053 reconciliation: batch, streaming and API payment pipelines built around validation gates."
item_guid: "https://pain001.com/payments/rss.xml"
item_link: "https://pain001.com/payments/rss.xml"
item_pub_date: "Sun, 26 Jul 2026 08:00:00 +0000"
item_title: "Payment Initiation End to End with Pain001"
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
apple-mobile-web-app-title: "Payment Initiation End to End with Pain001"
apple-touch-fullscreen: yes
msapplication-navbutton-color: "rgb(2, 132, 199)"
twitter_card: summary_large_image
twitter_creator: "@wwdseb"
twitter_description: "From ERP export to pain.002 acknowledgement to camt.053 reconciliation: batch, streaming and API payment pipelines built around validation gates."
twitter_image: "https://pain001.com/og/pain001-card.jpg"
twitter_image_alt: "Pain001 Logo"
twitter_site: "@wwdseb"
twitter_title: "Payment Initiation End to End with Pain001"
twitter_url: "https://pain001.com/payments/"
author_website: "https://sebastienrousseau.com"
author_twitter: "@wwdseb"
author_location: "London, UK"
thanks: "Thank you for using Pain001 Suite!"
site_last_updated: 2026-07-26
site_standards: "ISO 20022, WCAG 2.2 AAA, SWIFT CBPR+, W3C HTML5, CSS3, RSS, Atom, JSON-LD"
site_components: "Pain001 Core, pain001-mcp, pain001-lsp, loader-mt101, loader-xlsx"
site_software: "Static Site Generator (SSG), Python 3.12, Rust, FastMCP, PyGLS"
eyebrow: "Guide"
excerpt: "Where Pain001 sits in a corporate payment flow: originate from the systems you have, generate validated pain.001, submit over your bank channel, parse the pain.002 response, reconcile against camt.053. Batch, streaming, REST, and agent-assisted patterns, plus the four rejection classes your pipeline should make impossible."
last_reviewed: "2026-07-26"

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

Where Pain001 sits in a corporate payment flow, and how to design the pipeline around it, from ERP export to bank acknowledgement to statement reconciliation.

---

## 01. The lifecycle of one payment batch

1. **Origination.** Accounts payable, payroll, or treasury produces a batch (usually an ERP export, a spreadsheet, or rows in a database).
2. **Generation.** Pain001 ingests the batch (CSV, Excel, SQLite, JSON, JSONL, Parquet, or MT101), normalises fields, validates every record, and renders `pain.001` XML that passes the official XSD.
3. **Submission.** The file goes to the bank over your existing channel: host-to-host SFTP, EBICS, SWIFT FileAct, or a bank portal. For host-to-host SFTP, `pain001 upload` delivers the file atomically to a server whose host key you have trusted; for every other channel, Pain001 stops at the file. The channel itself, its credentials and its contract remain your bank relationship.
4. **Acknowledgement.** The bank answers with `pain.002` status reports (decoded code-by-code in the [reason-code reference](/pain002-reason-codes/)), which mark the file as accepted, partially accepted, or rejected with reason codes. Pain001's built-in **pain.002 parser** turns those into structured data your systems can route.
5. **Reconciliation.** End-of-day `camt.053` statements confirm what actually settled. Pain001 parses those too, closing the loop from instruction to statement.

Initiate, acknowledge, reconcile. One toolchain covers all three message legs.

## 02. Batch, streaming, or API

- **Scheduled batch**: the classic AP run. Cron or CI invokes the CLI, `--dry-run` first, then generation; exit codes gate the pipeline.
- **Large-volume streaming**: `--streaming --chunk-size N` processes memory-bounded chunks, each emitted as an independently valid XML file with recomputed `NbOfTxs`/`CtrlSum`. Payroll-scale batches run in constant memory.
- **Service integration**: `pain001 serve` exposes the same pipeline as REST: synchronous `POST /api/v1/generate` for interactive flows, `POST /api/v1/generate/async` with job polling for heavy ones, Prometheus metrics for your observability stack.
- **Agent-assisted operations**: the [MCP server](/pain001-mcp/) lets an AI assistant run pre-flight checks, explain scheme failures, or convert legacy files, locally.

## 03. Designing for rejection so it never happens

Build the four bank-side rejection classes into your pipeline as pre-submission gates:

| Rejection class | Pain001 gate |
| :--- | :--- |
| Schema violation (wrong element/version/namespace) | XSD validation against the official schema, before write |
| Invalid identifiers (IBAN checksum, malformed BIC) | ISO 13616 mod-97 and ISO 9362 structure checks per record |
| Control-total mismatch | `NbOfTxs` / `CtrlSum` recomputed from validated records |
| Scheme-rule breach (SEPA field rules, currency, charge bearer) | `--scheme` with the rail's rulebook (`sepa-sct`, `uk-chaps`, `us-ach` and the rest; `pain001 plugins list` names them) and `--explain` |

A file that passes all four gates can still be rejected for business reasons, such as insufficient funds, sanctions screening, or a closed account. Those belong to the bank. Format-class rejections belong to you, and they are the ones this pipeline eliminates.

## 04. Which version should you generate?

Your bank's channel documentation decides, but the pattern in 2026 is this: `pain.001.001.03` remains the SEPA and CGI workhorse; **`pain.001.001.09`** is the CBPR+ version and the MT101-relay successor, making it the default for anything cross-border; later versions add structured-data refinements banks adopt gradually. Pain001 generates every version from `pain.001.001.03` to `pain.001.001.13` and migrates records between them (`migrate_records`, `VersionMapper`), so a version switch is a parameter change, not a project. See the [version reference pages](/pain.001.001.09/) for element-level detail.
