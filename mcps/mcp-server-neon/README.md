# Neon MCP Server Setup

Official Neon MCP server (`@neondatabase/mcp-server-neon` `2.0.0`) for managing Neon projects, branches, SQL queries, and schema migrations over Streamable HTTP.

## Prerequisites
- A Neon account and API key (or OAuth-capable MCP client)
- Node.js 18+ (for `mcp-remote` stdio bridging if your client does not support Streamable HTTP natively)

## Configuration (Streamable HTTP)

Connect directly using OAuth (omit `headers`) or an API key:

```json
{
  "mcpServers": {
    "Neon": {
      "type": "http",
      "url": "https://mcp.neon.tech/mcp?category=projects&category=branches&category=endpoints&category=querying&category=schema&readonly=true",
      "headers": {
        "Authorization": "Bearer <YOUR_NEON_API_KEY>"
      }
    }
  }
}
```

For stdio-only clients, bridge via `npx -y mcp-remote@latest https://mcp.neon.tech/mcp`. Remove `&readonly=true` only when write/migration operations are explicitly intended.
