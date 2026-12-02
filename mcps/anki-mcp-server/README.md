# Anki MCP Server Setup

Requires Node.js 22.12.0+ and Anki Desktop with the AnkiConnect plugin installed.

```json
{
  "mcpServers": {
    "anki-mcp": {
      "command": "npx",
      "args": ["-y", "@ankimcp/anki-mcp-server@0.28.0", "--stdio"],
      "env": {
        "ANKI_CONNECT_URL": "http://localhost:8765"
      }
    }
  }
}
```

> **Note**: The `--stdio` flag is required for STDIO MCP clients (otherwise the CLI defaults to HTTP mode).

## Optional Environment Variables
- `ANKI_CONNECT_API_KEY`: API key if enabled in AnkiConnect.
- `READ_ONLY`: Set to `true` to restrict to read-only operations.
- `DISABLED_TOOLS`: Comma-separated tool names or prefixes (e.g. `gui*,sync,deleteNotes`) to disable.
- `MEDIA_IMPORT_DIR`: Restrict local media file imports to a specific directory.
