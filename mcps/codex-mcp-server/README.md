# Codex MCP Server Setup

## Prerequisites
- Node.js 18+
- OpenAI Codex CLI (`v0.75.0+`): `npm i -g @openai/codex@latest` (or `brew install codex`)
- Authenticate Codex CLI: `codex login --api-key "your-openai-api-key"`

## MCP Client Configuration
Add to your MCP client config (e.g. Claude Desktop or Cursor):

```json
{
  "mcpServers": {
    "codex-cli": {
      "command": "npx",
      "args": ["-y", "codex-mcp-server@1.4.10"]
    }
  }
}
```

## Optional Environment Variables
- `CODEX_MCP_CALLBACK_URI`: Static callback URI passed to Codex when set.
- `CODEX_DEFAULT_MODEL`: Override the default Codex model.
