# Acemcp Node.js MCP Server Setup

`acemcp-node` (`0.1.8`) provides the `search_context` tool for incremental codebase indexing and semantic code search across Windows, macOS, Linux, and WSL paths.

## Prerequisites

- Node.js >= 18.0.0
- A semantic indexing backend URL (`BASE_URL`) and access token (`TOKEN`)

## Configuration

Add the server to your MCP client configuration (replace placeholder URL and token, or configure them in `~/.acemcp/settings.toml`):

```json
{
  "mcpServers": {
    "acemcp": {
      "command": "npx",
      "args": [
        "-y",
        "acemcp-node@0.1.8",
        "--base-url",
        "https://your-indexing-api.example.com",
        "--token",
        "your-acemcp-api-token"
      ]
    }
  }
}
```

## Notes

- Omit `--web-port` unless you need the local Express management UI, as `--web-port` binds `0.0.0.0`.
- Indexed files are filtered by `.gitignore` and `EXCLUDE_PATTERNS` before upload to `BASE_URL`.
