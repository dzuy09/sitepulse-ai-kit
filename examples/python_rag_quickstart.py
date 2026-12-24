#!/usr/bin/env python3
"""SitePulse AI API — Zero-dependency Python 3 quickstart & RAG chunking preview."""

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List

BASE_URL = "https://sitepulse-ai.p.rapidapi.com"
RAPIDAPI_HOST = "sitepulse-ai.p.rapidapi.com"


def get_api_key() -> str:
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        print("Error: Set RAPIDAPI_KEY environment variable first.", file=sys.stderr)
        print("Get a free key at https://rapidapi.com/dzuy09/api/sitepulse-ai", file=sys.stderr)
        sys.exit(1)
    return key


def post_json(path: str, payload: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    url = f"{BASE_URL}{path}"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} on {path}: {detail}") from exc


def chunk_markdown(text: str, chunk_size: int = 800, overlap: int = 100) -> List[str]:
    """Split extracted markdown into overlapping chunks ready for vector embedding."""
    if not text:
        return []
    chunks: List[str] = []
    start = 0
    step = max(1, chunk_size - overlap)
    while start < len(text):
        chunks.append(text[start : start + chunk_size])
        start += step
    return chunks


def main() -> None:
    api_key = get_api_key()
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"

    print(f"Target URL: {target_url}\n")

    # 1. URL-to-Markdown + RAG chunking preview
    md_resp = post_json(
        "/v1/extract/markdown",
        {
            "url": target_url,
            "use_cache": True,
            "include_chrome": False,
            "max_chars": 10000,
        },
        api_key,
    )
    markdown_text = md_resp.get("markdown") or md_resp.get("content") or json.dumps(md_resp)
    chunks = chunk_markdown(str(markdown_text))
    print("[1/4] POST /v1/extract/markdown -> keys:", list(md_resp.keys()))
    print(f"      Extracted {len(str(markdown_text))} chars -> {len(chunks)} RAG chunk(s)")
    if chunks:
        print(f"      Chunk 0 preview: {chunks[0][:140]!r}\n")

    # 2. 0-100 Technical SEO Audit
    seo_resp = post_json(
        "/v1/seo/audit",
        {"url": target_url, "use_cache": True},
        api_key,
    )
    print("[2/4] POST /v1/seo/audit -> keys:", list(seo_resp.keys()))
    print(f"      Preview: {json.dumps(seo_resp)[:240]}\n")

    # 3. B2B Lead & Tech Stack Enrichment
    lead_resp = post_json(
        "/v1/leads/enrich",
        {"url": target_url, "use_cache": True},
        api_key,
    )
    print("[3/4] POST /v1/leads/enrich -> keys:", list(lead_resp.keys()))
    print(f"      Preview: {json.dumps(lead_resp)[:240]}\n")

    # 4. Batch URL Analysis
    batch_resp = post_json(
        "/v1/batch/analyze",
        {
            "urls": [target_url],
            "use_cache": True,
            "max_markdown_chars": 5000,
        },
        api_key,
    )
    print("[4/4] POST /v1/batch/analyze -> keys:", list(batch_resp.keys()))
    print(f"      Preview: {json.dumps(batch_resp)[:240]}")


if __name__ == "__main__":
    main()
