// SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
// SPDX-License-Identifier: Apache-2.0 OR MIT
/*
 * Masthead alignment, with and without JavaScript, in real Chrome.
 *
 * Without JavaScript the narrow header shows its menu expanded, and the
 * header grows several rows tall. The brand was then centred on that
 * whole block while the search trigger and the call to action stayed on
 * the first row, 125px apart at a tablet width. No other gate loads a
 * page with scripting off, so this one does, and asserts two things on
 * every render:
 *
 *   row     the search trigger is centred (within 2px) on the row that
 *           holds it, which is the rule the theme gallery's responsive
 *           suite applies (control-misaligned);
 *   shared  the brand, the search trigger, the call to action and the
 *           menu toggle, where shown, share one centre line.
 */
const { createRequire } = require("node:module");
const fs = require("node:fs");

const toolsDir = process.env.A11Y_MODULES ?? __dirname + "/../.a11y-tools/";
const pc = createRequire(toolsDir + "resolve.cjs")("puppeteer-core");

const CHROME = [
  process.env.CHROME_PATH,
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/usr/bin/google-chrome",
  "/usr/bin/google-chrome-stable",
  "/usr/bin/chromium",
].filter(Boolean).find((c) => fs.existsSync(c));
if (!CHROME) throw new Error("no Chrome found; set CHROME_PATH");

const ORIGIN = process.env.SITE_ORIGIN ?? "http://127.0.0.1:8899";
const WIDTHS = [320, 390, 768, 794, 820, 1024, 1280, 1440];
const PAGES = process.env.PAGES
  ? process.env.PAGES.split(",")
  : ["/", "/2026-iso20022-migration-trends/", "/documentation/", "/try/",
      "/competitors-comparison/", "/fr/", "/ar/"];
const TOLERANCE = 2;

// Runs in the page. Returns one line per misalignment.
function probe(tolerance) {
  const centre = (r) => r.top + r.height / 2;
  const shown = (el) => {
    if (!el) return null;
    const r = el.getBoundingClientRect();
    return r.width && r.height && getComputedStyle(el).display !== "none" ? r : null;
  };
  const out = [];
  const trigger = document.querySelector("#ssg-search-btn");
  const tr = shown(trigger);
  const parent = trigger && trigger.parentElement;
  if (tr && getComputedStyle(parent).flexDirection.startsWith("row")) {
    const drift = Math.round(centre(tr) - centre(parent.getBoundingClientRect()));
    if (Math.abs(drift) > tolerance) out.push(`row: search trigger ${drift}px off its row`);
  }
  // Only what sits on the brand's row: a narrow header deliberately
  // wraps its actions onto a second row, each centred in its own.
  const brand = shown(document.querySelector(".site-header .brand"));
  if (!brand) return out;
  const items = [".brand", "#ssg-search-btn", ".btn-cta", ".nav-toggle"]
    .map((sel) => [sel, shown(document.querySelector(".site-header " + sel))])
    .filter(([, r]) => r && r.top < brand.bottom && r.bottom > brand.top);
  const lines = items.map(([, r]) => centre(r));
  const spread = Math.round(Math.max(...lines) - Math.min(...lines));
  if (spread > tolerance) {
    out.push(`shared: ${items.map(([s, r]) => `${s}@${Math.round(centre(r))}`).join(" ")}`);
  }
  return out;
}

async function audit(browser, path, width, js) {
  const page = await browser.newPage();
  try {
    await page.setJavaScriptEnabled(js);
    await page.setViewport({ width, height: 900, deviceScaleFactor: 1 });
    await page.goto(ORIGIN + path, { waitUntil: "load", timeout: 30000 });
    await page.evaluate(() => document.fonts && document.fonts.ready);
    const found = await page.evaluate(probe, TOLERANCE);
    return found.map((f) => `${path} @${width} js=${js ? "on" : "off"} ${f}`);
  } finally {
    await page.close();
  }
}

(async () => {
  const browser = await pc.launch({
    executablePath: CHROME, headless: "new",
    args: ["--no-sandbox", "--disable-dev-shm-usage", "--hide-scrollbars"],
  });
  const fails = [];
  let renders = 0;
  try {
    for (const path of PAGES) {
      for (const width of WIDTHS) {
        for (const js of [true, false]) {
          fails.push(...await audit(browser, path, width, js));
          renders++;
        }
      }
    }
  } finally {
    await browser.close();
  }
  console.log(`masthead: ${renders} renders (${PAGES.length} pages x ${WIDTHS.length} widths x JavaScript on and off)`);
  for (const f of fails) console.log(`  MISALIGNED ${f}`);
  console.log(fails.length ? `result: ${fails.length} problem(s)` : "result: CLEAN");
  process.exit(fails.length ? 1 : 0);
})();
