# Manim MCP Server Setup

Stdio MCP server (`src/manim_server.py`) that executes Manim Community scripts to render animation videos.

## Prerequisites
- Python 3.8+
- `manim` and `mcp` installed in your Python environment (`pip install manim mcp`)

## Installation & Configuration

1. Clone the repository at the audited commit:
   ```bash
   git clone https://github.com/abhiemj/manim-mcp-server.git
   cd manim-mcp-server
   git checkout da23214426a56ce3ba4da39b0718d64cf97cd23c
   pip install manim mcp
   ```
2. Add to your MCP client configuration (run in a sandboxed environment, as `execute_manim_code` runs Python/Manim code):

```json
{
  "mcpServers": {
    "manim-server": {
      "command": "python",
      "args": ["<PATH_TO_REPO>/src/manim_server.py"],
      "env": {
        "MANIM_EXECUTABLE": "<PATH_TO_MANIM_EXECUTABLE>"
      }
    }
  }
}
```
