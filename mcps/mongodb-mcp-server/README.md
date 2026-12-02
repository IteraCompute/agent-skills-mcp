# MongoDB MCP Server Setup

Run the official MongoDB MCP Server (`mongodb-mcp-server@3.4.0`) over stdio with `npx` (Node.js >= 20.19 / 22.13 / 24) or Docker:

```json
{
  "mcpServers": {
    "mongodb": {
      "command": "npx",
      "args": ["-y", "mongodb-mcp-server@3.4.0", "--readOnly"],
      "env": {
        "MDB_MCP_CONNECTION_STRING": "<your-mongodb-connection-string>"
      }
    }
  }
}
```

## Authentication Options
- **MongoDB Connection String**: Set `MDB_MCP_CONNECTION_STRING` (e.g., `mongodb://localhost:27017/myDatabase`).
- **MongoDB Atlas API**: Set `MDB_MCP_API_CLIENT_ID` and `MDB_MCP_API_CLIENT_SECRET` for Atlas Service Account access.
- **Read-Only Safety**: Keep `--readOnly` in `args` (or `MDB_MCP_READ_ONLY=true`) to disable write operations by default.
