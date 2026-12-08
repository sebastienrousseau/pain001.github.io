// SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
// SPDX-License-Identifier: Apache-2.0 OR MIT
/* The site Worker (worker/notFound.js) answers /404 and /404/ with the
 * root 404.html and status 404, so the page is never a soft 404. */
import { test } from "node:test";
import assert from "node:assert/strict";
import worker from "../worker/notFound.js";

function assets(seen) {
  return {
    async fetch(url) {
      seen.push(String(url));
      return new Response("<h1>Not found</h1>", {
        status: 200,
        headers: { "content-type": "text/html; charset=utf-8" },
      });
    },
  };
}

for (const path of ["/404", "/404/"]) {
  test(`${path} serves the 404 page with status 404`, async () => {
    const seen = [];
    const res = await worker.fetch(
      new Request(`https://pain001.com${path}?q=1`),
      { ASSETS: assets(seen) },
    );
    assert.equal(res.status, 404);
    assert.equal(res.headers.get("content-type"), "text/html; charset=utf-8");
    assert.equal(await res.text(), "<h1>Not found</h1>");
    assert.deepEqual(seen, ["https://pain001.com/404"]);
  });
}
