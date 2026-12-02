# Time MCP Setup

Run the official Time MCP server (`mcp-server-time==2026.11.27`) over stdio using `uvx`:

```json
{
  "mcpServers": {
    "time": {
      "command": "uvx",
      "args": ["mcp-server-time==2026.11.27"]
    }
  }
}
```

Optional CLI flags:
- `--local-timezone <IANA_TZ>` (e.g. `Asia/Tokyo`, `UTC`) to override host timezone detection.
- `--transport streamable-http` to serve HTTP on `127.0.0.1:3001` (configurable via `HOST` and `PORT`).
