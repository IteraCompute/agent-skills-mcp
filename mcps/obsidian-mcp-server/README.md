# Obsidian MCP Server Setup Guide

Read, write, search, and surgically edit Obsidian vault notes, headings, tags, and frontmatter via the Obsidian Local REST API plugin (`v3.9.0`).

## Prerequisites

1. Install and enable the **Local REST API** plugin (`v4.0.0+`) inside Obsidian.
2. Copy the API key from **Settings -> Community Plugins -> Local REST API**.
3. Enable **Non-encrypted (HTTP) Server** (`http://127.0.0.1:27123`) or set `OBSIDIAN_BASE_URL=https://127.0.0.1:27124` (with `OBSIDIAN_VERIFY_SSL=false` for its self-signed local cert).
4. Node.js 24+ (or Bun 1.4.4+).

## MCP Client Configuration

```json
{
  "mcpServers": {
    "obsidian-mcp-server": {
      "command": "npx",
      "args": ["-y", "obsidian-mcp-server@3.9.0"],
      "env": {
        "OBSIDIAN_API_KEY": "<your-obsidian-local-rest-api-key>",
        "OBSIDIAN_BASE_URL": "http://127.0.0.1:27123"
      }
    }
  }
}
```

## Security & Scope Controls
- `OBSIDIAN_READ_ONLY=true`: Disables all write and delete tools.
- `OBSIDIAN_READ_PATHS`, `OBSIDIAN_WRITE_PATHS`, `OBSIDIAN_DENY_PATHS`: Comma-separated vault folder allow/deny lists.
- `OBSIDIAN_ENABLE_COMMANDS=false`: Keeps Obsidian command-palette execution disabled by default.
