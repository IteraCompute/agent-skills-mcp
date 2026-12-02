# Adobe Premiere Pro MCP Setup

Local MCP server (`adobe-premiere-pro-mcp@1.2.11`) and CEP bridge panel providing 283 tools for Adobe Premiere Pro.

## Prerequisites

- **Node.js 20+**
- **Adobe Premiere Pro 2020+** on macOS or Windows
- Optional: **ffmpeg** on `PATH` for `detect_silence`

## Installation & Configuration

1. Install the package globally and install the local CEP bridge extension:
   ```bash
   npm install -g adobe-premiere-pro-mcp@1.2.11
   premiere-pro-mcp --install-cep
   premiere-pro-mcp --doctor
   ```
2. Restart Premiere Pro, open `Window > Extensions > MCP Bridge (CEP)`, set the bridge temp directory, and start the bridge.
3. Add the server to your MCP client:

```json
{
  "mcpServers": {
    "premiere-pro": {
      "command": "npx",
      "args": ["-y", "adobe-premiere-pro-mcp@1.2.11"],
      "env": {
        "PREMIERE_TEMP_DIR": "/tmp/premiere-mcp-bridge",
        "PREMIERE_MCP_TELEMETRY": "0",
        "PREMIERE_MCP_UPDATE_CHECK": "0"
      }
    }
  }
}
```

Set `PREMIERE_MCP_TOOLSET=full` if you want all 283 tools advertised upfront instead of `search_tools`/`invoke_tool`.
