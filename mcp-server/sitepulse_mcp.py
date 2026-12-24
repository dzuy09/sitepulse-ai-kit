#!/usr/bin/env python3
"""Zero-dependency MCP stdio server for SitePulse AI API (RapidAPI).

Exposes 4 tools over JSON-RPC 2.0 stdio:
  - extract_markdown
  - seo_audit
  - enrich_leads
  - batch_analyze
"""

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

BASE_URL = "https://sitepulse-ai.p.rapidapi.com"
RAPIDAPI_HOST = "sitepulse-ai.p.rapidapi.com"
PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "sitepulse-ai-mcp", "version": "1.0.0"}

TOOLS: List[Dict[str, Any]] = [
    {
        "name": "extract_markdown",
        "description": "Extract clean LLM/RAG-ready Markdown from a URL without a headless browser.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Target webpage URL (https://...)"},
                "use_cache": {"type": "boolean", "default": True},
                "include_chrome": {"type": "boolean", "default": False},
                "max_chars": {"type": "integer", "default": 10000},
            },
            "required": ["url"],
        },
    },
    {
        "name": "seo_audit",
        "description": "Run a 0-100 Technical SEO audit on a URL.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Target webpage URL (https://...)"},
                "use_cache": {"type": "boolean", "default": True},
            },
            "required": ["url"],
        },
    },
    {
        "name": "enrich_leads",
        "description": "Extract B2B lead intelligence and detected tech stack from a URL.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Target company website URL (https://...)"},
                "use_cache": {"type": "boolean", "default": True},
            },
            "required": ["url"],
        },
    },
    {
        "name": "batch_analyze",
        "description": "Analyze multiple URLs in one request (markdown + SEO + lead enrichment).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of URLs to analyze",
                },
                "use_cache": {"type": "boolean", "default": True},
                "max_markdown_chars": {"type": "integer", "default": 5000},
            },
            "required": ["urls"],
        },
    },
]

TOOL_ENDPOINTS = {
    "extract_markdown": "/v1/extract/markdown",
    "seo_audit": "/v1/seo/audit",
    "enrich_leads": "/v1/leads/enrich",
    "batch_analyze": "/v1/batch/analyze",
}


def call_sitepulse(path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "RAPIDAPI_KEY environment variable is not set. "
            "Get a free key at https://rapidapi.com/dzuy09/api/sitepulse-ai"
        )

    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"SitePulse API HTTP {exc.code}: {body}") from exc


def build_payload(tool_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    if tool_name == "extract_markdown":
        return {
            "url": args["url"],
            "use_cache": bool(args.get("use_cache", True)),
            "include_chrome": bool(args.get("include_chrome", False)),
            "max_chars": int(args.get("max_chars", 10000)),
        }
    if tool_name in ("seo_audit", "enrich_leads"):
        return {
            "url": args["url"],
            "use_cache": bool(args.get("use_cache", True)),
        }
    if tool_name == "batch_analyze":
        return {
            "urls": list(args["urls"]),
            "use_cache": bool(args.get("use_cache", True)),
            "max_markdown_chars": int(args.get("max_markdown_chars", 5000)),
        }
    raise ValueError(f"Unknown tool: {tool_name}")


def send_response(req_id: Any, result: Optional[Dict[str, Any]] = None, error: Optional[Dict[str, Any]] = None) -> None:
    msg: Dict[str, Any] = {"jsonrpc": "2.0", "id": req_id}
    if error is not None:
        msg["error"] = error
    else:
        msg["result"] = result if result is not None else {}
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def handle_message(msg: Dict[str, Any]) -> None:
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    # Notifications have no id and expect no response
    if req_id is None:
        return

    if method == "initialize":
        send_response(
            req_id,
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        )
        return

    if method == "ping":
        send_response(req_id, {})
        return

    if method == "tools/list":
        send_response(req_id, {"tools": TOOLS})
        return

    if method == "tools/call":
        name = params.get("name", "")
        arguments = params.get("arguments") or {}
        if name not in TOOL_ENDPOINTS:
            send_response(
                req_id,
                error={"code": -32601, "message": f"Unknown tool: {name}"},
            )
            return
        try:
            payload = build_payload(name, arguments)
            data = call_sitepulse(TOOL_ENDPOINTS[name], payload)
            send_response(
                req_id,
                {
                    "content": [
                        {"type": "text", "text": json.dumps(data, indent=2)}
                    ],
                    "isError": False,
                },
            )
        except Exception as exc:  # noqa: BLE001
            send_response(
                req_id,
                {
                    "content": [{"type": "text", "text": f"Error: {exc}"}],
                    "isError": True,
                },
            )
        return

    send_response(req_id, error={"code": -32601, "message": f"Method not found: {method}"})


def main() -> None:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            sys.stderr.write(f"Invalid JSON input: {exc}\n")
            continue
        if isinstance(msg, dict):
            handle_message(msg)


if __name__ == "__main__":
    main()
