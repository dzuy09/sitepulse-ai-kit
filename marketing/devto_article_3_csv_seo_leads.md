---
title: Audit 100 Domains for Technical SEO & B2B Tech Stacks in Minutes (Python + CSV)
published: false
tags: seo, python, automation, ai
---

If you run an SEO agency or build B2B outbound pipelines, auditing 100 prospect or client websites usually means juggling slow headless browsers, brittle scrapers, and separate enrichment tools.

With the **SitePulse AI API**, you can feed a simple CSV of domains into a zero-dependency Python script and export **0–100 Technical SEO scores, top issues, public contact emails, detected tech stacks, word counts, and token estimates** directly into a CSV ready for Excel or Google Sheets.

## Why Use `POST /v1/batch/analyze` Instead of Headless Browsers?

- **No Playwright/Puppeteer overhead:** Zero Chromium containers, memory spikes, or proxy headaches.
- **One call per batch:** Analyze multiple URLs in a single `POST /v1/batch/analyze` request.
- **Combined intelligence:** Get technical SEO diagnostics, B2B lead/tech-stack signals, and clean Markdown sizing together.

## Prerequisites

1. **Python 3.9+** (standard library only — zero `pip install` required).
2. A free RapidAPI key from [SitePulse AI on RapidAPI](https://rapidapi.com/dzuy09/api/sitepulse-ai).

You can also test single or batch payloads directly in your browser using the [Live Interactive Demo](https://dzuy09.github.io/sitepulse-ai-kit/).

## Step 1: Grab the Batch CSV Script

Clone the [SitePulse AI Developer Kit](https://github.com/dzuy09/sitepulse-ai-kit) or copy the standalone script directly from GitHub:

- Script: [csv_batch_seo_leads.py](https://github.com/dzuy09/sitepulse-ai-kit/blob/main/examples/csv_batch_seo_leads.py)

```bash
git clone https://github.com/dzuy09/sitepulse-ai-kit.git
cd sitepulse-ai-kit
```

## Step 2: Prepare Your Input CSV

Create a CSV with a `url` column (or use the included `examples/sample_domains.csv`):

```csv
url
https://example.com
https://www.iana.org
https://httpbin.org
```

## Step 3: Set Your Key and Run the Batch Audit

Export your RapidAPI key as an environment variable (never hardcode keys in scripts) and run `csv_batch_seo_leads.py`:

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
python examples/csv_batch_seo_leads.py examples/sample_domains.csv -o seo_leads_report.csv --batch-size 5
```

On Windows PowerShell:

```powershell
$env:RAPIDAPI_KEY="your_rapidapi_key_here"
python examples/csv_batch_seo_leads.py examples/sample_domains.csv -o seo_leads_report.csv --batch-size 5
```

With `--batch-size 5`, auditing **100 domains takes only 20 API requests**—fitting well inside a single coffee break and keeping API usage lean.

## Step 4: Import Into Google Sheets or Excel

The script outputs `seo_leads_report.csv` with the following columns:

`url, status, title, seo_score, seo_grade, issues_count, top_issues, emails, tech_stack, word_count, estimated_tokens`

Open it in Excel or import it into Google Sheets to:

1. **Prioritize agency outreach:** Sort by `seo_score` ascending to find prospects with high `issues_count` and actionable `top_issues`.
2. **Segment by stack:** Filter `tech_stack` (e.g., WordPress, Shopify, Next.js, Cloudflare) to tailor your pitch.
3. **Route leads:** Use extracted `emails` and `title` to populate your CRM or outbound sequences.

## API Quotas & Pricing

Choose the plan that fits your batch volume on [SitePulse AI Pricing](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing):

| Plan | Price | Monthly Quota |
| --- | --- | --- |
| **Basic** | `$0/mo` | 50 req/mo |
| **Pro** | `$19/mo` | 3,000 req/mo |
| **Ultra** | `$49/mo` | 15,000 req/mo |
| **Mega** | `$99/mo` | 50,000 req/mo |

Start free with the Basic plan at [https://rapidapi.com/dzuy09/api/sitepulse-ai](https://rapidapi.com/dzuy09/api/sitepulse-ai) or explore the full kit at [https://github.com/dzuy09/sitepulse-ai-kit](https://github.com/dzuy09/sitepulse-ai-kit).