# ComfyUI MCP Server Setup

This repository is source-installed (no PyPI package). Clone at pinned commit `e0101b2312f30501664dabe4a74c1283c4268eb8` and install dependencies:

```bash
git clone https://github.com/joenorton/comfyui-mcp-server.git
cd comfyui-mcp-server
git checkout e0101b2312f30501664dabe4a74c1283c4268eb8
pip install -r requirements.txt
```

## Option 1: Streamable HTTP (Recommended)
Start ComfyUI on port `8188`, run `python server.py`, and point your MCP client to `http://127.0.0.1:9000/mcp`.

## Option 2: Stdio Config
```json
{
  "mcpServers": {
    "comfyui-mcp-server": {
      "command": "python",
      "args": ["/path/to/comfyui-mcp-server/server.py", "--stdio"],
      "env": {
        "COMFYUI_URL": "http://127.0.0.1:8188",
        "COMFY_MCP_WORKFLOW_DIR": "/path/to/comfyui-mcp-server/workflows",
        "COMFY_MCP_ASSET_TTL_HOURS": "24"
      }
    }
  }
}
```

Note: `server.py` prints startup banners to stdout before `--stdio` transport starts; use Option 1 if your client enforces strict stdio framing.
