# Aseprite MCP Setup

A Python MCP server (`v0.1.0`) providing 123 pixel-art and animation tools for Aseprite over `stdio`.

## Prerequisites
- Python `>=3.13` and `uv` (`pip install uv`)
- Local [Aseprite](https://www.aseprite.org/) binary (set `ASEPRITE_PATH` if not in `PATH`)

## Installation (Pinned Local Checkout)
```bash
git clone https://github.com/diivi/aseprite-mcp.git
cd aseprite-mcp
git checkout 3c8b692e6a8096ff7f8b12c9374c961697060041
uv sync --frozen
```

## Security Notes
- `run_lua_script` runs arbitrary Aseprite Lua with host filesystem/OS access; only pass trusted scripts.
- `start_preview_server` starts a local HTTP server for exported sprites.
