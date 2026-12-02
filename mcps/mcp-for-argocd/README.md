# Argo CD MCP Server Setup

## Prerequisites
- Node.js 18+
- An Argo CD instance with API access and an API token (`ARGOCD_API_TOKEN`).

## MCP Client Configuration (stdio)
Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "argocd-mcp": {
      "command": "npx",
      "args": ["-y", "argocd-mcp@0.9.0", "stdio"],
      "env": {
        "ARGOCD_BASE_URL": "https://your-argocd-instance.example.com",
        "ARGOCD_API_TOKEN": "your-argocd-api-token"
      }
    }
  }
}
```

## Read-Only Mode
To disable mutating operations (`create_application`, `update_application`, `delete_application`, `sync_application`, `run_resource_action`), add `"MCP_READ_ONLY": "true"` to `env`.
