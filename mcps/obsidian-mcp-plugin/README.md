# Semantic Notes Vault MCP (Obsidian Plugin) Setup

This MCP server runs directly inside the Obsidian desktop app—no separate Node.js launcher is required.

1. In Obsidian, go to **Settings → Community plugins → Browse**, install **Semantic Notes Vault MCP** (`v0.13.0`), and enable it.
2. Open the plugin's **Settings** tab to copy your generated Bearer API key (or download the `.mcpb` bundle for one-click Claude Desktop setup).
3. Configure your HTTP-capable MCP client:

```json
{
  "mcpServers": {
    "obsidian-vault": {
      "type": "http",
      "url": "http://localhost:3001/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

For clients like Cline that wrap HTTP config in a `transport` object, nest `type`, `url`, and `headers` under `"transport"`. If using HTTPS (`https://localhost:3443/mcp`), trust the plugin's self-signed certificate (set `NODE_EXTRA_CA_CERTS` if required by Bun/Node clients).
