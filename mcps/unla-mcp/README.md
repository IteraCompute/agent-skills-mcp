# Unla MCP Gateway Setup

Unla (`v0.10.0`) runs as a service/container exposing MCP Streamable HTTP (`:5235/mcp/user/mcp`) and SSE (`:5235/mcp/user/sse`) endpoints, plus a management UI on port `8080`.

1. Start the gateway container (replace placeholder credentials with strong random values):

```bash
docker run -d \
  --name unla \
  -p 8080:80 \
  -p 5234:5234 \
  -p 5235:5235 \
  -p 5335:5335 \
  -p 5236:5236 \
  -e ENV=production \
  -e APISERVER_JWT_SECRET_KEY=replace-with-random-jwt-secret \
  -e SUPER_ADMIN_USERNAME=admin \
  -e SUPER_ADMIN_PASSWORD=replace-with-strong-password \
  ghcr.io/amoylab/unla/allinone:v0.10.0
```

2. Configure your MCP routes in the Web UI (`http://localhost:8080`), then connect your MCP client to the Streamable HTTP endpoint:

```json
{
  "mcpServers": {
    "unla": {
      "type": "http",
      "url": "http://localhost:5235/mcp/user/mcp"
    }
  }
}
```
