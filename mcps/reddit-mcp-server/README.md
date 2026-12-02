# Reddit MCP Server Setup

`reddit-mcp-server` (`2.0.3`) enables MCP clients to browse subreddits, read comment threads, search posts/users, and (with OAuth credentials) create, edit, or delete Reddit posts and comments.

## Configuration

For keyless read-only access (using the Arctic Shift archive), omit the credential env vars. For full OAuth read/write access, configure placeholder credentials below:

```json
{
  "mcpServers": {
    "reddit": {
      "command": "npx",
      "args": ["-y", "reddit-mcp-server@2.0.3"],
      "env": {
        "REDDIT_CLIENT_ID": "your-reddit-client-id",
        "REDDIT_CLIENT_SECRET": "your-reddit-client-secret",
        "REDDIT_USERNAME": "your-reddit-username",
        "REDDIT_PASSWORD": "your-reddit-password",
        "REDDIT_SAFE_MODE": "standard"
      }
    }
  }
}
```

## Notes

- `REDDIT_SAFE_MODE` defaults to `standard` (2s write delay + duplicate/cross-post checks). Set `REDDIT_BOT_DISCLOSURE=auto` to append bot disclosure footers.
- Note Reddit's public API/RSS sunset schedule documented in the upstream README.
