# MCP Server for Autodesk Revit Setup

1. Install the companion Revit add-in for your Revit version (2020–2026) from the repository Releases (or build `plugin/` and `commandset/`) into `%AppData%\Autodesk\Revit\Addins\<version>\`, start Revit, and enable commands in the ribbon Settings dialog.
2. Add the pinned npm MCP server (`mcp-server-for-revit@1.0.0`) to your MCP client:

```json
{
  "mcpServers": {
    "mcp-server-for-revit": {
      "command": "npx",
      "args": ["-y", "mcp-server-for-revit@1.0.0"]
    }
  }
}
```

On Windows clients that do not resolve `npx` directly (such as Claude Desktop), wrap with `cmd`:
`"command": "cmd", "args": ["/c", "npx", "-y", "mcp-server-for-revit@1.0.0"]`.
