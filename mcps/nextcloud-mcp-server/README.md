# Nextcloud MCP Server Setup

Run `nextcloud-mcp-server` (pinned `0.235.0`) over stdio using `uvx` (install `uv` via `brew install uv` or `pip install uv`):

```json
{
  "mcpServers": {
    "nextcloud": {
      "command": "uvx",
      "args": ["nextcloud-mcp-server==0.235.0", "run", "--transport", "stdio"],
      "env": {
        "NEXTCLOUD_HOST": "https://your.nextcloud.instance.com",
        "NEXTCLOUD_USERNAME": "your-nextcloud-username",
        "NEXTCLOUD_PASSWORD": "your-nextcloud-app-password"
      }
    }
  }
}
```

## Notes
- Generate a dedicated **App Password** in Nextcloud under **Settings > Security > Devices & sessions** instead of using your primary login password.
- For HTTP/OAuth Login Flow v2 or semantic search, see `docs/configuration.md` or run the official container image.
