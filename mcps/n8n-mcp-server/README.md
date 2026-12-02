# n8n MCP Server Setup (`@leonardsellem/n8n-mcp-server@0.1.8`)

1. Ensure Node.js 18+ (20+ recommended) and an n8n instance with API access enabled.
2. Generate an n8n API key in n8n under **Settings > API**.
3. Configure your MCP client with `npx -y @leonardsellem/n8n-mcp-server@0.1.8` and set:
   - `N8N_API_URL`: Full URL ending in `/api/v1` (e.g. `http://localhost:5678/api/v1`)
   - `N8N_API_KEY`: Your n8n API key
   - `N8N_WEBHOOK_USERNAME` / `N8N_WEBHOOK_PASSWORD` (optional, for basic-auth webhooks)
   - `DEBUG` (optional, `true` or `false`)
