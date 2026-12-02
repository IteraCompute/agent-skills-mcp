# MCP Reddit Server Setup

This server provides read-only tools (`fetch_reddit_hot_threads` and `fetch_reddit_post_content`) to browse Reddit subreddits, posts, and comment trees over stdio.

## Prerequisites
- Python >= 3.11 and [`uv`](https://docs.astral.sh/uv/) (`uvx`).
- Optional: Reddit OAuth credentials (`REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_REFRESH_TOKEN`) if higher rate limits or authenticated access are needed.

## Installation & Configuration
Add the pinned configuration to your MCP client (`claude_desktop_config.json` or `.mcp.json`):

```json
{
  "mcpServers": {
    "mcp-reddit": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/adhikasp/mcp-reddit.git@5dcae6742a5246a33dee6da2ad77e7b703715491",
        "mcp-reddit"
      ],
      "env": {
        "REDDIT_CLIENT_ID": "your_reddit_client_id",
        "REDDIT_CLIENT_SECRET": "your_reddit_client_secret",
        "REDDIT_REFRESH_TOKEN": "your_reddit_refresh_token"
      }
    }
  }
}
```

Remove the `env` keys if running with unauthenticated public access.
