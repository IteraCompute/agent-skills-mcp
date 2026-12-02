# Zotero MCP (v1.7.0)

Zotero MCP embeds a local Streamable HTTP MCP server directly inside a Zotero 7+ plugin, eliminating the need for a separate server process.

## Installation
1. Download `zotero-mcp-plugin` (v1.7.0) `.xpi` from the GitHub Releases page, or build it from `zotero-mcp-plugin/` with `npm install && npm run build`.
2. In Zotero 7+, open **Tools -> Add-ons** and install the `.xpi` file, then restart Zotero.
3. Open **Preferences -> Zotero MCP Plugin**, enable the server (default port `23120`, bound to `127.0.0.1`), and keep Zotero running.

## Client Configuration
Point Streamable HTTP-capable MCP clients to `http://127.0.0.1:23120/mcp`. For stdio-only clients such as Claude Desktop, bridge via `npx -y mcp-remote http://127.0.0.1:23120/mcp`.
