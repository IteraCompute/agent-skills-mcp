# Xero MCP Server Setup

1. Ensure Node.js 18+ is installed.
2. Create a Xero Custom Connection in the Xero Developer portal to obtain `XERO_CLIENT_ID` and `XERO_CLIENT_SECRET` (or use `XERO_CLIENT_BEARER_TOKEN` for bearer-token auth).
3. Configure your MCP client to run `npx -y @xeroapi/xero-mcp-server@0.0.18` with your credentials and optional `XERO_SCOPES`.
4. Start with a Xero Demo Company when testing write or delete operations.
