# IDA Pro MCP (`ida-pro-mcp` v2.0.0)

## Prerequisites
- Python `>= 3.11` and [`uv`](https://astral.sh/uv)
- Licensed **IDA Pro** `>= 8.3` (9.x recommended; IDA Free is not supported)
- For headless `idalib-mcp`, activate `idalib` first:
  `uv run "<IDA_INSTALL_DIR>/idalib/python/py-activate-idalib.py"`

## Stdio Configuration (Headless `idalib-mcp`)
```json
{
  "mcpServers": {
    "ida-pro-mcp": {
      "command": "uvx",
      "args": ["--from", "ida-pro-mcp==2.0.0", "idalib-mcp", "--stdio"],
      "env": {
        "IDA_MCP_MAX_WORKERS": "4"
      }
    }
  }
}
```

## Notes
- For GUI-attached IDA Pro mode instead of headless workers, replace `idalib-mcp --stdio` with `ida-pro-mcp`.
- Upstream also notes the official [HexRaysSA/ida-mcp](https://github.com/HexRaysSA/ida-mcp) server as an alternative.
