<!-- SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Fuzzing and Regression Corpus Replay

Per `AGENTS.md` section 6.1 and `C6.L3`, untrusted input parsers and post-build
HTML/metadata validators in this repository are covered by two layers:

1. **Property-based fuzzing (`fast-check`)**: `tests/try-demo.property.test.js`
   exercises the browser demo's CSV splitter, delimiter detector, UTF-8/BOM
   byte decoder, and error-report formatter against randomised inputs on every
   push (`npm test` and `make fuzz`).
2. **Committed seed and regression corpus (`fuzz/corpus/*.json`)**:
   `fuzz/replay_corpus.py` replays fixed-bug regression inputs (entity-encoded
   titles, duplicate `hreflang` links, malformed or truncated `<head>` tags,
   oversized titles, tag-page boilerplate descriptions, and legacy copyright
   footers) against `scripts/validate_seo_meta.py`,
   `scripts/author_copyright.py`, and `scripts/tag_descriptions.py` on every
   `make check` and CI push, without requiring an external fuzzing engine.

Run both locally with:

```shell
make fuzz
```
