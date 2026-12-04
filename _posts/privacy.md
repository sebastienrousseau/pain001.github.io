---
author: "contact@pain001.com (Sebastien Rousseau)"
banner_alt: "A privacy statement page for pain001.com, a static site that counts page views and a few anonymous events without identifying anyone, documenting software that processes everything locally."
banner_height: 500
banner_width: 1200
banner: "https://pain001.com/og/pain001-card.jpg"
cdn: "https://pain001.com"
changefreq: weekly
charset: utf-8
cname: pain001.com
copyright: "© 2023 - 2026 Sebastien Rousseau. Dual Apache-2.0 / MIT."
date: "2026-07-26T08:00:00+00:00"
description: "This site sets no cookies and identifies nobody. Page views and a few events are counted anonymously; the contact form uses Formspree and reCAPTCHA."
download: "https://pypi.org/project/pain001/"
format-detection: telephone=no
hreflang: en
icon: "https://pain001.com/img/pain001.svg"
id: "https://pain001.com/privacy/"
image_alt: "A privacy statement page for pain001.com, a static site that counts page views and a few anonymous events without identifying anyone, documenting software that processes everything locally."
image_height: 120
image_width: 120
image: "https://pain001.com/img/pain001.svg"
keywords: "pain001 privacy policy, no tracking, local processing, payment data privacy"
language: en-GB
layout: page
locale: en_GB
logo_alt: "Pain001 Logo"
logo_height: 36
logo_width: 36
logo: "https://pain001.com/img/pain001.svg"
menu: active
name: Pain001
permalink: "https://pain001.com/privacy/"
rating: general
referrer: no-referrer
revisit-after: "7 days"
robots: "index, follow"
short_name: pain001
subtitle: "This site sets no cookies and tracks nobody. Your theme choice stays in your browser, your payment data stays on your machines, and page views are counted without identifying you."
tags: "ISO 20022, pain001, payments, python, banking, CBPR+, SEPA"
theme_color: "#0b0e14"
title: "Privacy: Counted, Never Identified"
url: "https://pain001.com/privacy/"
viewport: "width=device-width, initial-scale=1, shrink-to-fit=no"
atom_link: "https://pain001.com/privacy/rss.xml"
category: Technology
docs: "https://validator.w3.org/feed/docs/rss2.html"
generator: "Static Site Generator (SSG) (version 0.0.77)"
item_description: "This site sets no cookies and identifies nobody. Page views and a few events are counted anonymously; the contact form uses Formspree and reCAPTCHA."
item_guid: "https://pain001.com/privacy/rss.xml"
item_link: "https://pain001.com/privacy/rss.xml"
item_pub_date: "Sun, 26 Jul 2026 08:00:00 +0000"
item_title: "Privacy: Counted, Never Identified"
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
apple-mobile-web-app-title: "Privacy: Counted, Never Identified"
apple-touch-fullscreen: yes
msapplication-navbutton-color: "rgb(2, 132, 199)"
twitter_card: summary_large_image
twitter_creator: "@wwdseb"
twitter_description: "This site sets no cookies and identifies nobody. Page views and a few events are counted anonymously; the contact form uses Formspree and reCAPTCHA."
twitter_image: "https://pain001.com/og/pain001-card.jpg"
twitter_image_alt: "Pain001 Logo"
twitter_site: "@wwdseb"
twitter_title: "Privacy: Counted, Never Identified"
twitter_url: "https://pain001.com/privacy/"
author_website: "https://sebastienrousseau.com"
author_twitter: "@wwdseb"
author_location: "London, UK"
thanks: "Thank you for using Pain001 Suite!"
site_last_updated: 2026-07-26
site_standards: "ISO 20022, WCAG 2.2 AAA, SWIFT CBPR+, W3C HTML5, CSS3, RSS, Atom, JSON-LD"
site_components: "Pain001 Core, pain001-mcp, pain001-lsp, loader-mt101, loader-xlsx"
site_software: "Static Site Generator (SSG), Python 3.12, Rust, FastMCP, PyGLS"
eyebrow: "Legal"
excerpt: "The privacy position of pain001.com and the Pain001 software, in full: the website sets no cookies and counts page views and a few anonymous events without identifiers; the contact form is delivered by Formspree and checked by Google reCAPTCHA; GitHub Pages serves the static files; the software processes every payment record locally with no telemetry, no SaaS callback, and no data transmission of any kind."
last_reviewed: "2026-12-04"

---

The short version: this site counts page views and a few anonymous events, identifies nobody, and the software processes everything locally. If you use the contact form, what you write goes to Formspree, and Google reCAPTCHA checks it is not spam.

## This website

- **Page views are counted, nobody is identified.** Every page, including the [browser demo](/try/), loads [Cloudflare Web Analytics](https://www.cloudflare.com/web-analytics/), a cookieless beacon operated by Cloudflare, Inc., which already fronts this domain, under [Cloudflare's privacy policy](https://www.cloudflare.com/privacypolicy/). It records the page path, the referring site, your country, your browser family and Core Web Vitals timings; it sets no cookie, stores no IP address, builds no fingerprint and assigns no identifier, so two visits by the same person cannot be joined. The beacon script itself is served from this origin (a vendored copy, so no third-party code is fetched); its one request goes to Cloudflare.
- **A few events are counted, also without identifying anyone.** Clicking the main buttons, starting the demo, running its schema check, copying or downloading its XML, copying the install command, following a link to GitHub or PyPI, downloading the evidence pack and opening the bank-profile guide each send one short message to this site's own address: the event's name, the page path and at most a short label. A Cloudflare Worker writes it to Workers Analytics Engine, where it is kept for 3 months. It carries no cookie, no identifier and nothing you type or load into the demo; no IP address is stored and no payment data is ever involved. If your browser sends Do Not Track or Global Privacy Control, no event is sent. Nothing is counted on a local copy of the site.
- **Security policy reports.** The site's Content Security Policy asks your browser to report any page element that breaks it to this site's own address. Such a report is kept only as the rule that was broken, the page path, the origin of the blocked item (for example `https://example.com`, never a full address) and your country, in the same Workers Analytics Engine store for 3 months. No IP address, cookie or identifier is stored, and reports sent with Do Not Track or Global Privacy Control are discarded unread.
- **The contact form.** The form on the [contact page](/contact/) sends your name, email address, chosen subject and message to [Formspree](https://formspree.io/legal/privacy-policy/), which delivers them to the maintainer by email. They are used only to reply to you. To keep spam out, the form uses Google reCAPTCHA. Its script loads from Google only once you start filling in the form, on that page only; Google then receives your IP address, browser details and how you interact with the check, and may set its own cookies, under [Google's privacy policy](https://policies.google.com/privacy) and [terms](https://policies.google.com/terms). If you would rather not, email [contact@pain001.com](mailto:contact@pain001.com) instead.
- **No tracking pixels, no advertising or session-replay scripts.** This site sets no cookie of its own. The only state it stores in your browser is your light/dark theme choice, kept in `localStorage` and never transmitted; Google's reCAPTCHA cookies, set only if you start filling in the contact form, are the one exception.
- **Hosting.** The site is served as static files by GitHub Pages, which may log standard request metadata (IP address, user agent) under [GitHub's privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement).
- **Assets.** Every asset (logo, fonts, styles, scripts, the demo's WebAssembly runtime and schemas) is served from this origin. Apart from the beacon's one request to Cloudflare and, on the contact page once you start filling in the form, Google reCAPTCHA, the site makes **no third-party requests at all**; the event counts go to this site's own address, and a sent message goes to Formspree.

## The Pain001 software

- Every component, whether CLI, library, REST API, MCP server, or LSP server, runs **entirely on your infrastructure**. There is no telemetry, no phone-home, no SaaS dependency.
- Payment data you process with Pain001 is read from your files and written to your output directory. It is never transmitted anywhere by the software.

Questions? [Contact us](/contact/).
