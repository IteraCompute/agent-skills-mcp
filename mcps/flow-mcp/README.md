# flow-mcp Setup

Requires Node.js `>=22`, Google Chrome, and optionally `ffmpeg` and `whisper-cli` on `PATH`.

1. Clone and build from the pinned commit (`770e00181390e6a41393be6a185e49e9987fc9c6`):
   ```bash
   git clone https://github.com/GTAI-1/flow-mcp.git
   cd flow-mcp
   git checkout 770e00181390e6a41393be6a185e49e9987fc9c6
   npm install
   npm run build
   ```
2. Sign into Google Flow once in the dedicated profile: `npm run login`.
3. Configure your MCP client:

```json
{
  "mcpServers": {
    "flow": {
      "command": "node",
      "args": ["/path/to/flow-mcp/dist/index.js"],
      "env": {
        "FLOW_MCP_HOME": "/path/to/.flow-mcp"
      }
    }
  }
}
```
