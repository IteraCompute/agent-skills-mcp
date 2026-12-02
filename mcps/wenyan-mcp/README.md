# Wenyan (文颜) MCP Server Setup

Run the pinned `@wenyan-md/mcp` server via `npx` or global npm install (Node.js required):

```bash
npm install -g @wenyan-md/mcp@2.0.5
```

Configure in your MCP client:

```json
{
  "mcpServers": {
    "wenyan-mcp": {
      "command": "npx",
      "args": ["-y", "@wenyan-md/mcp@2.0.5"],
      "env": {
        "WECHAT_APP_ID": "your_wechat_app_id",
        "WECHAT_APP_SECRET": "your_wechat_app_secret"
      }
    }
  }
}
```

### Prerequisites
- Add your machine's public IP to the WeChat Official Account (`微信公众号`) IP allowlist before publishing drafts.
- To use remote server mode instead of local WeChat credentials, pass `["-y", "@wenyan-md/mcp@2.0.5", "--server", "https://your-wenyan-server.example.com", "--api-key", "your_api_key"]`.
