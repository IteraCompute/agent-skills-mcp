# Figma MCP Bridge Setup

`@gethopp/figma-mcp-bridge` connects AI clients to live Figma and FigJam files via the Figma Desktop app without hitting Figma REST API rate limits.

## Prerequisites
- Node.js `>=20.0.0`
- Figma Desktop app (macOS or Windows; browser Figma cannot load local development plugins)

## 1. Configure the MCP Server

Add the pinned package to your MCP client configuration:

```json
{
  "mcpServers": {
    "figma-bridge": {
      "command": "npx",
      "args": ["-y", "@gethopp/figma-mcp-bridge@0.0.29"],
      "env": {
        "FIGMA_BRIDGE_PORT": "1994",
        "FIGMA_BRIDGE_HOST": "127.0.0.1",
        "FIGMA_BRIDGE_ENABLE_RUN_SCRIPT": "0"
      }
    }
  }
}
```

## 2. Load the Figma Plugin

1. Download the plugin archive from the upstream GitHub Releases (`gethopp/figma-mcp-bridge`) or build `plugin/` locally with Bun (`bun install && bun run build`).
2. In Figma Desktop, open a file and go to **Plugins > Development > Import plugin from manifest...**.
3. Select `plugin/manifest.json` and run the plugin to connect over `ws://localhost:1994`.

## Optional Environment Variables
- `FIGMA_BRIDGE_PORT`: WebSocket/RPC bridge port (default `1994`).
- `FIGMA_BRIDGE_HOST`: Bind address (`127.0.0.1` recommended; `0.0.0.0` only on trusted networks).
- `FIGMA_BRIDGE_ENABLE_RUN_SCRIPT`: Set to `"1"` only if you explicitly want to enable arbitrary Figma Plugin API JavaScript execution via `run_script`.
