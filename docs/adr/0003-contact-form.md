# ADR 0003: A contact form on /contact/

- Status: accepted
- Date: 2026-12-04
- Amends: decision D0 of 10 November 2026 (open source only), for a contact form and nothing else

## Context

On 10 November 2026 the site became open source only (D0): no paid support, services, briefings or
enquiries. The enterprise page and its Formspree enquiry form were retired (commit b92ac0c3), and
`scripts/validate_no_commercial.py` failed the build on any mention of Formspree.

That left `/contact/` with links and an email address but no form. ssg's Quality Gate checks that a
contact page carries a form with an action (pillar 8, "Forms & Link Integrity"), so ssg 0.0.77 scored
the site 9/10, and visitors without a GitHub account or a mail client at hand had no direct route.

## Decision

The maintainer's instruction of 4 December 2026: "fix ssg to be 10/10. For the form use the same one as
sebastienrousseau.com".

- `/contact/` carries one form, built like sebastienrousseau.com's: the same field names (`name`,
  `email`, `subject`, `message`) and the same Google reCAPTCHA v2 site key, posting to pain001.com's own
  Formspree form, `https://formspree.io/f/meqwylbe` (named "pain001.com", delivering to the same inbox).
  sebastienrousseau.com's form, `f/mjvqpwyo`, is not used because it redirects to
  sebastienrousseau.com/thanks after a submission. A hidden `_subject` of "pain001.com contact" also
  marks the messages in the shared inbox.
- The subject options fit an open-source project: a question about the project, an integration
  question, feedback, press or speaking, something else. There is no paid or commercial option, and
  the form asks people to report vulnerabilities through private reporting or `security.txt` instead.
- reCAPTCHA's script is loaded only when the visitor first focuses or presses inside the form
  (`static/js/contact-form.js`), as on sebastienrousseau.com.
- Everything else in D0 stands: no paid support, services or briefings copy, no "Book a briefing", and
  no `/enterprise/` or `/thanks/` pages.

## Consequences

- `scripts/validate_no_commercial.py` no longer rejects the word Formspree. It rejects any `<form>`
  element or Formspree endpoint other than this form on `contact/index.html`.
- The one site-wide Content-Security-Policy adds `form-action https://formspree.io`, the reCAPTCHA
  script paths (`https://www.google.com/recaptcha/`, `https://www.gstatic.com/recaptcha/`) and its
  frame paths (`https://www.google.com/recaptcha/`, `https://recaptcha.google.com/recaptcha/`). The
  policy stays one for every page so ssg's CSP-DRIFT check passes; only `/contact/` loads anything
  from them.
- Two new processors: Formspree receives what a visitor submits, and Google receives the reCAPTCHA
  check and may set its cookies, on the contact page only, after the visitor starts filling in the
  form. The privacy page, `docs/ARCHITECTURE.md` and the assurance case say so.
- Outside the repository, all set on 4 December 2026: the reCAPTCHA key lists pain001.com among its
  domains; the Formspree form `meqwylbe` has no domain restriction and verifies reCAPTCHA with that
  key's secret ("Custom reCAPTCHA"); and the Cloudflare "Security Headers" transform rule's
  `Content-Security-Policy-Report-Only` allows `form-action 'self' https://formspree.io`, so a
  submission is not reported as a violation.
- On 5 December 2026, at the maintainer's request, the Formspree form `meqwylbe` was set to redirect
  to the home page, `https://pain001.com/`, after a successful submission, instead of showing
  Formspree's own confirmation page. The redirect lands on the site's own origin, which the policy's
  `form-action 'self'` already covers.
