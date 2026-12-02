# OpenAPI MCP Server Setup

**OpenAPI MCP Server** (`v2.2.0`) exposes OpenAPI specification search and endpoint summarization (`getApiOverview`, `getApiOperation`) over Streamable HTTP.

## Option 1: Hosted Remote Endpoint

Add the remote MCP endpoint to your MCP client configuration:

```json
{
  "mcpServers": {
    "openapi-mcp-server": {
      "url": "https://openapi-mcp.openapisearch.com/mcp"
    }
  }
}
```

## Option 2: Run Locally with Wrangler

Clone the repository at commit `7350f0c9c1892c4633e1846cdbb8de198975fec0`, install pinned dependencies, and start the local worker:

```bash
npm ci
npx wrangler dev
```

Then connect your MCP client to `http://127.0.0.1:8787/mcp`. No API keys or environment variables are required.
