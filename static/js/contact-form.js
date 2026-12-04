/*
 * SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 */
/* The contact form's spam check. Loaded only by the contact layout.

   Google reCAPTCHA (api.js) is fetched only when the visitor first
   focuses or presses inside the form, the way sebastienrousseau.com
   loads the same widget, so a visit that never touches the form makes no
   request to Google and the page keeps its Lighthouse score. api.js
   renders every .g-recaptcha element itself once it boots. Injecting it
   from here also keeps a cross-origin <script src> out of the built HTML,
   which ssg's SRI gate would reject: Google does not publish a stable
   hash for api.js. */
(function () {
  "use strict";
  var box = document.querySelector(".g-recaptcha");
  if (!box) return;
  // A site key is 40 characters starting "6L"; anything else can only
  // render Google's error widget.
  if (!/^6L[0-9A-Za-z_-]{38}$/.test(box.getAttribute("data-sitekey") || "")) return;
  // Tab moves focus into the widget's cross-origin frame, and the browser
  // does not scroll this page for that, so bring the widget into view
  // (WCAG 2.4.11, focus not obscured).
  box.addEventListener("focusin", function () {
    box.scrollIntoView({ block: "nearest" });
  });
  var form = box.closest("form") || document;
  var loaded = false;
  function load() {
    if (loaded) return;
    loaded = true;
    var s = document.createElement("script");
    s.src = "https://www.google.com/recaptcha/api.js";
    s.async = true;
    s.defer = true;
    document.head.appendChild(s);
  }
  form.addEventListener("focusin", load, { once: true });
  form.addEventListener("pointerdown", load, { once: true });
})();
