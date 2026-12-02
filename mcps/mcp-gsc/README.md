# Google Search Console MCP Server Setup

1. Enable the **Google Search Console API** in Google Cloud Console and create either a **Desktop OAuth client ID** (`client_secrets.json`) or a **Service Account** key (`service_account.json`).
2. Configure your MCP client with `uvx` (Python 3.11+ managed automatically):

```json
{
  "mcpServers": {
    "gscServer": {
      "command": "uvx",
      "args": ["mcp-search-console==0.4.2"],
      "env": {
        "GSC_OAUTH_CLIENT_SECRETS_FILE": "/path/to/client_secrets.json",
        "GSC_ALLOW_DESTRUCTIVE": "false"
      }
    }
  }
}
```

## Service Account Alternative
For headless automation, replace `GSC_OAUTH_CLIENT_SECRETS_FILE` with:
- `"GSC_CREDENTIALS_PATH": "/path/to/service_account.json"`
- `"GSC_SKIP_OAUTH": "true"`

Keep `GSC_ALLOW_DESTRUCTIVE` set to `"false"` unless you intentionally want `add_site`, `delete_site`, and destructive `manage_sitemaps` actions enabled.
