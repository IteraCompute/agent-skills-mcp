# MCP Server for Odoo Setup

Run `mcp-server-odoo` (pinned `0.9.0`) over stdio using `uvx` (install `uv` via `brew install uv` or `pip install uv`):

```json
{
  "mcpServers": {
    "odoo": {
      "command": "uvx",
      "args": ["mcp-server-odoo==0.9.0"],
      "env": {
        "ODOO_URL": "https://your-odoo-instance.com",
        "ODOO_API_KEY": "YOUR_ODOO_API_KEY",
        "ODOO_DB": "your-database-name"
      }
    }
  }
}
```

## Notes
- Production mode (`ODOO_YOLO=off`, default) expects the Odoo MCP companion module installed on your Odoo 16.0+ instance.
- For standard Odoo instances without the companion module, set `"ODOO_YOLO": "read"` for read-only access or `"ODOO_YOLO": "true"` for read/write via XML-RPC / JSON-2.
