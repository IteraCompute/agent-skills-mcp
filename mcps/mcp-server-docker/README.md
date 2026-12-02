# Docker MCP Server Setup

## Requirements
- Python 3.12+ and `uv` (`uvx`), or Docker.
- A running Docker Engine daemon accessible locally or over SSH.

## Configuration (uvx)
```json
{
  "mcpServers": {
    "mcp-server-docker": {
      "command": "uvx",
      "args": ["mcp-server-docker==0.3.0"],
      "env": {
        "DOCKER_HOST": "unix:///var/run/docker.sock"
      }
    }
  }
}
```

## Notes
- On Windows, use `npipe:////./pipe/docker_engine` or omit `DOCKER_HOST` to use `docker.from_env()` defaults.
- For remote engines, set `DOCKER_HOST` to `ssh://user@host`.
- Do not pass API keys or secrets into containers managed by the LLM.
