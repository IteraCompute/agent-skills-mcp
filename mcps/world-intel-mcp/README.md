# World Intelligence MCP Server Setup

`world-intel-mcp` (v0.11.0) exposes 160 real-time global intelligence tools, 29 research prompts, and 3 guide resources over stdio. Most data sources require no API keys.

## Configuration (`uvx` Pinned Version)

```json
{
  "mcpServers": {
    "world-intel-mcp": {
      "command": "uvx",
      "args": ["world-intel-mcp==0.11.0"],
      "env": {
        "FRED_API_KEY": "YOUR_OPTIONAL_FRED_API_KEY"
      }
    }
  }
}
```

## Optional Environment Variables
- `FRED_API_KEY`, `EIA_API_KEY`, `NASA_FIRMS_API_KEY`, `CLOUDFLARE_API_TOKEN`, `UCDP_ACCESS_TOKEN`, `ACLED_EMAIL` / `ACLED_PASSWORD`, `OPENSKY_CLIENT_ID` / `OPENSKY_CLIENT_SECRET`, `TOMTOM_API_KEY`, `WINDY_API_KEY` (all optional; only needed for their respective gated feeds).
- `WORLD_INTEL_CACHE_DB`: Override SQLite cache/history DB path (defaults to `~/.cache/world-intel-mcp/cache.db`).
