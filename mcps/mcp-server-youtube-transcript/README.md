# YouTube Transcript MCP Server Setup

## Prerequisites
- Node.js 18+

## MCP Client Configuration
Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "youtube-transcript": {
      "command": "npx",
      "args": ["-y", "@kimtaeyoon83/mcp-server-youtube-transcript@0.1.1"]
    }
  }
}
```

## Optional Environment Variables
- `TWELVELABS_API_KEY`: Enables the `analyze_video` tool for direct `.mp4`/`.mov`/`.webm` video understanding via TwelveLabs Pegasus.
- `APIFY_TOKEN`: Optional fallback for `get_transcript` if YouTube rate-limits or blocks your IP.
