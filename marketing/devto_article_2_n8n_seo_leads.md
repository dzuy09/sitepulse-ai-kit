---
title: Automate Technical SEO Audits and B2B Lead Enrichment in n8n with One API Call
published: false
description: Wire up a zero-browser n8n workflow that extracts Markdown, scores Technical SEO (0–100), and enriches B2B tech stacks using POST /v1/batch/analyze.
tags: n8n, seo, automation, webdev
---

Marketing ops and growth engineers often chain three separate tools inside n8n: one scraper for page copy, a second tool for SEO checks, and a third enrichment API for company tech stack signals.

With **SitePulse AI API**, you can combine all three in a single `POST /v1/batch/analyze` HTTP Request node—returning clean Markdown, a 0–100 Technical SEO audit, and B2B lead/tech-stack enrichment without spinning up headless browsers.

## What You Need

1. An n8n instance (Cloud or self-hosted).
2. A RapidAPI key from [SitePulse AI](https://rapidapi.com/dzuy09/api/sitepulse-ai) (Basic plan is $0/mo for 50 requests).

## Step 1: Configure `RAPIDAPI_KEY` in n8n

Set `RAPIDAPI_KEY` in your n8n environment variables so your workflow never hardcodes credentials in JSON exports.

## Step 2: Build the HTTP Request Node

Add an **HTTP Request** node with the following settings:

- **Method:** `POST`
- **URL:** `https://sitepulse-ai.p.rapidapi.com/v1/batch/analyze`
- **Headers:**
  - `X-RapidAPI-Key`: `={{ $env.RAPIDAPI_KEY }}`
  - `X-RapidAPI-Host`: `sitepulse-ai.p.rapidapi.com`
  - `Content-Type`: `application/json`
- **JSON Body:**

```json
{
  "urls": ["https://example.com"],
  "use_cache": true,
  "max_markdown_chars": 5000
}
```

## Step 3: Route the Output

From that single response, you can branch downstream n8n nodes:

1. **SEO Alerting:** Filter URLs where the Technical SEO score falls below your threshold and post to Slack.
2. **CRM Enrichment:** Push detected tech stack and lead metadata into HubSpot, Airtable, or Google Sheets.
3. **AI Qualification:** Pass the extracted `max_markdown_chars` text into an LLM node to classify ICP fit.

## Production Quotas

When moving from testing to scheduled daily runs:

- **Basic (`$0/mo`):** 50 req/mo
- **Pro (`$19/mo`):** 3,000 req/mo (60 req/min)
- **Ultra (`$49/mo`):** 15,000 req/mo (120 req/min)
- **Mega (`$99/mo`):** 50,000 req/mo (300 req/min)

See full plan details on [RapidAPI Pricing](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing).
