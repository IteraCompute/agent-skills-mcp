# Cloudflare MCP Server Setup

Connect to Cloudflare's official hosted Streamable HTTP MCP server (`https://mcp.cloudflare.com/mcp`) to manage Workers, KV, R2, D1, Pages, DNS, and more via Code Mode.

## Configuration (OAuth 2.1 — Recommended)

```json
{
  "mcpServers": {
    "cloudflare-api": {
      "type": "http",
      "url": "https://mcp.cloudflare.com/mcp"
    }
  }
}
```

When you first connect, your MCP client redirects to Cloudflare to authorize permissions.

## API Token Alternative

For headless or CI/CD clients, pass a scoped Cloudflare API token as a Bearer header:

```json
{
  "mcpServers": {
    "cloudflare-api": {
      "type": "http",
      "url": "https://mcp.cloudflare.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_CLOUDFLARE_API_TOKEN"
      }
    }
  }
}
```

Append `?codemode=false` to the URL if you need individual per-endpoint tools instead of Code Mode (`search` + `execute`).
