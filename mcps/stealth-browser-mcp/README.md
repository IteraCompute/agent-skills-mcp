# Stealth Browser MCP

Undetectable Chrome/Chromium/Edge browser automation over MCP using `nodriver` and Chrome DevTools Protocol (CDP), exposing 101 tools (or 21 core tools with `--minimal`).

## Prerequisites

- Python 3.10+ and `uv` (or `pipx` / `venv`)
- Local Google Chrome, Chromium, or Microsoft Edge installation

## Configuration (`stdio`, recommended)

```json
{
  "mcpServers": {
    "stealth-browser-mcp": {
      "command": "uvx",
      "args": ["browserstealthmcp==0.3.4"],
      "env": {
        "BROWSER_IDLE_TIMEOUT": "600",
        "BROWSER_FILE_UPLOAD_ALLOWED_DIRS": "/path/to/allowed/uploads"
      }
    }
  }
}
```

## Optional Flags & Environment Variables

- `--minimal`: Expose only the 21 core navigation/interaction tools.
- `--disable-dynamic-hooks` / `--disable-cdp-functions`: Reduce privileged execution surface.
- `STEALTH_BROWSER_EXECUTABLE`: Custom browser binary path.
- `STEALTH_BROWSER_MCP_AUTH_TOKEN`: Required bearer token if running `--transport http`. Only expose to trusted clients.
