#!/usr/bin/env node
/**
 * SitePulse AI API — Node 18+ ESM quickstart using native fetch.
 * Usage: RAPIDAPI_KEY=... node examples/node_quickstart.mjs [url]
 */

const BASE_URL = "https://sitepulse-ai.p.rapidapi.com";
const RAPIDAPI_HOST = "sitepulse-ai.p.rapidapi.com";

const apiKey = process.env.RAPIDAPI_KEY?.trim();
if (!apiKey) {
  console.error("Error: Set RAPIDAPI_KEY environment variable first.");
  console.error("Get a free key at https://rapidapi.com/dzuy09/api/sitepulse-ai");
  process.exit(1);
}

const targetUrl = process.argv[2] || "https://example.com";

async function postJson(path, payload) {
  const res = await fetch(`${BASE_URL}${path}`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Accept": "application/json",
      "X-RapidAPI-Key": apiKey,
      "X-RapidAPI-Host": RAPIDAPI_HOST,
    },
    body: JSON.stringify(payload),
  });

  const text = await res.text();
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} on ${path}: ${text}`);
  }
  return JSON.parse(text);
}

async function main() {
  console.log(`Target URL: ${targetUrl}\n`);

  const markdown = await postJson("/v1/extract/markdown", {
    url: targetUrl,
    use_cache: true,
    include_chrome: false,
    max_chars: 10000,
  });
  console.log("[1/4] /v1/extract/markdown keys:", Object.keys(markdown));

  const seo = await postJson("/v1/seo/audit", {
    url: targetUrl,
    use_cache: true,
  });
  console.log("[2/4] /v1/seo/audit keys:", Object.keys(seo));

  const leads = await postJson("/v1/leads/enrich", {
    url: targetUrl,
    use_cache: true,
  });
  console.log("[3/4] /v1/leads/enrich keys:", Object.keys(leads));

  const batch = await postJson("/v1/batch/analyze", {
    urls: [targetUrl],
    use_cache: true,
    max_markdown_chars: 5000,
  });
  console.log("[4/4] /v1/batch/analyze keys:", Object.keys(batch));
}

main().catch((err) => {
  console.error(err.message);
  process.exit(1);
});
