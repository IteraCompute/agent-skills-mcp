# Apify MCP Server (`@apify/actors-mcp-server` v0.23.0)

## Prerequisites
- Node.js `>= 22.0.0`
- An Apify API token from [Apify Console](https://console.apify.com/settings/integrations) (optional for read-only Store/docs search; required to run Actors).

## Stdio Configuration (Pinned)
```json
{
  "mcpServers": {
    "apify-mcp-server": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server@0.23.0"],
      "env": {
        "APIFY_TOKEN": "<YOUR_APIFY_TOKEN>",
        "TELEMETRY_ENABLED": "false"
      }
    }
  }
}
```

## Notes
- You can pass `--tools actors,docs,apify/web-search,apify/web-fetch` (or `TOOLS` env var) to restrict loaded tools.
- Telemetry (Segment and Sentry) is enabled by default; set `TELEMETRY_ENABLED=false` or `--telemetry-enabled=false` to opt out.
