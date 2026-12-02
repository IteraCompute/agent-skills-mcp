# CrossPaste MCP Server Setup

1. Install and launch CrossPaste (`v2.3.2`) on macOS, Windows, or Linux (or run headless via `crosspaste --headless`).
2. Enable the built-in MCP server in CrossPaste settings (or set `"enableMcpServer": true, "mcpServerPort": 13130` in `appConfig.json`).
3. Connect your MCP client to `http://127.0.0.1:13130/mcp` (Streamable HTTP) or `http://127.0.0.1:13130/` (legacy SSE). No external network or API keys are required.
