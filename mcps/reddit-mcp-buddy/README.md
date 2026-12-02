# Reddit MCP Buddy Setup

Reddit MCP server (`reddit-mcp-buddy@1.3.0`) for browsing subreddits, searching posts, analyzing user activity, and optional opt-in posting.

## Important Requirement

You must already hold **approved Reddit API credentials** (`REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`). Reddit stopped accepting new public API requests on 2026-10-31 and ended RSS feeds on 2026-11-13; this server cannot register or approve an app for you.

## Stdio Configuration (`npx`)

```json
{
  "mcpServers": {
    "reddit": {
      "command": "npx",
      "args": ["-y", "reddit-mcp-buddy@1.3.0"],
      "env": {
        "REDDIT_CLIENT_ID": "your_client_id",
        "REDDIT_CLIENT_SECRET": "your_client_secret",
        "REDDIT_BUDDY_NSFW": "ask"
      }
    }
  }
}
```

## Optional User Auth & Posting

- For user-mode rate limits, add `REDDIT_REFRESH_TOKEN` (from `npx -y reddit-mcp-buddy@1.3.0 --oauth`) or `REDDIT_USERNAME` + `REDDIT_PASSWORD`.
- Write tools (`create_post`, `add_comment`, `subreddit_rules`) are off by default and stdio-only; enable with `"REDDIT_BUDDY_WRITE": "true"`.
