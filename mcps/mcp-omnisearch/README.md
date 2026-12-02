# MCP Omnisearch Setup

`mcp-omnisearch` (`0.3.0`) provides `search` and `execute` tools backed by Tavily, Brave, Kagi, Exa, GitHub, Linkup, and Firecrawl inside a QuickJS sandbox.

## Prerequisites

- Node.js >= 22.19.0
- API key(s) for whichever search or extraction providers you want enabled (unconfigured providers are skipped automatically)

## Configuration

Add to your MCP client config (keep only the provider keys you use):

```json
{
  "mcpServers": {
    "mcp-omnisearch": {
      "command": "npx",
      "args": ["-y", "mcp-omnisearch@0.3.0"],
      "env": {
        "TAVILY_API_KEY": "your-tavily-api-key",
        "BRAVE_API_KEY": "your-brave-api-key",
        "EXA_API_KEY": "your-exa-api-key",
        "OMNISEARCH_LARGE_RESULT_MODE": "inline"
      }
    }
  }
}
```

Supported optional environment variables: `TAVILY_API_KEY`, `BRAVE_API_KEY`, `KAGI_API_KEY`, `GITHUB_API_KEY`, `EXA_API_KEY`, `LINKUP_API_KEY`, `FIRECRAWL_API_KEY`, `FIRECRAWL_BASE_URL`, `OMNISEARCH_LARGE_RESULT_MODE`.
