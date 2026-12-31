# SitePulse AI API — Developer Kit

[![RapidAPI](https://img.shields.io/badge/RapidAPI-SitePulse%20AI-0055DA?logo=rapidapi)](https://rapidapi.com/dzuy09/api/sitepulse-ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](./examples/python_rag_quickstart.py)
[![Node 18+](https://img.shields.io/badge/Node.js-18%2B-339933.svg)](./examples/node_quickstart.mjs)
[![MCP Ready](https://img.shields.io/badge/MCP-Stdio%20Server-purple.svg)](./mcp-server/README.md)
[![dzuy09/sitepulse-ai-kit MCP server](https://glama.ai/mcp/servers/dzuy09/sitepulse-ai-kit/badges/score.svg)](https://glama.ai/mcp/servers/dzuy09/sitepulse-ai-kit)

**Zero-browser web intelligence API** built for AI agents, RAG pipelines, SEO automation, and B2B lead enrichment. Verified ~84–378 ms latency on `example.com` without spinning up headless Chromium.

👉 **[Get your free RapidAPI key (50 req/mo free)](https://rapidapi.com/dzuy09/api/sitepulse-ai)** · **[Live Interactive Demo](https://dzuy09.github.io/sitepulse-ai-kit/)** · **[View Pricing](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing)**

---

## What SitePulse AI Does

| Capability | Endpoint | Use Case |
| --- | --- | --- |
| **URL-to-Markdown** | `POST /v1/extract/markdown` | Clean LLM & RAG ingestion with optional chrome stripping and `max_chars` cap |
| **0–100 Technical SEO Audit** | `POST /v1/seo/audit` | Automated on-page checks, metadata diagnostics, and technical scoring |
| **B2B Lead & Tech Enrichment** | `POST /v1/leads/enrich` | Extract company signals, contact hints, and detected web stack from any domain |
| **Batch URL Analysis** | `POST /v1/batch/analyze` | Combined markdown, SEO, and lead intelligence across multiple URLs in one call |
| **Health Check** | `GET /v1/health` | Gateway and service availability check |

---

## Quick Start

Base Gateway URL: `https://sitepulse-ai.p.rapidapi.com`
Required headers:
- `X-RapidAPI-Key: $RAPIDAPI_KEY`
- `X-RapidAPI-Host: sitepulse-ai.p.rapidapi.com`

### 1. cURL

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"

curl -s -X POST "https://sitepulse-ai.p.rapidapi.com/v1/extract/markdown" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: sitepulse-ai.p.rapidapi.com" \
  -d '{"url":"https://example.com","use_cache":true,"include_chrome":false,"max_chars":10000}'
```

### 2. Python (zero external dependencies)

Run [examples/python_rag_quickstart.py](./examples/python_rag_quickstart.py):

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
python examples/python_rag_quickstart.py
```

### 3. Node.js 18+ (native `fetch`)

Run [examples/node_quickstart.mjs](./examples/node_quickstart.mjs):

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
node examples/node_quickstart.mjs
```

---

## Integrations & Tools in This Kit

- **CSV Batch SEO & Lead Enrichment CLI:** Zero-dependency Python tool in [examples/csv_batch_seo_leads.py](./examples/csv_batch_seo_leads.py) to audit domains from CSV and export SEO scores, issues, emails, and tech stacks via `POST /v1/batch/analyze`.
- **MCP Server (Claude Desktop / Cursor / Antigravity):** Zero-dependency Python stdio server in [mcp-server/](./mcp-server/README.md) exposing `extract_markdown`, `seo_audit`, `enrich_leads`, and `batch_analyze`.
- **n8n Automation Workflow:** Importable JSON workflow in [n8n/](./n8n/README.md) calling `POST /v1/batch/analyze`.
- **n8n Google Sheets Enrichment Template:** Ready-to-import 5-node **Google Sheets → SitePulse AI → Google Sheets** workflow in [n8n/sitepulse_google_sheets_seo_leads.json](./n8n/sitepulse_google_sheets_seo_leads.json) to enrich domains with SEO scores, issues, emails, and tech stacks.
- **Interactive Web Playground:** Single-file browser demo in [demo/index.html](./demo/index.html) (BYO RapidAPI key, client-side only).
- **Growth & Launch Playbook:** Technical articles and 15-day launch assets in [marketing/](./marketing/community_launch_posts.md) and [ops/15day_tracker.json](./ops/15day_tracker.json).

### MCP Server Directory (Glama)

[![dzuy09/sitepulse-ai-kit MCP server](https://glama.ai/mcp/servers/dzuy09/sitepulse-ai-kit/badges/score.svg)](https://glama.ai/mcp/servers/dzuy09/sitepulse-ai-kit)

Browse the [SitePulse AI MCP Server listing on Glama](https://glama.ai/mcp/servers/dzuy09/sitepulse-ai-kit) to inspect its tools and quality score, or test the server online using [MCP Inspector](https://glama.ai/mcp/inspector).

---

## Pricing Plans

| Plan | Price | Monthly Quota | Rate Limit | Link |
| --- | --- | --- | --- | --- |
| **Basic** | `$0/mo` | 50 req/mo | 1,000 req/hr | [Start Free](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing) |
| **Pro** | `$19/mo` | 3,000 req/mo | 60 req/min | [Subscribe Pro](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing) |
| **Ultra** | `$49/mo` | 15,000 req/mo | 120 req/min | [Subscribe Ultra](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing) |
| **Mega** | `$99/mo` | 50,000 req/mo | 300 req/min | [Subscribe Mega](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing) |

---

**[Try SitePulse AI Free on RapidAPI →](https://rapidapi.com/dzuy09/api/sitepulse-ai)**
