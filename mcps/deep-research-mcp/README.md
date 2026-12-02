# Deep Research MCP Setup Guide

Deep Research (`u14app/deep-research` v`0.11.1`) is a self-hosted Next.js service exposing MCP endpoints at `/api/mcp` (Streamable HTTP) and `/api/mcp/sse` (SSE).

## 1. Start the Server (Docker or Source)
Configure `.env` from `env.tpl` with your AI/search provider keys (`MCP_AI_PROVIDER`, `MCP_SEARCH_PROVIDER`, `MCP_THINKING_MODEL`, `MCP_TASK_MODEL`, and `ACCESS_PASSWORD`):

```bash
git clone https://github.com/u14app/deep-research.git
cd deep-research
git checkout 4a211edd9face54d0786ecf73e69ce5257627e20
cp env.tpl .env
pnpm install && pnpm build && pnpm start
```

## 2. MCP Client Configuration
```json
{
  "mcpServers": {
    "deep-research": {
      "type": "streamable-http",
      "url": "http://127.0.0.1:3000/api/mcp",
      "headers": {
        "Authorization": "Bearer your-access-password"
      }
    }
  }
}
```
