# SitePulse AI — Day 10 Targeted Outreach Pack (10 Real Builders & Curated Lists)

> **Rule:** Never blast generic spam. Send personalized, technical, value-first notes (via GitHub Discussions / X / email listed on profile) or open clean directory PRs. Every target below was selected because they actively build **n8n lead enrichment**, **Playwright-heavy scraping**, or **SEO/RAG workflows** where SitePulse AI (`POST /v1/batch/analyze`, zero-browser ~84–378 ms, free 50 req/mo -> Pro $19/mo) saves RAM and simplifies their stack.

**Consistent Links:**
- RapidAPI (50 req/mo free): `https://rapidapi.com/dzuy09/api/sitepulse-ai`
- Pricing (Pro $19 / 3k req): `https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing`
- MIT Starter Kit (Python CSV, MCP, n8n JSON): `https://github.com/dzuy09/sitepulse-ai-kit`
- Live Demo: `https://dzuy09.github.io/sitepulse-ai-kit/`

---

## Tier 1 — High-Leverage Curated Directories (Submit Clean PRs)

### 1. `Lead-Orchestra/awesome-b2b-leads`
- **URL:** https://github.com/Lead-Orchestra/awesome-b2b-leads
- **Why:** Curated directory of B2B lead enrichment APIs, Python scrapers, and n8n workflows — directly reaches B2B growth engineers.
- **Action:** Submit a clean PR adding `SitePulse AI` (`POST /v1/leads/enrich` & `/v1/batch/analyze` + n8n workflow JSON + `csv_batch_seo_leads.py`).

### 2. `open-compliance-labs/awesome-clay-alternatives-n8n-b2b-enrichment-2026`
- **URL:** https://github.com/open-compliance-labs/awesome-clay-alternatives-n8n-b2b-enrichment-2026
- **Why:** Specifically curates low-cost Clay alternatives for n8n/Make B2B enrichment (exact buyer persona for Pro $19/mo vs Clay's $149+/mo!).
- **Action:** Open a PR adding SitePulse AI under pay-as-you-go / low-cost n8n enrichment APIs.

---

## Tier 2 — Indie n8n & B2B Lead Enrichment Builders (Direct Value-First Outreach)

### 3. `ingridcoll` — `n8n-Lead-Enrichment-And-Outreach-Automation`
- **Repo:** https://github.com/ingridcoll/n8n-Lead-Enrichment-And-Outreach-Automation
- **Pain point:** Chains external scraping/enrichment steps in n8n for inbound lead profiles.
- **Draft Message:**
  > Hi Ingrid — saw your `n8n-Lead-Enrichment-And-Outreach-Automation` template. If you ever want a single-node zero-browser option for pulling company Markdown + public emails + tech stack in n8n, I built a lightweight RapidAPI endpoint (`POST /v1/batch/analyze`, free 50 req/mo) with an importable n8n JSON here: https://github.com/dzuy09/sitepulse-ai-kit. Happy to share feedback or adapt the JSON for your flow!

### 4. `mohsin1782005` — `agentic-lead-enrichment-pipeline-n8n`
- **Repo:** https://github.com/mohsin1782005/agentic-lead-enrichment-pipeline-n8n
- **Pain point:** Uses LLMs + n8n to parse company context and log enriched leads to Google Sheets.
- **Draft Message:**
  > Hey Mohsin — really clean agentic n8n lead enrichment pipeline! Since you feed company pages into Gemini/OpenAI and log to Sheets, you might find `POST /v1/batch/analyze` handy: it returns stripped LLM-ready Markdown + tech stack + SEO signals in one ~150ms HTTP call (no headless browser). Free 50 req/mo tier + n8n template: https://github.com/dzuy09/sitepulse-ai-kit

### 5. `riwshss` — `n8n-ai-lead-workflows`
- **Repo:** https://github.com/riwshss/n8n-ai-lead-workflows
- **Pain point:** Maintains zero-hardcoded-credential n8n AI lead workflows (`$env.*`) routing to Slack & Sheets.
- **Draft Message:**
  > Hi — loved your zero-hardcoded-secret convention in `n8n-ai-lead-workflows`. I published a matching MIT n8n workflow JSON (`={{ $env.RAPIDAPI_KEY }}`) that enriches domains with Markdown + tech stack + 0–100 SEO score in one HTTP node: https://github.com/dzuy09/sitepulse-ai-kit. Would love your thoughts if you test the free 50 req/mo tier!

### 6. `open-compliance-labs` — `clay-alternative-n8n-b2b-lead-enrichment-2026`
- **Repo:** https://github.com/open-compliance-labs/clay-alternative-n8n-b2b-lead-enrichment-2026
- **Pain point:** Actively benchmarks pure-HTTP, low-RAM domain enrichment stacks for n8n.
- **Draft Message:**
  > Great benchmark work on low-RAM HTTP B2B enrichment for n8n. I recently launched SitePulse AI (`POST /v1/leads/enrich` & `/v1/batch/analyze`, zero-browser HTTP parsing, $0/50 req -> $19/3,000 req on RapidAPI) plus a zero-dep CSV batch script: https://github.com/dzuy09/sitepulse-ai-kit. Happy to share test specs if you'd like to benchmark it alongside your stack!

### 7. `FAAQJAVED` — `Leadhunter_Pro`
- **Repo:** https://github.com/FAAQJAVED/Leadhunter_Pro
- **Pain point:** Python lead finder currently spinning up Playwright for email/contact extraction into spreadsheets.
- **Draft Message:**
  > Hey — noticed `Leadhunter_Pro` uses Playwright to extract emails/contacts into spreadsheets. If you want a fast zero-browser fallback for standard HTML sites (saves RAM & speeds up batch runs), I built a zero-dep Python CSV batch enricher (`csv_batch_seo_leads.py`) backed by SitePulse AI (50 free calls/mo): https://github.com/dzuy09/sitepulse-ai-kit

---

## Tier 3 — SEO Automation & RAG Markdown Builders

### 8. `akshaymehare00` — `seo_optimization_workflow`
- **Repo:** https://github.com/akshaymehare00/seo_optimization_workflow
- **Pain point:** Automates fetching pages and optimizing SEO titles/meta descriptions with LLMs.
- **Draft Message:**
  > Hi Akshay — saw your `seo_optimization_workflow` repo. If you want structured 0–100 Technical SEO diagnostics (missing meta, H1, canonical, OG, schema, thin content) alongside clean Markdown before calling your LLM, I built a fast JSON API + Python CSV batch script (50 free req/mo): https://github.com/dzuy09/sitepulse-ai-kit

### 9. `Myusername-isnotavailable` — `markdownapi`
- **Repo:** https://github.com/Myusername-isnotavailable/markdownapi
- **Pain point:** Fellow URL-to-Markdown / RAG API builder active in Dec 2026 — great peer for feedback, cross-testing, or MCP integration tips.
- **Draft Message:**
  > Hey — saw you're building `markdownapi` for LLM/RAG pipelines! I just shipped a complementary zero-browser API + zero-dep Python stdio MCP server (`extract_markdown` + `seo_audit` + `leads/enrich`) here: https://github.com/dzuy09/sitepulse-ai-kit. Always happy to swap notes on HTML-to-Markdown edge cases!

### 10. `mishushakov` — `llm-scraper` Community / Ecosystem
- **Repo:** https://github.com/mishushakov/llm-scraper
- **Pain point:** Developers in the `llm-scraper` ecosystem frequently look for lightweight non-Playwright alternatives for static/SSR sites to cut container memory.
- **Draft Message (for relevant community threads/discussions only — never unsolicited PRs):**
  > For static/SSR pages where spinning up Playwright is overkill, a zero-browser HTTP-to-Markdown API can cut latency to ~100–350ms. I open-sourced a small MIT starter kit (Python, Node 18+, stdio MCP server) with a 50 req/mo free tier if helpful: https://github.com/dzuy09/sitepulse-ai-kit

---

## Execution Checklist (Target: 2–3 conversations/day, ZERO spam)
- [ ] Open PR to `Lead-Orchestra/awesome-b2b-leads`
- [ ] Open PR to `open-compliance-labs/awesome-clay-alternatives-n8n-b2b-enrichment-2026`
- [ ] Send 3–5 personalized messages to Tier 2 n8n/B2B builders (highest Pro $19 conversion!)
- [ ] Track replies and RapidAPI Basic -> Pro upgrades in `ops/15day_tracker.json`
