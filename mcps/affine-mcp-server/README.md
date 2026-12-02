# AFFiNE MCP Server Setup

1. Ensure Node.js 20.18.1+ is installed.
2. Configure your MCP client to run `npx -y affine-mcp-server@3.16.0` (or install via `npm install -g affine-mcp-server@3.16.0` and run `affine-mcp login`).
3. Set `AFFINE_BASE_URL` (e.g. `https://app.affine.pro` or your self-hosted URL) and provide either `AFFINE_COOKIE` (required for AFFiNE Cloud due to Cloudflare) or `AFFINE_EMAIL` + `AFFINE_PASSWORD` (self-hosted).
4. Optionally set `AFFINE_WORKSPACE_ID` to target a default workspace, or run via Docker (`MCP_TRANSPORT=http`).
