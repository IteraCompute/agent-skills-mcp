# SEC EDGAR MCP Setup

`sec-edgar-mcp` (`1.1.0`) provides MCP tools for CIK lookup, 10-K/10-Q/8-K filings, XBRL financial statements, and Form 3/4/5 insider trading data.

## Prerequisites

- Python 3.11+ (or `uv`/`uvx`, or Docker)
- A valid `SEC_EDGAR_USER_AGENT` in `"First Last (email@domain.com)"` format as required by the SEC.

## Quick Start (`uvx`)

```json
{
  "mcpServers": {
    "sec-edgar-mcp": {
      "command": "uvx",
      "args": ["sec-edgar-mcp==1.1.0"],
      "env": {
        "SEC_EDGAR_USER_AGENT": "Your Name (your@email.com)"
      }
    }
  }
}
```

## Alternative Installation (`pip`)

```bash
pip install "sec-edgar-mcp==1.1.0"
```

Run over stdio with `sec-edgar-mcp`, or for private-network HTTP use `python -m sec_edgar_mcp.server --transport streamable-http --port 9870`.
