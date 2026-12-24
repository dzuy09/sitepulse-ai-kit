---
title: Build a Fast RAG URL Ingestion Pipeline Without Headless Browsers
published: false
description: Convert web pages into clean, chunk-ready Markdown in ~84–378 ms using Python and SitePulse AI API—no Playwright or Puppeteer containers required.
tags: ai, rag, python, webdev
---

When building a Retrieval-Augmented Generation (RAG) pipeline, scraping URLs is usually the slowest and most fragile step. Spinning up headless Chromium instances eats RAM, adds cold-start delays, and forces you to maintain browser containers just to pull readable text.

For most documentation pages, blogs, and company sites, you do not need a full browser—you just need clean Markdown with navigation chrome stripped out and predictable character limits.

In this guide, we will build a zero-dependency Python ingestion script using **SitePulse AI API** (`POST /v1/extract/markdown`), which runs without a headless browser (~84–378 ms verified latency on `example.com`).

## Prerequisites

1. A free RapidAPI key from [SitePulse AI on RapidAPI](https://rapidapi.com/dzuy09/api/sitepulse-ai) (the Basic tier includes 50 requests/month at $0/mo).
2. Python 3.9+ (uses only the standard library `urllib.request`).

Export your key in your shell:

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
```

## Step 1: Call `POST /v1/extract/markdown`

The endpoint accepts `use_cache`, `include_chrome`, and `max_chars` so you can control token budgets before chunking:

```python
import json
import os
import urllib.request

BASE_URL = "https://sitepulse-ai.p.rapidapi.com"
RAPIDAPI_HOST = "sitepulse-ai.p.rapidapi.com"


def fetch_markdown(url: str, max_chars: int = 10000) -> dict:
    payload = {
        "url": url,
        "use_cache": True,
        "include_chrome": False,
        "max_chars": max_chars,
    }
    req = urllib.request.Request(
        f"{BASE_URL}/v1/extract/markdown",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"],
            "X-RapidAPI-Host": RAPIDAPI_HOST,
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))
```

Setting `"include_chrome": false` removes boilerplate navigation/footer clutter, while `"use_cache": true` keeps repeat lookups fast.

## Step 2: Chunk Markdown for Vector Embeddings

Once you receive the Markdown string, split it into overlapping chunks ready for your embedding model:

```python
def chunk_text(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    if not text:
        return []
    chunks = []
    start = 0
    step = max(1, chunk_size - overlap)
    while start < len(text):
        chunks.append(text[start : start + chunk_size])
        start += step
    return chunks


if __name__ == "__main__":
    data = fetch_markdown("https://example.com")
    markdown = data.get("markdown") or data.get("content") or ""
    chunks = chunk_text(markdown)
    print(f"Extracted {len(markdown)} chars into {len(chunks)} chunk(s).")
```

## Scaling Beyond Prototyping

- **Basic ($0/mo):** 50 req/mo (1,000 req/hr) — great for testing and local scripts
- **Pro ($19/mo):** 3,000 req/mo (60 req/min) — solid for production RAG bots
- **Ultra ($49/mo):** 15,000 req/mo (120 req/min)
- **Mega ($99/mo):** 50,000 req/mo (300 req/min)

Grab a free key and test it live on [RapidAPI](https://rapidapi.com/dzuy09/api/sitepulse-ai) or check the [pricing page](https://rapidapi.com/dzuy09/api/sitepulse-ai/pricing).
