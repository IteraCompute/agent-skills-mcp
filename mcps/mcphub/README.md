# MCPHub Setup

1. Start the MCPHub gateway via Docker (`docker run -p 3000:3000 -v ./data:/app/data -e ADMIN_PASSWORD=YOUR_ADMIN_PASSWORD samanhappy/mcphub`) or from source/npm (`npx -y @samanhappy/mcphub`).
2. Open `http://localhost:3000` to configure upstream MCP servers in `data/mcp_settings.json` and generate a Bearer key.
3. Connect MCP clients to `http://localhost:3000/mcp` (all servers), `/mcp/{group}`, or `/mcp/$smart` using the `Authorization: Bearer <token>` header.
4. For database mode with encrypted per-user credentials, also configure `DB_URL` and `MCPHUB_CREDENTIAL_ENCRYPTION_KEY`.
