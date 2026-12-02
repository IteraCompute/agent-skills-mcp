# Cocos Creator MCP Server Setup

This MCP server (`v1.5.4`) runs as a Cocos Creator `>=3.8.6` editor extension and listens on `http://127.0.0.1:3000/mcp`:

1. Copy the repository into `<YourCocosProject>/extensions/cocos-mcp-server/`.
2. Install dependencies and compile TypeScript: `cd extensions/cocos-mcp-server && npm install && npm run build`.
3. Open your project in Cocos Creator 3.8.6+, enable the extension, and open **Extension > Cocos MCP Server** to click **Start Server** (default port `3000`).
4. Connect your MCP client to `http://127.0.0.1:3000/mcp`. Note: `README.EN.md` restricts use to non-commercial purposes without a separate commercial license.
