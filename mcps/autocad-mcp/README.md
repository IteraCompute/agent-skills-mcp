# AutoCAD MCP Pro Setup

Automate DWG/DXF drafting, inspection, mechanical parts, P&ID, and takeoffs via live AutoCAD COM (Windows) or headless `ezdxf` (cross-platform).

## Prerequisites
- Python >= 3.11 and [`uv`](https://docs.astral.sh/uv/) (`uvx`).
- Optional: AutoCAD on Windows for live COM mode (`autocad-mcp-pro[full]==1.8.0`), or `[pdf]`/`[office]` extras for image/PDF rendering and XLSX exports.

## Configuration
Add the pinned server configuration to your MCP client and set `ALLOWED_PATHS` to restrict filesystem access:

```json
{
  "mcpServers": {
    "autocad-mcp": {
      "command": "uvx",
      "args": ["autocad-mcp-pro==1.8.0"],
      "env": {
        "AUTOCAD_MCP_BACKEND": "auto",
        "ALLOWED_PATHS": "/path/to/your/drawings",
        "TOOL_PROFILE": "full",
        "DISCOVERY_MODE": "search"
      }
    }
  }
}
```

Set `READ_ONLY=true` if you only want read-only inspection of third-party drawings.
