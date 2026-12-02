# Minecraft MCP Server Setup

Control a Minecraft Java Edition character from your MCP client via Mineflayer (`v2.0.4`, pinned commit `240c8cec337ce152cc9e058ebdef511055808406`).

## Prerequisites

- **Node.js >= 20.10.0** and **Git**
- **Minecraft Java Edition** (tested up to 1.21.11) with a world open to LAN (`ESC → Open to LAN`) or a dedicated server running

## MCP Client Configuration (stdio)

```json
{
  "mcpServers": {
    "minecraft": {
      "command": "npx",
      "args": [
        "-y",
        "github:yuniko-software/minecraft-mcp-server#240c8cec337ce152cc9e058ebdef511055808406",
        "--host", "localhost",
        "--port", "25565",
        "--username", "ClaudeBot"
      ]
    }
  }
}
```

## Notes

- Adjust `--host` and `--port` to match your LAN world port or server address.
- First launch builds TypeScript via `prepare` (`npm run build`), which may take a few seconds.
