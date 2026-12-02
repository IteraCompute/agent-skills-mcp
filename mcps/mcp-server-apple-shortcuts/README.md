# Apple Shortcuts MCP Server Setup

`mcp-server-apple-shortcuts` (`1.0.1`) lets MCP clients list and run Apple Shortcuts on macOS via `list_shortcuts` and `run_shortcut`.

## Prerequisites

- macOS with the Apple Shortcuts app and `shortcuts` CLI available
- Node.js >= 18

## Configuration

Add the server to your MCP client configuration:

```json
{
  "mcpServers": {
    "apple-shortcuts": {
      "command": "npx",
      "args": ["-y", "mcp-server-apple-shortcuts@1.0.1"]
    }
  }
}
```

## Security Notice

- `run_shortcut` interpolates shortcut `name` and `input` into a shell command. Always review/confirm tool calls before execution and avoid passing untrusted external text directly into shortcut arguments.
