# Comfy MCP Setup

`comfy-mcp` (`0.11.0`) is Comfy-Org's official stdio MCP server wrapping `comfy-cli` to run workflows, manage jobs, inspect nodes/models, and preview media outputs.

## Prerequisites

- Python 3.10+
- `comfy-cli >= 1.14.0` installed on your `PATH` (or referenced via `COMFY_BIN`) and a running ComfyUI instance (`comfy launch`).

## Installation & Client Configuration

Install both the server and `comfy-cli`:

```bash
pip install "comfy-mcp==0.11.0" "comfy-cli>=1.14.0"
```

Or run via `uvx` while pointing `COMFY_BIN` at your local `comfy` binary:

```json
{
  "mcpServers": {
    "comfy-mcp": {
      "command": "uvx",
      "args": ["comfy-mcp==0.11.0"],
      "env": {
        "COMFY_BIN": "/path/to/comfy",
        "COMFY_API_KEY": "your-comfy-api-key-optional"
      }
    }
  }
}
```

Drop `COMFY_BIN` if `comfy` is already on `PATH`, and drop `COMFY_API_KEY` unless running hosted partner models.
