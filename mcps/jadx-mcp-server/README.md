# JADX MCP Server Setup

Python FastMCP server (`jadx-mcp-server`, `pyproject.toml` `0.1.0` / suite `v6.5.0`) that connects to the `jadx-ai-mcp` plugin inside JADX-GUI for Android APK reverse engineering.

## Prerequisites

1. Download and launch JADX-GUI with the **JADX-AI-MCP** plugin (`https://github.com/zinja-coder/jadx-ai-mcp/releases`), listening on `127.0.0.1:8650`.
2. Install **Python 3.10+** and `uv` (`pip install uv` or `brew install uv`).

## Stdio Configuration (`uvx` pinned to commit)

```json
{
  "mcpServers": {
    "jadx-mcp-server": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/zinja-coder/jadx-mcp-server@a8e5b7de4f7d7f9ef0ccea9d063631133105bd34",
        "jadx_mcp_server"
      ]
    }
  }
}
```

Or run from a local checkout with `uv --directory /path/to/jadx-mcp-server run jadx_mcp_server.py`. Pass `--jadx-host` / `--jadx-port` if the JADX plugin runs on a non-default port. Keep `--host 127.0.0.1` when using `--http` since HTTP mode has no authentication.
