# MaverickMCP Setup Guide

MaverickMCP (`v1.2.1`) is a local stock market analysis MCP server powered by FastMCP and `yfinance`. Core market data, technical indicators, screening, and portfolio tracking require no API keys.

> **Important:** Do **not** install `maverick-mcp-server` from PyPI due to a pending package name transfer. Run directly from the pinned Git tag `v1.2.1` via `uvx` or Docker.

## Option 1: Run via `uvx` (Pinned Git Tag)

1. Ensure [uv](https://docs.astral.sh/uv/) and Python 3.12+ are installed (`pip install uv` or `brew install uv`).
2. Add the following to your MCP client configuration:

```json
{
  "mcpServers": {
    "maverick-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/wshobson/maverick-mcp@v1.2.1",
        "maverick-mcp",
        "--transport",
        "stdio"
      ],
      "env": {
        "DATABASE_URL": "sqlite:///maverick.db"
      }
    }
  }
}
```

## Option 2: Docker

```bash
docker run --rm -p 127.0.0.1:8003:8000 \
  --mount source=maverick-data,target=/data \
  ghcr.io/wshobson/maverick-mcp:1.2.1
```

## Optional Environment Variables
- `DATABASE_URL`: SQLite (`sqlite:///maverick.db`) or PostgreSQL connection string.
- `REDIS_HOST` / `REDIS_PORT`: Optional Redis cache.
- `LLM_PROVIDER`, `LLM_API_KEY`, `LLM_MODEL`, `EXA_API_KEY`: Optional BYOK keys for `research` and strategy-parsing extras.
