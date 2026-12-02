# Meta Ads MCP Server Setup

Run locally via `uvx` or `pip` using your own Meta Developer App access token:

```bash
pip install meta-ads-mcp==1.0.128
```

Configure in your MCP client:

```json
{
  "mcpServers": {
    "meta-ads": {
      "command": "uvx",
      "args": ["meta-ads-mcp==1.0.128"],
      "env": {
        "META_ACCESS_TOKEN": "your_meta_access_token"
      }
    }
  }
}
```

### Authentication Notes
- Set `META_ACCESS_TOKEN` from your own Meta Developer App for direct local authentication.
- Alternatively, set `META_APP_ID` (and optionally `META_APP_SECRET`) to use the local OAuth callback flow.
- A hosted remote endpoint is also offered by Pipeboard (`https://meta-ads.mcp.pipeboard.co/`), though local `uvx` keeps tokens on your own machine.
