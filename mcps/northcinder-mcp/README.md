# NorthCinder MCP Server Setup

Run NorthCinder (`northcinder@0.2.1`) locally over stdio using `npx` (Node.js >= 20 required):

```json
{
  "mcpServers": {
    "northcinder": {
      "command": "npx",
      "args": ["-y", "northcinder@0.2.1"],
      "env": {
        "NORTHCINDER_MODE": "local"
      }
    }
  }
}
```

## First-Time Initialization & Options
- **Interactive setup (optional)**: Run `npx -y northcinder@0.2.1 init` to configure local state directory, optional Shopify storefronts, or self-hosted engine settings.
- **Safety boundaries**: Local mode runs keyless on loopback; raw card details (`PAN`/`CVV`) are strictly rejected, and every purchase requires a fresh single-use buyer approval via the local approval UI (`NORTHCINDER_UI=1`).
- **Self-hosted engine**: Set `NORTHCINDER_MODE=self-hosted` along with `NORTHCINDER_SERVICE_URL` and `NORTHCINDER_CLIENT_KEY` (>= 16 chars).
