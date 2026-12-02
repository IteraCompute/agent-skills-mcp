## Setup

1. Install **Bun** and start the local WebSocket relay server from the repository (`bun run socket`, listening on port `3055`).
2. Install or link the Figma plugin (`src/cursor_mcp_plugin/manifest.json` via Figma > Plugins > Development > Link existing plugin, or from Figma Community).
3. Configure your MCP client with `bunx cursor-talk-to-figma-mcp@0.3.5` (or `npx -y cursor-talk-to-figma-mcp@0.3.5`), then join the same channel in Figma using `join_channel`.
