# LINE Bot MCP Server Setup

## Requirements
- Node.js 22+
- A LINE Official Account with Messaging API enabled and a long-lived `CHANNEL_ACCESS_TOKEN`.

## Configuration (npx)
```json
{
  "mcpServers": {
    "line-bot": {
      "command": "npx",
      "args": ["-y", "@line/line-bot-mcp-server@0.3.0"],
      "env": {
        "NPM_CONFIG_IGNORE_SCRIPTS": "true",
        "CHANNEL_ACCESS_TOKEN": "YOUR_LINE_CHANNEL_ACCESS_TOKEN",
        "DESTINATION_USER_ID": "YOUR_LINE_DESTINATION_USER_ID"
      }
    }
  }
}
```

## Notes
- `DESTINATION_USER_ID` is optional if `userId` is passed per tool call.
- `create_rich_menu` uses Puppeteer/Chromium locally to render rich menu images.
