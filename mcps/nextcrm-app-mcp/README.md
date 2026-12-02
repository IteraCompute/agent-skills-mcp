# NextCRM MCP Server Setup

## Self-Hosting NextCRM
1. Clone `pdovhomilja/nextcrm-app` at the audited commit (`0d8c0dfac66a842e3de0ab479ca1482ef556fee7`) or deploy NextCRM `0.49.1` via Docker Compose (`postgresql` with `pgvector`, `minio`, `inngest`).
2. Generate a personal API token (`nxtc__...`) in **Profile → Developer → API Tokens**.

## MCP Client Configuration (Streamable HTTP)
```json
{
  "mcpServers": {
    "nextcrm": {
      "type": "http",
      "url": "https://your-nextcrm.example.com/api/mcp/mcp",
      "headers": {
        "Authorization": "Bearer nxtc__YOUR_NEXTCRM_API_TOKEN"
      }
    }
  }
}
```

## Notes
- Legacy SSE transport (`/api/mcp/sse`) is intentionally disabled; use Streamable HTTP (`/api/mcp/mcp`).
