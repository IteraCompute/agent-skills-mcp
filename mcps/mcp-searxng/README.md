# SearXNG MCP Server Setup

Requires Node.js `>=22` and a running SearXNG instance with JSON output enabled.

```json
{
  "mcpServers": {
    "searxng": {
      "command": "npx",
      "args": ["-y", "mcp-searxng@2.12.0"],
      "env": {
        "SEARXNG_URL": "https://your-searxng-instance.example.com"
      }
    }
  }
}
```

Or run via Docker:

```bash
docker run -i --rm -e SEARXNG_URL=https://your-searxng-instance.example.com isokoliuk/mcp-searxng:2.12.0
```

Leave `MCP_HTTP_PORT` unset for local STDIO transport.
