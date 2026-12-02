# Figwright MCP Server (`@figwright/mcp@0.8.1`)

## Prerequisites
- Node.js `^20.19.0 || >=22.12.0`.
- Figma Desktop app (free tier works; no paid Dev Mode seat required).

## Setup
1. Add the MCP server configuration above to your MCP client (Claude Code, Cursor, Codex, etc.).
2. Download the companion Figwright plugin zip from the GitHub Releases page and import its `manifest.json` in Figma Desktop via **Plugins -> Development -> Import plugin from manifest...**.
3. Open the Figwright plugin in Figma to connect to the local WebSocket relay (port 3055), then run the `ping` tool to verify connectivity.
