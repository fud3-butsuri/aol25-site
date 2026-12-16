// Cloudflare Web Analytics beacon for aol25.com.
(function () {
  "use strict";
  const CLOUDFLARE_WEB_ANALYTICS_TOKEN = "a4d924741e534c40ac52075884eda11a";

  if (!CLOUDFLARE_WEB_ANALYTICS_TOKEN) return;

  const beacon = document.createElement("script");
  beacon.type = "module";
  beacon.src = "https://static.cloudflareinsights.com/beacon.min.js";
  beacon.setAttribute("data-cf-beacon", JSON.stringify({
    token: CLOUDFLARE_WEB_ANALYTICS_TOKEN
  }));
  document.head.appendChild(beacon);
}());
