# WeRead MCP Server Setup

Run the WeRead MCP server via `npx` using Node.js 16+:

```json
{
  "mcpServers": {
    "mcp-server-weread": {
      "command": "npx",
      "args": ["-y", "mcp-server-weread@0.2.2"],
      "env": {
        "WEREAD_COOKIE": "YOUR_WEREAD_COOKIE"
      }
    }
  }
}
```

## Authentication
- **Direct Cookie (Recommended)**: Log into `https://weread.qq.com/` in your browser, copy the `Cookie` request header from DevTools, and set `WEREAD_COOKIE`.
- **CookieCloud (Optional)**: Instead of `WEREAD_COOKIE`, you may set `CC_URL`, `CC_ID`, and `CC_PASSWORD` pointing to your self-hosted CookieCloud instance.

## Available Tools
- `get_bookshelf`: List bookshelf books and reading statistics.
- `search_books`: Search bookshelf titles, authors, categories, or lists.
- `get_book_notes_and_highlights`: Retrieve highlights and notes organized by chapter.
- `get_book_best_reviews`: Fetch top book reviews.
