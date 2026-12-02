# Cloudflare MCP Server Setup

These are official remote Streamable HTTP MCP servers hosted by Cloudflare (`version 1.0.0` in `server.json`).

## Public Endpoints (No Auth Required)
- **Docs**: `https://docs.mcp.cloudflare.com/mcp`
- **Blog**: `https://blog.mcp.cloudflare.com/mcp`

## Authenticated Endpoints (OAuth or API Token)
- **Browser Run**: `https://browser.mcp.cloudflare.com/mcp`
- **Containers**: `https://containers.mcp.cloudflare.com/mcp`
- **DEX Analysis**: `https://dex.mcp.cloudflare.com/mcp`
- **Cloudflare One CASB**: `https://casb.mcp.cloudflare.com/mcp`

Connect using an MCP client supporting `streamable-http`. Authenticate via the browser OAuth prompt or pass `CLOUDFLARE_API_TOKEN` as an `Authorization: Bearer` header. Keep only the endpoints you need in your client config.
