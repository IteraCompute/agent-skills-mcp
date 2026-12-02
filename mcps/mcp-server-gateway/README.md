# MCP Server Gateway Setup

MCP Server Gateway (`mcp-gateway` v2.1.6) runs locally via Docker Compose on port `8090` with Redis and example MCP backends (`artifactory`, `github`, `gdrive`).

## 1. Start the Local Gateway Stack

Clone the repository and configure `mcp-gateway/.env` (copy from `.env.example` and generate a 32-byte base64 `TOKEN_ENCRYPTION_KEY` via `openssl rand -base64 32`):

```bash
cd mcp-server-gateway/mcp-gateway
cp .env.example .env
docker compose up -d --build
```

## 2. Connect an MCP Client

For Streamable HTTP clients, connect directly to `http://localhost:8090/artifactory/mcp`. For STDIO-only clients, bridge via `mcp-remote`:

```json
{
  "mcpServers": {
    "mcp-server-gateway-artifactory": {
      "command": "npx",
      "args": ["-y", "mcp-remote@0.1.38", "http://localhost:8090/artifactory/mcp"]
    }
  }
}
```

## Required & Optional Environment Variables (in `mcp-gateway/.env`)
- `TOKEN_ENCRYPTION_KEY`: Base64 32-byte encryption key for OAuth tokens.
- `ARTIFACTORY_BASE_URL` / `ARTIFACTORY_ACCESS_TOKEN`: Optional JFrog Artifactory endpoint and Bearer token.
- `GITHUB_OAUTH_CLIENT_ID` / `GITHUB_OAUTH_CLIENT_SECRET`: Optional GitHub OAuth credentials.
