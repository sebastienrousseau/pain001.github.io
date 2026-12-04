// SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
// SPDX-License-Identifier: Apache-2.0 OR MIT
/* The contact form's spam check (static/js/contact-form.js): Google
 * reCAPTCHA is requested once, only after the visitor engages the form,
 * and never for a page without the widget or with a malformed key. */
"use strict";
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { makeDom, runScript } = require("./helpers/browser.js");

const KEY = "6Lfk1VApAAAAAL1cFJvQpNg4ZFb34z-gWgJ0KRz8";
const API = "https://www.google.com/recaptcha/api.js";

function page(body) {
  const dom = makeDom(body, { url: "https://pain001.com/contact/" });
  const win = dom.window;
  const scrolls = [];
  win.HTMLElement.prototype.scrollIntoView = function (opts) { scrolls.push(opts); };
  runScript(dom, "contact-form.js");
  const loads = () => Array.from(win.document.head.querySelectorAll("script")).map((s) => s.src);
  const fire = (el, type) => el.dispatchEvent(new win.Event(type, { bubbles: true }));
  return { win, doc: win.document, loads, fire, scrolls };
}

const FORM = `<form action="https://formspree.io/f/meqwylbe" method="POST">
  <input id="name" name="name" /><div class="g-recaptcha" data-sitekey="${KEY}"></div></form>`;

test("nothing is requested from Google until the visitor engages the form", () => {
  const { loads } = page(FORM);
  assert.deepEqual(loads(), []);
});

test("the first focus in the form loads api.js once, async and deferred", () => {
  const { doc, loads, fire } = page(FORM);
  fire(doc.getElementById("name"), "focusin");
  fire(doc.getElementById("name"), "focusin");
  fire(doc.querySelector("form"), "pointerdown");
  assert.deepEqual(loads(), [API]);
  const s = doc.head.querySelector("script");
  assert.equal(s.async, true);
  assert.equal(s.defer, true);
});

test("a press in the form loads api.js too", () => {
  const { doc, loads, fire } = page(FORM);
  fire(doc.querySelector("form"), "pointerdown");
  assert.deepEqual(loads(), [API]);
});

test("focus inside the widget scrolls it into view", () => {
  const { doc, fire, scrolls } = page(FORM);
  fire(doc.querySelector(".g-recaptcha"), "focusin");
  assert.equal(JSON.stringify(scrolls), JSON.stringify([{ block: "nearest" }]));
});

test("a widget outside a form listens on the document", () => {
  const { doc, loads, fire } = page(`<p id="p"></p><div class="g-recaptcha" data-sitekey="${KEY}"></div>`);
  fire(doc.getElementById("p"), "focusin");
  assert.deepEqual(loads(), [API]);
});

test("a page without the widget, or with a bad or missing key, never loads it", () => {
  for (const body of [
    "<form><input id=\"x\" /></form>",
    "<form><input id=\"x\" /><div class=\"g-recaptcha\" data-sitekey=\"placeholder\"></div></form>",
    "<form><input id=\"x\" /><div class=\"g-recaptcha\"></div></form>",
  ]) {
    const { doc, loads, fire } = page(body);
    fire(doc.getElementById("x"), "focusin");
    assert.deepEqual(loads(), [], body);
  }
});
