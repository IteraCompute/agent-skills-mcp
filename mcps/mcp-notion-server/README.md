# Notion MCP Server Setup

1. Create an internal integration in the Notion integrations dashboard, grant only required capabilities (read/insert/update content), and share target pages/databases with the connection.
2. Requires Node.js `>=22`. Configure your MCP client with `@suekou/mcp-notion-server@2.0.2`:

```json
{
  "mcpServers": {
    "notion": {
      "command": "npx",
      "args": ["-y", "@suekou/mcp-notion-server@2.0.2"],
      "env": {
        "NOTION_API_TOKEN": "your-notion-integration-token"
      }
    }
  }
}
```

Optional: pass `--enabledTools` to restrict exposed tools or set `NOTION_MARKDOWN_CONVERSION=true`.
