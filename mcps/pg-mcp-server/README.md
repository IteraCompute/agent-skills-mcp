# PostgreSQL MCP Server (pg-mcp v0.1.0)

Read-only PostgreSQL MCP server built with FastMCP, Starlette, and `asyncpg`, exposing SSE transport at `/sse`.

## Prerequisites
- Python >= 3.13 and `uv` (`pip install uv`) or Docker
- Target PostgreSQL database(s)

## Running the Server
Clone the repository at pinned commit `d693c43b3df7fdbaf8a5e4505f9fcafa6c577119` and launch with `uv` (or `docker compose up -d`):

```bash
uv sync --frozen
uv run -m server.app
```

## Client Configuration
Connect your SSE-capable MCP client to the local endpoint:

```json
{
  "mcpServers": {
    "pg-mcp": {
      "url": "http://localhost:8000/sse"
    }
  }
}
```

## Security Notes
- The server enforces PostgreSQL read-only transactions (`default_transaction_read_only=true`), but binds to `0.0.0.0:8000` without authentication; restrict network exposure or place behind a reverse proxy.
