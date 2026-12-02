# CAD-MCP Server Setup

## Requirements
- Windows OS with AutoCAD, GstarCAD (GCAD), or ZWCAD installed.
- Python 3.10+ and `uv` (`uvx`) or `pip`.

## Configuration (uvx pinned to audited commit)
```json
{
  "mcpServers": {
    "cad-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/daobataotie/CAD-MCP.git@daf7502951175e01aba9126a702400186ba2d4f9",
        "cad-mcp"
      ],
      "env": {
        "PYTHONIOENCODING": "utf-8"
      }
    }
  }
}
```

## Notes
- Configure CAD software type (`AUTOCAD`, `GCAD`, or `ZWCAD`) in `src/config.json` when running from a local clone.
- Use `--transport streamable-http --port 8000` for HTTP mode.
