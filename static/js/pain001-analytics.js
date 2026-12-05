/*
 * SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 */
/* Load the vendored Cloudflare beacon only on pain001.com. A local preview,
 * a CI audit or a copy of the layouts served elsewhere (the ssg theme
 * gallery) must not attempt the external RUM POST under this site's token. */
(() => {
  const loader = document.currentScript;
  const token = loader?.dataset.cfToken;
  if (!token || window.location.hostname !== "pain001.com") return;

  const beacon = document.createElement("script");
  beacon.defer = true;
  beacon.src = "/js/cf-beacon.min.js";
  beacon.dataset.cfBeacon = JSON.stringify({ token });
  document.head.append(beacon);
})();
