# Gemini MCP Tool Setup

1. Install and sign in to the **Antigravity CLI (`agy`)** (default backend) or **Gemini CLI (`gemini`)** for enterprise/API-key tiers.
2. Add `gemini-mcp-tool@1.1.8` to your MCP client:

```json
{
  "mcpServers": {
    "gemini-cli": {
      "command": "npx",
      "args": ["-y", "gemini-mcp-tool@1.1.8"],
      "env": {
        "GEMINI_MCP_BACKEND": "agy"
      }
    }
  }
}
```

## Optional Environment Variables
- `GEMINI_MCP_BACKEND`: `"agy"` (default) or `"gemini"` (for paid API key / Enterprise Gemini CLI users).
- `AGY_CLI_PATH` / `GEMINI_CLI_PATH`: Explicit binary path if not on your GUI client's `PATH`.
- `GEMINI_MCP_TIMEOUT`: Overall CLI timeout in minutes (default `45`).
