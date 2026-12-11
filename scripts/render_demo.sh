#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
set -euo pipefail

# Render .github/demo.gif deterministically from the committed light and dark
# homepage captures (AGENTS.md section 7.1.1).

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LIGHT="${ROOT}/static/img/readme/pain001-home-light.webp"
DARK="${ROOT}/static/img/readme/pain001-home-dark.webp"
OUT="${ROOT}/.github/demo.gif"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

ffmpeg -loglevel error -y -i "$LIGHT" -vf "scale=960:-1:flags=lanczos" "${TMP_DIR}/frame0.png"
ffmpeg -loglevel error -y -i "$DARK" -vf "scale=960:-1:flags=lanczos" "${TMP_DIR}/frame1.png"

# Two-second hold per theme (0.5 fps) with a shared 256-colour palette.
ffmpeg -loglevel error -y -framerate 0.5 -i "${TMP_DIR}/frame%d.png" \
  -vf "palettegen=stats_mode=full" "${TMP_DIR}/palette.png"

ffmpeg -loglevel error -y -framerate 0.5 -i "${TMP_DIR}/frame%d.png" -i "${TMP_DIR}/palette.png" \
  -lavfi "paletteuse=dither=sierra2_4a" -loop 0 "$OUT"

echo "[demo] rendered ${OUT} ($(wc -c < "$OUT" | tr -d ' ') bytes)"
