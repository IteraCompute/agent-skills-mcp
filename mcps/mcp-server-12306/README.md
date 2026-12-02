# MCP Server 12306 Setup

Query China Railway 12306 train availability, ticket prices, station codes, train stops, and transfer routes via MCP.

## Prerequisites
- Python 3.10–3.13 and [`uv`](https://docs.astral.sh/uv/) (`uvx`) or `pip`.
- Network access to `kyfw.12306.cn`.

## Stdio Configuration (Recommended)
Add the pinned package configuration to your MCP client (`claude_desktop_config.json`, Cursor, or `.mcp.json`):

```json
{
  "mcpServers": {
    "12306": {
      "command": "uvx",
      "args": ["mcp-server-12306==0.5.0.post20261123"]
    }
  }
}
```

### Alternative Installation via pip
```bash
pip install mcp-server-12306==0.5.0.post20261123
mcp-server-12306
```
