# VS Code MCP Server Setup

1. Install the **VS Code MCP Server** extension (`JuehangQin.vscode-mcp-server`, v0.4.0) from the VS Code Marketplace, or build from commit `4f5162f4881ec02d03c65cd1ff029ae70fc468dc` with `npm install && npm run compile`.
2. Toggle the MCP server on from the VS Code status bar (`MCP Server: Off` -> `3000`). Keep `vscode-mcp-server.host` set to `127.0.0.1` because the HTTP endpoint has no built-in authentication.
3. Connect your MCP client directly to `http://127.0.0.1:3000/mcp` (or use `npx -y mcp-remote@0.1.38 http://127.0.0.1:3000/mcp` for stdio-only clients).
4. Optionally disable `vscode-mcp-server.enabledTools.shell` in VS Code settings if you do not want agents running terminal commands.
