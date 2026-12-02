# Arkon MCP Server Setup

Arkon (`0.1.0`) is a self-hosted enterprise knowledge hub exposing a FastMCP HTTP endpoint at `/mcp`:

1. Copy `.env.docker.example` to `.env.docker` and configure strong values for `SECRET_KEY`, `POSTGRES_PASSWORD`, `REDIS_PASSWORD`, `MINIO_SECRET_KEY`, and `DEFAULT_ADMIN_PASSWORD`.
2. Start the stack with `docker compose --env-file .env.docker up -d --build`.
3. Open `http://localhost:3119`, sign in, and configure your LLM and embedding provider keys in Settings.
4. Connect Claude Desktop or compatible MCP clients via OAuth 2.1 + PKCE (`https://your-arkon-server/mcp`) or pass a generated Bearer token to `http://localhost:5055/mcp`. Note: licensed under PolyForm Internal Use 1.0.0.
