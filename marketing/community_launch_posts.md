# SitePulse AI API — Community Launch Posts & 15-Day Execution Calendar

Links to keep consistent across every post:
- RapidAPI Hub: `https://rapidapi.com/dzuy09/api/sitepulse-ai`
- Pricing: `https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing`

---

## 1. Show HN

**Title:** Show HN: SitePulse AI – Zero-browser API for URL-to-Markdown, 0–100 SEO audits, and lead enrichment

**Body:**
Hi HN,

I built SitePulse AI because most URL ingestion and SEO/enrichment pipelines spin up heavy headless Chromium containers when lightweight HTTP + parsing works in ~84–378 ms (measured on `example.com`).

It exposes 4 core POST endpoints behind RapidAPI (`sitepulse-ai.p.rapidapi.com`):
- `POST /v1/extract/markdown` — clean Markdown for LLM/RAG (`include_chrome: false`, `max_chars` cap)
- `POST /v1/seo/audit` — 0–100 technical SEO audit
- `POST /v1/leads/enrich` — B2B lead & tech stack signals
- `POST /v1/batch/analyze` — all of the above for multiple URLs in one call

I put together a zero-dependency Python quickstart, Node 18+ script, stdio MCP server, n8n workflow JSON, and a client-side HTML playground in the repo. Free Basic tier is 50 req/mo on RapidAPI (`https://rapidapi.com/dzuy09/api/sitepulse-ai`), Pro starts at $19/mo for 3,000 req/mo.

Would love feedback on edge cases (sites with tricky metadata, RAG chunking defaults, or MCP tool schemas).

---

## 2. r/n8n

**Title:** Free n8n template: Batch URL-to-Markdown + SEO Audit + Tech Stack Enrichment in 1 HTTP node

**Body:**
If you're building lead qualification or SEO monitoring workflows in n8n and tired of chaining 3 separate scraper/enrichment nodes, I put together a ready-to-import JSON workflow using `POST /v1/batch/analyze` on SitePulse AI.

- Single HTTP Request node (`https://sitepulse-ai.p.rapidapi.com/v1/batch/analyze`)
- Uses `{{ $env.RAPIDAPI_KEY }}` (no hardcoded secrets)
- Returns Markdown (capped via `max_markdown_chars`), 0–100 SEO score, and tech-stack/lead signals

Free tier is 50 req/mo ($0) on RapidAPI if you want to test it in your own n8n instance: https://rapidapi.com/dzuy09/api/sitepulse-ai

Happy to tweak the n8n template if anyone wants a Google Sheets or Airtable trigger version.

---

## 3. r/LocalLLaMA

**Title:** Lightweight zero-browser URL-to-Markdown API + zero-dep Python MCP server for local RAG

**Body:**
Sharing a small developer kit for feeding live web pages into local RAG pipelines or MCP-compatible clients (Claude Desktop, Cursor, etc.) without running Playwright/Puppeteer locally.

- `POST /v1/extract/markdown` strips chrome (`include_chrome: false`), caps output (`max_chars`), and caches responses (`use_cache: true`) with ~84–378 ms latency on `example.com`.
- Included a single-file Python 3 stdio MCP server (stdlib only, zero pip installs) exposing `extract_markdown`, `seo_audit`, `enrich_leads`, and `batch_analyze`.

You can try it with the 50 req/mo free Basic tier on RapidAPI: https://rapidapi.com/dzuy09/api/sitepulse-ai

---

## 4. r/SEO

**Title:** Built a fast JSON API + n8n workflow for automated 0–100 Technical SEO audits

**Body:**
If you automate technical SEO checks across client URLs via scripts or n8n, I published an API (`POST /v1/seo/audit` and `POST /v1/batch/analyze`) that runs without a headless browser (~84–378 ms on `example.com`).

You can pass a list of URLs to `/v1/batch/analyze` and get the 0–100 technical SEO audit alongside extracted markdown and tech-stack signals in one JSON payload.

There's a 50 req/mo free tier on RapidAPI if you want to run quick checks on your own sites: https://rapidapi.com/dzuy09/api/sitepulse-ai

---

## 5. X / Twitter Launch Thread

**Tweet 1:**
Stop spinning up headless Chrome just to feed a URL into an LLM.

I launched SitePulse AI API: zero-browser URL-to-Markdown, 0–100 Technical SEO Audits, and B2B Lead Enrichment in one fast JSON call (~84–378 ms on example.com).

Free tier (50 req/mo): https://rapidapi.com/dzuy09/api/sitepulse-ai

**Tweet 2:**
4 endpoints, 1 RapidAPI key:
- `POST /v1/extract/markdown` (RAG-ready text, chrome stripped)
- `POST /v1/seo/audit` (0–100 score)
- `POST /v1/leads/enrich` (tech stack + lead signals)
- `POST /v1/batch/analyze` (multi-URL combo)

Includes Python, Node 18+, MCP server & n8n workflow.

**Tweet 3:**
Pricing stays simple:
- Basic: $0/mo (50 req)
- Pro: $19/mo (3,000 req)
- Ultra: $49/mo (15,000 req)
- Mega: $99/mo (50,000 req)

Test it live in the browser playground or grab your key here: https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing

---

## 15-Day Execution Calendar (Goal: First Paying Subscriber — Pro $19/mo or Ultra $49/mo)

| Day | Action | Channel / Asset | Primary Goal |
| --- | --- | --- | --- |
| **Day 1** | Publish public GitHub repo with `sitepulse-ai-kit`, verify `GET /v1/health` & all 4 POST examples with a test key | GitHub + RapidAPI | Clean storefront ready |
| **Day 2** | Host `demo/index.html` on GitHub Pages / Cloudflare Pages and link it from GitHub & RapidAPI overview | Web Demo | Zero-friction live testing |
| **Day 3** | Publish `devto_article_1_rag_markdown.md` on Dev.to and cross-post to Hashnode | Dev.to / Hashnode | Top-of-funnel RAG devs |
| **Day 4** | Post `r/LocalLLaMA` launch post focusing on zero-dep Python MCP server + RAG markdown | Reddit (`r/LocalLLaMA`) | First 10 free Basic signups |
| **Day 5** | Publish `devto_article_2_n8n_seo_leads.md` on Dev.to & Hashnode | Dev.to / Hashnode | Capture automation builders |
| **Day 6** | Share n8n workflow post on `r/n8n` and n8n community forum | Reddit (`r/n8n`) / Forum | Active batch API callers |
| **Day 7** | Post Show HN + X/Twitter launch thread; reply to every comment within 15 minutes | Hacker News + X | Traffic spike & feedback |
| **Day 8** | Post `r/SEO` workflow breakdown + DM/reply to users hitting 50-req Basic limit | Reddit (`r/SEO`) | Identify high-intent users |
| **Day 9** | Audit RapidAPI analytics: check top called endpoint, 4xx/5xx errors, and latency logs | RapidAPI Dashboard | Fix friction & edge cases |
| **Day 10** | Direct outreach to 10 indie AI/SEO builders on X/GitHub who build RAG or lead-gen tools; offer Pro trial guidance | X / GitHub | Warm pipeline for Pro ($19) |
| **Day 11** | Ship 1 requested improvement from Day 4–9 feedback (e.g., extra n8n trigger or MCP example) | GitHub | Build trust & retention |
| **Day 12** | Post short video/GIF walkthrough of `demo/index.html` + n8n batch workflow on X & LinkedIn | X / LinkedIn | Convert evaluators |
| **Day 13** | Follow up with active Basic callers approaching 50 req/mo; highlight Pro ($19/mo, 3,000 req) & Ultra ($49/mo, 15,000 req) | Email / X / RapidAPI | Nudge Basic -> Paid upgrade |
| **Day 14** | Submit MCP server to awesome-mcp-servers & community directories | GitHub Directories | Compounding organic discovery |
| **Day 15** | Review KPIs (`ops/15day_tracker.json`), double down on top converting channel for Week 3 | Ops Review | Lock first paid subscriber |
