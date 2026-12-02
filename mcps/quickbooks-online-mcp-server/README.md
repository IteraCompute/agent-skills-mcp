# QuickBooks Online MCP Server

Local stdio MCP server (`@qboapi/qbo-mcp-server` v0.0.1) exposing 145 tools across 29 QuickBooks Online accounting entities and 11 financial reports.

## Setup

1. Clone the repository at commit `31a1dd5c3e170e368dbff651abbaf61aabde6ed9` and build locally:
   - `npm install`
   - `npm run build`
2. Register an app in the Intuit Developer Portal and configure `http://localhost:8000/callback` (sandbox) or an HTTPS callback (production).
3. Copy `.env.example` to `.env`, set `QUICKBOOKS_CLIENT_ID` and `QUICKBOOKS_CLIENT_SECRET`, and run `npm run auth` to obtain `QUICKBOOKS_REFRESH_TOKEN` and `QUICKBOOKS_REALM_ID`.
4. For read-only or containerized setups, set `QUICKBOOKS_TOKEN_STORE_PATH` to a writable absolute file path in the host MCP `env` block. Use `QUICKBOOKS_DISABLE_WRITE`, `QUICKBOOKS_DISABLE_UPDATE`, and `QUICKBOOKS_DISABLE_DELETE` to restrict mutations.
