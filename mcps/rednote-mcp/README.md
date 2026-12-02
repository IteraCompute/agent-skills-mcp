# RedNote MCP Server Setup

`rednote-mcp` (v0.2.3) provides MCP tools to search Xiaohongshu (RedNote) notes and read note content and comments via Playwright.

## Prerequisites

Install Playwright's Chromium browser before first use:

```bash
npx playwright install chromium
npx rednote-mcp@0.2.3 init
```

The `init` command opens a browser window for manual login and saves cookies locally to `~/.mcp/rednote/cookies.json`.

## MCP Client Configuration (`npx` Pinned Version)

```json
{
  "mcpServers": {
    "rednote-mcp": {
      "command": "npx",
      "args": ["-y", "rednote-mcp@0.2.3", "--stdio"]
    }
  }
}
```

## Notes
- Keep `~/.mcp/rednote/cookies.json` private as it holds your Xiaohongshu session cookies.
