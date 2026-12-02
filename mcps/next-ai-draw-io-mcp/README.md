# Next AI Draw.io MCP Setup

Requires Node.js `>=18`. Run the published stdio MCP server (`@next-ai-drawio/mcp-server@0.4.15`):

```json
{
  "mcpServers": {
    "drawio": {
      "command": "npx",
      "args": ["-y", "@next-ai-drawio/mcp-server@0.4.15"],
      "env": {
        "PORT": "6002",
        "DRAWIO_DATA_DIR": "~/.next-ai-drawio"
      }
    }
  }
}
```

Notes:
- Starts a local HTTP preview server on `127.0.0.1:6002` (auto-increments up to `6020` if occupied) and bundles draw.io offline.
- Set `"BROWSER": "none"` in `env` for headless/SSH environments, or `"DRAWIO_DATA_DIR": "off"` to disable saving diagram history.
