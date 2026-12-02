# Douyin & TikTok Download API (dtk) MCP Setup

`dtk` (`v5.1.13`) is a self-hosted service backed by PostgreSQL (TimescaleDB) and Redis. Clone the repository and start the stack via Docker Compose (`docker/compose.yml`), then connect your MCP client either over Streamable HTTP or local stdio:

1. **Streamable HTTP (recommended for Docker Compose):**
   Endpoint: `http://127.0.0.1:8000/mcp/` with header `Authorization: Bearer <DTK_API_KEY>` (or `X-API-Key`).

2. **Stdio (local checkout with DB/Redis access):**
```json
{
  "mcpServers": {
    "dtk": {
      "command": "python",
      "args": ["-m", "dtk.mcp"],
      "env": {
        "DTK_DATABASE_URL": "postgresql+asyncpg://dtk:YOUR_DB_PASSWORD@127.0.0.1:5432/dtk",
        "DTK_REDIS_URL": "redis://127.0.0.1:6379/0",
        "DTK_SECRET_KEY": "YOUR_DTK_SECRET_KEY"
      }
    }
  }
}
```
