# MCP Hub (v4.2.1)

Centralized coordinator and unified `/mcp` Streamable HTTP / SSE endpoint that manages and namespaces capabilities across multiple local (stdio) and remote MCP servers.

## Prerequisites
- Node.js >= 18 and a `mcp-servers.json` configuration file

## Running the Hub
Start the pinned package locally with `npx`:

```bash
npx -y mcp-hub@4.2.1 --port 37373 --config /path/to/mcp-servers.json
```

## Client Configuration
Point your MCP client to the unified Hub endpoint:

```json
{
  "mcpServers": {
    "mcp-hub": {
      "url": "http://localhost:37373/mcp"
    }
  }
}
```

## Security Notes
- `EnvResolver` evaluates `${cmd: ...}` shell expressions in configuration files and spawns configured stdio servers; only use trusted `mcp-servers.json` files and keep the hub port local unless protected.
