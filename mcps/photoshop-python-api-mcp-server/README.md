# Photoshop MCP Server Setup

Automate Adobe Photoshop from MCP clients on Windows using `photoshop-python-api`.

## Prerequisites
- **Windows OS only** (uses Windows COM interfaces; macOS and Linux are not supported)
- Local Adobe Photoshop installation (CC 2017–2024)
- Python >= 3.10 and `uv` (or `pip`)

## Configuration

Add the pinned PyPI package (`0.1.14`) via `uvx`:

```json
{
  "mcpServers": {
    "photoshop": {
      "command": "uvx",
      "args": ["photoshop-mcp-server==0.1.14"],
      "env": {
        "PS_VERSION": "2024"
      }
    }
  }
}
```

Set `PS_VERSION` to match your installed Photoshop version. Alternatively install persistently with `pip install photoshop-mcp-server==0.1.14`.
