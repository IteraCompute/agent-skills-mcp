# MikroTik MCP Server Setup

Manage MikroTik RouterOS routers from your MCP client over SSH (`stdio`, `sse`, or `streamable-http`).

## Prerequisites
- Python >= 3.10 and `uv` (or `pip`)
- Reachable MikroTik RouterOS device with SSH enabled

## Configuration

Add the pinned PyPI package (`0.14.1.0`) using `uvx`:

```json
{
  "mcpServers": {
    "mikrotik": {
      "command": "uvx",
      "args": ["mcp-server-mikrotik==0.14.1.0"],
      "env": {
        "MIKROTIK_HOST": "192.168.88.1",
        "MIKROTIK_USERNAME": "<ssh-username>",
        "MIKROTIK_PASSWORD": "<ssh-password>",
        "MIKROTIK_READ_ONLY": "true"
      }
    }
  }
}
```

Alternatively, mount an inventory YAML file with `MIKROTIK_INVENTORY_FILE` or use key-based auth via `MIKROTIK_KEY_FILENAME`. Set `MIKROTIK_READ_ONLY=true` and `MIKROTIK_SENSITIVE_HIDING=true` for safer read-only auditing.
