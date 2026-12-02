# data.gouv.fr MCP Server Setup

- **Hosted endpoint** (read-only, no API key required):
  Connect Streamable HTTP clients to `https://mcp.data.gouv.fr/mcp`.
- **Self-hosted via `uv`** (Python 3.13–3.14):
  ```bash
  cp .env.example .env
  MCP_HOST=127.0.0.1 MCP_PORT=8000 DATAGOUV_API_ENV=prod uv run main.py
  ```
  Then point your MCP client to `http://127.0.0.1:8000/mcp` (or bridge via `mcp-remote` if your client only supports stdio).
- **Note**: Only Streamable HTTP is supported (no stdio/SSE). Matomo and Sentry remain disabled unless `MATOMO_*` or `SENTRY_DSN` are configured.
