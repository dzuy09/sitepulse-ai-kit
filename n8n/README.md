# SitePulse AI — n8n Workflow

Import [sitepulse_rag_seo_leads_workflow.json](./sitepulse_rag_seo_leads_workflow.json) into n8n to run **URL-to-Markdown + Technical SEO Audit + B2B Lead Enrichment** in a single `POST /v1/batch/analyze` request.

## Available Templates

- **[sitepulse_rag_seo_leads_workflow.json](./sitepulse_rag_seo_leads_workflow.json):** Minimal 3-node workflow for quick URL batch analysis (`Manual Trigger → Set Target URLs → SitePulse Batch Analyze`).
- **[sitepulse_google_sheets_seo_leads.json](./sitepulse_google_sheets_seo_leads.json):** End-to-end 5-node **Google Sheets → SitePulse AI → Google Sheets** template that reads a `url` column, enriches SEO scores, issues, emails, and tech stacks, and writes results back to your sheet.

## Setup Steps

1. **Get an API key:** Subscribe to the free Basic plan ($0/mo, 50 req/mo) on [RapidAPI](https://rapidapi.com/dzuy09/api/sitepulse-ai).
2. **Set `RAPIDAPI_KEY` in n8n:** Add `RAPIDAPI_KEY` to your n8n environment variables (or replace `{{ $env.RAPIDAPI_KEY }}` in the **SitePulse Batch Analyze** HTTP Request node headers if testing locally).
3. **Import workflow:** In n8n, open **Workflows → Import from File** and select `sitepulse_rag_seo_leads_workflow.json`.
4. **Customize URLs:** Edit the **Set Target URLs** node to pass your list of target domains, or swap **Manual Trigger** for a Webhook, Schedule, or Google Sheets trigger.
5. **Run:** Click **Execute Workflow** to inspect the structured JSON output from `https://sitepulse-ai.p.rapidapi.com/v1/batch/analyze`.

## Scaling Up

Need higher volume for daily lead enrichment or SEO monitoring?
- **Pro (`$19/mo`)**: 3,000 req/mo, 60 req/min
- **Ultra (`$49/mo`)**: 15,000 req/mo, 120 req/min
- **Mega (`$99/mo`)**: 50,000 req/mo, 300 req/min

[Compare plans on RapidAPI →](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing)
