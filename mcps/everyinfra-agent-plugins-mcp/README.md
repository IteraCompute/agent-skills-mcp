# EveryInfra Remote MCP Server Setup

EveryInfra (v1.1.2) is a hosted Streamable HTTP MCP server providing structured public data APIs across 100+ platforms, web search, and CAPTCHA solving. No local server process is required.

## Configuration

```json
{
  "mcpServers": {
    "everyinfra": {
      "type": "http",
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_EVERYINFRA_API_KEY"
      }
    }
  }
}
```

## Notes
- Replace `YOUR_EVERYINFRA_API_KEY` with your EveryInfra API key (starts with `ei_`), or use `${EVERYINFRA_API_KEY}` if your MCP client supports environment-variable expansion.
- Tool discovery works without an API key; data, search, AI, and CAPTCHA tool calls are metered against your EveryInfra account balance.
- Mainland China users may alternatively use `https://api-cn.everyinfra.com/mcp`.
