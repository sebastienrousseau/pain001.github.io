#!/usr/bin/env node
// SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
// SPDX-License-Identifier: Apache-2.0 OR MIT
/*
 * Axe on phone widths, where the other axe gates do not look.
 *
 * a11y_modes.mjs and audit_site.mjs run at 1280px and wider. At 390px the
 * comparison page's matrix and section menu scrolled sideways, and axe
 * could not check the contrast of the items half off screen: it reports
 * them as "incomplete" because they are partly obscured, not as
 * violations, so a violations-only gate passes them. This one fails on
 * violations and on that incomplete reason: an item partly covered by,
 * or partly covering, something else.
 *
 * Not yet a CI step: the generated content tables (compatibility, the
 * message specifications, documentation at 320px) scroll sideways inside
 * ssg's table wrapper and still report partly obscured cells here, as
 * does the home page's hero card at 320px. Run it by hand, or with
 * PAGES=/competitors-comparison/ for the comparison layout alone.
 */
import { createRequire } from "node:module";
import { existsSync } from "node:fs";

const root = new URL("../.a11y-tools/", import.meta.url).pathname;
const require = createRequire(root + "resolve.cjs");
const puppeteer = require("puppeteer-core");
const { AxePuppeteer } = require("@axe-core/puppeteer");

const executablePath = [
  process.env.CHROME_PATH,
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
].filter(Boolean).find(existsSync);
if (!executablePath) throw new Error("Chrome not found; set CHROME_PATH");

const origin = process.env.SITE_ORIGIN || "http://127.0.0.1:8899";
const pages = (process.env.PAGES || [
  "/", "/try/", "/competitors-comparison/", "/for-banks/", "/documentation/",
  "/compatibility/", "/message-spec-pain.001.001.13/", "/fr/",
].join(",")).split(",");
const widths = [320, 390, 414];
const TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "wcag2aaa"];
const OBSCURED = new Set(["bgOverlap", "elmPartiallyObscured", "elmPartiallyObscuring"]);

// The findings in one axe result that this gate fails on.
function findings(result) {
  const out = [];
  for (const v of result.violations) {
    for (const n of v.nodes) out.push(`${v.id} ${n.target.join(" ")}`);
  }
  for (const v of result.incomplete) {
    for (const n of v.nodes) {
      const keys = [...n.any, ...n.all, ...n.none].map((c) => c.data && c.data.messageKey);
      if (keys.some((k) => OBSCURED.has(k))) out.push(`${v.id} (partly obscured) ${n.target.join(" ")}`);
    }
  }
  return out;
}

async function check(browser, path, width) {
  const page = await browser.newPage();
  try {
    await page.setViewport({ width, height: 844 });
    await page.goto(origin + path, { waitUntil: "networkidle0", timeout: 30000 });
    return findings(await new AxePuppeteer(page).withTags(TAGS).analyze());
  } finally {
    await page.close().catch(() => {});
  }
}

const browser = await puppeteer.launch({
  executablePath, headless: true, args: ["--no-sandbox", "--disable-dev-shm-usage"],
});
let failures = 0;
try {
  for (const path of pages) {
    for (const width of widths) {
      const found = await check(browser, path, width);
      failures += found.length;
      console.log(`${found.length ? "FAIL" : " ok "} ${String(width).padStart(4)} ${path}`);
      for (const f of found) console.log(`  ${f}`);
    }
  }
} finally {
  await browser.close().catch(() => {});
}
console.log(`\n${pages.length * widths.length} page/width checks; ${failures} finding(s)`);
process.exit(failures ? 1 : 0);
