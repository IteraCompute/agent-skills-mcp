# Atlassian MCP Server (v2.0.0)

Official cloud-hosted remote Streamable HTTP MCP server for Atlassian Cloud products (Jira, Confluence, Jira Service Management, Bitbucket, Compass, and Loom).

## Endpoint
Connect directly via Streamable HTTP:
- **URL**: `https://mcp.atlassian.com/v2/mcp`

## Authentication
- **Interactive clients (OAuth 2.1)**: Connect using the HTTP URL above and complete browser OAuth sign-in when prompted.
- **Headless / API token**: Pass an `Authorization` header (`Bearer <YOUR_SERVICE_ACCOUNT_KEY>` or `Basic <base64(email:api_token)>`) if enabled by your Atlassian org admin.
- **Stdio-only clients**: Bridge via `npx -y mcp-remote https://mcp.atlassian.com/v2/mcp`.
