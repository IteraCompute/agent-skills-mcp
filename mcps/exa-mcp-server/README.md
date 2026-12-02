# Exa MCP Server Setup Guide

Connect your MCP client to Exa (`exa-mcp-server@3.5.1`) for web search (`web_search_exa`), URL content extraction (`web_fetch_exa`), and optional research tools.

## Prerequisites
- Node.js >= 20.0.0
- An Exa API key from `https://dashboard.exa.ai/api-keys`

## Local Stdio Configuration
```json
{
  "mcpServers": {
    "exa": {
      "command": "npx",
      "args": ["-y", "exa-mcp-server@3.5.1"],
      "env": {
        "EXA_API_KEY": "your-exa-api-key"
      }
    }
  }
}
```

Optional environment variables: `ENABLED_TOOLS` (comma-separated tool IDs), `DEFAULT_SEARCH_TYPE`, and `DYNAMIC_HIGHLIGHTS=true`. Alternatively, connect directly to Exa's hosted Streamable HTTP endpoint at `https://mcp.exa.ai/mcp`.
