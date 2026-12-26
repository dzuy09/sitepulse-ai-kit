#!/usr/bin/env python3
"""SitePulse AI API — Zero-dependency CSV Batch Technical SEO & B2B Lead Enrichment."""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

BASE_URL = "https://sitepulse-ai.p.rapidapi.com"
RAPIDAPI_HOST = "sitepulse-ai.p.rapidapi.com"
ENDPOINT = "/v1/batch/analyze"

OUTPUT_COLUMNS = [
    "url",
    "status",
    "title",
    "seo_score",
    "seo_grade",
    "issues_count",
    "top_issues",
    "emails",
    "tech_stack",
    "word_count",
    "estimated_tokens",
]


def get_api_key() -> str:
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        print("Error: RAPIDAPI_KEY environment variable is not set.", file=sys.stderr)
        print("Get a free key at https://rapidapi.com/dzuy09/api/sitepulse-ai", file=sys.stderr)
        sys.exit(1)
    return key


def normalize_url(raw: str) -> str:
    val = raw.strip()
    if not val:
        return ""
    if not val.startswith(("http://", "https://")):
        return f"https://{val}"
    return val


def load_urls_from_csv(path: str, column: str = "url") -> List[str]:
    if not os.path.isfile(path):
        print(f"Error: Input CSV not found: {path}", file=sys.stderr)
        sys.exit(1)

    with open(path, mode="r", encoding="utf-8-sig", newline="") as f:
        rows = [row for row in csv.reader(f) if any(cell.strip() for cell in row)]

    if not rows:
        return []

    first_row = [cell.strip() for cell in rows[0]]
    lowered = [cell.lower() for cell in first_row]
    col_target = column.strip().lower()

    if col_target in lowered:
        col_idx = lowered.index(col_target)
        data_rows = rows[1:]
    else:
        col_idx = 0
        # Skip header row if first cell does not look like a URL
        first_cell = first_row[0].lower() if first_row else ""
        if first_cell.startswith(("http://", "https://")):
            data_rows = rows
        else:
            data_rows = rows[1:]

    urls: List[str] = []
    for row in data_rows:
        if col_idx < len(row):
            url = normalize_url(row[col_idx])
            if url:
                urls.append(url)
    return urls


def post_batch(
    urls: List[str],
    api_key: str,
    max_markdown_chars: int = 2000,
    timeout: int = 60,
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    payload = {
        "urls": urls,
        "use_cache": True,
        "max_markdown_chars": max_markdown_chars,
    }
    req = urllib.request.Request(
        f"{BASE_URL}{ENDPOINT}",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list):
                return {"results": data}, None
            if isinstance(data, dict):
                return data, None
            return None, "unexpected_response_type"
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace").strip()
        short_detail = detail[:200] if detail else exc.reason
        print(f"  [HTTP {exc.code}] Batch failed: {short_detail}", file=sys.stderr)
        return None, f"http_{exc.code}"
    except urllib.error.URLError as exc:
        print(f"  [Network Error] Batch failed: {exc.reason}", file=sys.stderr)
        return None, "network_error"
    except (TimeoutError, json.JSONDecodeError) as exc:
        print(f"  [Error] Batch failed: {exc}", file=sys.stderr)
        return None, "request_error"


def _join_items(value: Any, limit: Optional[int] = None) -> str:
    if not value:
        return ""
    if isinstance(value, str):
        return value.strip()
    if not isinstance(value, list):
        return str(value)

    parts: List[str] = []
    for entry in value:
        if isinstance(entry, dict):
            text = (
                entry.get("message")
                or entry.get("title")
                or entry.get("name")
                or entry.get("issue")
                or entry.get("code")
                or json.dumps(entry)
            )
            parts.append(str(text).strip())
        elif entry is not None:
            parts.append(str(entry).strip())
        if limit is not None and len(parts) >= limit:
            break
    return "; ".join(p for p in parts if p)


def extract_row(item: Dict[str, Any], fallback_url: str) -> Dict[str, Any]:
    seo = item.get("seo") if isinstance(item.get("seo"), dict) else {}
    leads = item.get("leads") if isinstance(item.get("leads"), dict) else {}
    if not leads and isinstance(item.get("lead"), dict):
        leads = item["lead"]
    if not leads and isinstance(item.get("enrichment"), dict):
        leads = item["enrichment"]
    meta = item.get("metadata") if isinstance(item.get("metadata"), dict) else {}

    url = item.get("url") or fallback_url
    error_msg = item.get("error")
    if error_msg:
        status = f"error: {error_msg}"
    else:
        status = item.get("status") or item.get("status_code") or ("ok" if item.get("ok", True) else "error")

    title = (
        item.get("title")
        or meta.get("title")
        or seo.get("title")
        or leads.get("company_name")
        or ""
    )

    seo_score = seo.get("score")
    if seo_score is None:
        seo_score = item.get("seo_score", "")

    seo_grade = seo.get("grade") or item.get("seo_grade") or ""

    raw_issues = seo.get("issues") if seo.get("issues") is not None else item.get("issues", [])
    issues_count = seo.get("issues_count")
    if issues_count is None:
        issues_count = item.get("issues_count")
    if issues_count is None:
        issues_count = len(raw_issues) if isinstance(raw_issues, list) else 0

    top_issues = _join_items(raw_issues, limit=3)

    raw_emails = (
        leads.get("emails")
        or leads.get("contact_emails")
        or item.get("emails")
        or []
    )
    emails = _join_items(raw_emails)

    raw_tech = (
        leads.get("tech_stack")
        or leads.get("technologies")
        or item.get("tech_stack")
        or item.get("technologies")
        or []
    )
    tech_stack = _join_items(raw_tech)

    markdown_text = str(item.get("markdown") or item.get("content") or "")
    word_count = item.get("word_count")
    if word_count is None:
        word_count = meta.get("word_count")
    if word_count is None:
        word_count = len(markdown_text.split()) if markdown_text else 0

    estimated_tokens = item.get("estimated_tokens")
    if estimated_tokens is None:
        estimated_tokens = meta.get("estimated_tokens")
    if estimated_tokens is None:
        estimated_tokens = max(1, len(markdown_text) // 4) if markdown_text else 0

    return {
        "url": url,
        "status": status,
        "title": title,
        "seo_score": seo_score,
        "seo_grade": seo_grade,
        "issues_count": issues_count,
        "top_issues": top_issues,
        "emails": emails,
        "tech_stack": tech_stack,
        "word_count": word_count,
        "estimated_tokens": estimated_tokens,
    }


def error_row(url: str, status: str) -> Dict[str, Any]:
    row = {col: "" for col in OUTPUT_COLUMNS}
    row["url"] = url
    row["status"] = status
    return row


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch-audit URLs from a CSV for Technical SEO and B2B Lead Enrichment via SitePulse AI."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="examples/sample_domains.csv",
        help="Path to input CSV file (default: examples/sample_domains.csv)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="seo_leads_report.csv",
        help="Path to output CSV file (default: seo_leads_report.csv)",
    )
    parser.add_argument(
        "-c",
        "--column",
        default="url",
        help="CSV column name containing target URLs (default: url, falls back to 1st column)",
    )
    parser.add_argument(
        "-b",
        "--batch-size",
        type=int,
        default=5,
        help="Number of URLs per /v1/batch/analyze request (default: 5)",
    )
    parser.add_argument(
        "--max-markdown-chars",
        type=int,
        default=2000,
        help="Max markdown chars per URL returned by the API (default: 2000)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    api_key = get_api_key()
    urls = load_urls_from_csv(args.input, column=args.column)

    if not urls:
        print(f"No URLs found in {args.input}. Exiting.", file=sys.stderr)
        sys.exit(1)

    batch_size = max(1, args.batch_size)
    total = len(urls)
    total_batches = (total + batch_size - 1) // batch_size

    print(f"Loaded {total} URL(s) from {args.input}")
    print(f"Processing in {total_batches} batch(es) of up to {batch_size} URL(s)...\n")

    output_rows: List[Dict[str, Any]] = []
    ok_count = 0
    err_count = 0

    for idx in range(0, total, batch_size):
        batch = urls[idx : idx + batch_size]
        batch_num = (idx // batch_size) + 1
        print(f"[{batch_num}/{total_batches}] Analyzing {len(batch)} URL(s)...")

        data, err_status = post_batch(
            batch,
            api_key=api_key,
            max_markdown_chars=args.max_markdown_chars,
        )

        if err_status or data is None:
            for u in batch:
                output_rows.append(error_row(u, err_status or "error"))
                err_count += 1
            continue

        items = data.get("results") or data.get("items") or data.get("data") or []
        if not isinstance(items, list):
            items = []

        by_url: Dict[str, Dict[str, Any]] = {}
        for item in items:
            if isinstance(item, dict) and item.get("url"):
                by_url[str(item["url"])] = item

        for i, u in enumerate(batch):
            item = by_url.get(u)
            if item is None and i < len(items) and isinstance(items[i], dict):
                item = items[i]

            if item is None:
                output_rows.append(error_row(u, "missing_in_response"))
                err_count += 1
                continue

            row = extract_row(item, u)
            output_rows.append(row)
            if str(row["status"]).startswith("error"):
                err_count += 1
            else:
                ok_count += 1

    out_dir = os.path.dirname(os.path.abspath(args.output))
    if out_dir and not os.path.exists(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    with open(args.output, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(output_rows)

    print(f"\nDone! Wrote {len(output_rows)} row(s) to {args.output}")
    print(f"Summary: {ok_count} succeeded, {err_count} failed.")


if __name__ == "__main__":
    main()