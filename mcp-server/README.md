# SitePulse AI MCP Server

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-dzuy09-sitepulse-ai-kit-d78449ae/badge.svg)](https://www.tensorblock.co/mcp/servers/github-dzuy09-sitepulse-ai-kit-d78449ae)

Zero-dependency Python 3 stdio MCP server exposing all 4 SitePulse AI capabilities to AI coding assistants and desktop agents:

- `extract_markdown` → `POST /v1/extract/markdown`
- `seo_audit` → `POST /v1/seo/audit`
- `enrich_leads` → `POST /v1/leads/enrich`
- `batch_analyze` → `POST /v1/batch/analyze`

Get a free RapidAPI key (50 req/mo free) at [rapidapi.com/dzuy09/api/sitepulse-ai](https://rapidapi.com/dzuy09/api/sitepulse-ai).

---

## Quick Test (Local)

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python mcp-server/sitepulse_mcp.py
```

---

## Copy-Paste MCP Configuration

Replace `/ABSOLUTE/PATH/TO/sitepulse-ai-kit/mcp-server/sitepulse_mcp.py` with your local path and set `RAPIDAPI_KEY`.

### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "sitepulse-ai": {
      "command": "python",
      "args": ["/ABSOLUTE/PATH/TO/sitepulse-ai-kit/mcp-server/sitepulse_mcp.py"],
      "env": {
        "RAPIDAPI_KEY": "your_rapidapi_key_here"
      }
    }
  }
}
```

### Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "sitepulse-ai": {
      "command": "python",
      "args": ["/ABSOLUTE/PATH/TO/sitepulse-ai-kit/mcp-server/sitepulse_mcp.py"],
      "env": {
        "RAPIDAPI_KEY": "your_rapidapi_key_here"
      }
    }
  }
}
```

### Antigravity (`mcp_config.json`)

```json
{
  "mcpServers": {
    "sitepulse-ai": {
      "command": "python",
      "args": ["/ABSOLUTE/PATH/TO/sitepulse-ai-kit/mcp-server/sitepulse_mcp.py"],
      "env": {
        "RAPIDAPI_KEY": "your_rapidapi_key_here"
      }
    }
  }
}
```
