# YouTube MCP Server Setup

## Prerequisites
- Node.js 18+
- A Google Cloud YouTube Data API v3 key (`YOUTUBE_API_KEY`).

## MCP Client Configuration
Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "youtube": {
      "command": "npx",
      "args": ["-y", "zubeid-youtube-mcp-server@1.0.2"],
      "env": {
        "YOUTUBE_API_KEY": "your-youtube-api-key",
        "YOUTUBE_TRANSCRIPT_LANG": "en"
      }
    }
  }
}
```

## Optional Quota Rotation
Set `YOUTUBE_API_KEY2` and `YOUTUBE_API_KEY3` in `env` to automatically fall back across API keys if a quota limit is reached.
