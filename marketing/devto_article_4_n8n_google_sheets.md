---
title: Enrich a Google Sheet of 100 Domains with SEO Scores, Emails & Tech Stacks in n8n
published: false
description: Import a 5-node Google Sheets to SitePulse AI n8n workflow to enrich 100 domains with 0-100 SEO scores, top issues, contact emails, and detected tech stacks.
tags: n8n, seo, automation, productivity
---

If you maintain prospect lists or client site inventories in Google Sheets, enriching every domain manually—checking SEO health, hunting for contact emails, and identifying the tech stack—takes hours.

With our ready-to-import **Google Sheets → SitePulse AI → Google Sheets** n8n workflow, you can enrich a sheet of 100 domains in minutes using a single zero-browser API (`POST /v1/batch/analyze`).

- **Workflow JSON:** [sitepulse_google_sheets_seo_leads.json](https://github.com/dzuy09/sitepulse-ai-kit/blob/main/n8n/sitepulse_google_sheets_seo_leads.json)
- **Zero-Key Live Preview:** [SitePulse AI Interactive Demo](https://dzuy09.github.io/sitepulse-ai-kit/)
- **Full Developer Kit:** [dzuy09/sitepulse-ai-kit](https://github.com/dzuy09/sitepulse-ai-kit)

## Preview Output First (Zero API Key Needed)

Before configuring n8n, open the [Live Interactive Demo](https://dzuy09.github.io/sitepulse-ai-kit/) to preview the exact JSON payload (`seo_score`, `seo_grade`, `issues`, `emails`, and `tech_stack`) returned by `POST /v1/batch/analyze`—no key required for previewing sample output.

## Step 1: Prepare Your Google Sheet

Create a Google Sheet (`Sheet1`) with a `url` column containing your target domains (for example, 100 prospect URLs), plus output columns:

`url | title | seo_score | seo_grade | issues_count | top_issues | emails | tech_stack`

## Step 2: Import the 5-Node n8n Workflow

1. Download [sitepulse_google_sheets_seo_leads.json](https://github.com/dzuy09/sitepulse-ai-kit/blob/main/n8n/sitepulse_google_sheets_seo_leads.json).
2. In n8n, click **Workflows → Import from File** and select the JSON file.
3. You will see 5 connected nodes:
   1. **Manual Trigger**
   2. **Google Sheets — Read Domains** (reads rows with the `url` column)
   3. **HTTP Request — SitePulse Batch Analyze** (`POST https://sitepulse-ai.p.rapidapi.com/v1/batch/analyze`)
   4. **Code — Flatten SEO & Leads** (extracts `url`, `title`, `seo_score`, `seo_grade`, `issues_count`, `top_issues`, `emails`, `tech_stack`)
   5. **Google Sheets — Write Results** (`appendOrUpdate` matching on `url`)

## Step 3: Set `RAPIDAPI_KEY` and Connect Google Sheets

1. Subscribe on [SitePulse AI on RapidAPI](https://rapidapi.com/dzuy09/api/sitepulse-ai) to get your API key.
2. Set `RAPIDAPI_KEY` in your n8n environment variables (`$env.RAPIDAPI_KEY`)—no credentials are hardcoded in the template.
3. Open both Google Sheets nodes, attach your Google Sheets OAuth2 credential, and select your spreadsheet ID.

## Step 4: Run 100 Domains into Google Sheets

Click **Execute Workflow**. Each row flows through `POST /v1/batch/analyze` with `"use_cache": true` and `"max_markdown_chars": 2000`, flattens into clean columns in the **Code** node, and writes `seo_score`, `seo_grade`, `issues_count`, `top_issues`, `emails`, and `tech_stack` straight back into your sheet.

## Choosing a Quota Plan for 100+ Domains

- **Basic (`$0/mo`):** 50 requests/month — great for testing your workflow on a 20–50 domain sample.
- **Pro (`$19/mo`):** 3,000 requests/month (60 req/min) — easily processes 100-domain sheets repeatedly for weekly SEO audits and outbound lead enrichment.

Check full quotas and upgrade options on [RapidAPI Pricing](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing).
