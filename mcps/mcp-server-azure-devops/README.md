# Azure DevOps MCP Server Setup

Requires **Node.js >= 24.0.0**. Run via `npx` using the pinned package `@tiberriver256/mcp-server-azure-devops@0.2.0`.

## Configuration (PAT Authentication)

```json
{
  "mcpServers": {
    "azureDevOps": {
      "command": "npx",
      "args": ["-y", "@tiberriver256/mcp-server-azure-devops@0.2.0"],
      "env": {
        "AZURE_DEVOPS_ORG_URL": "https://dev.azure.com/your-org",
        "AZURE_DEVOPS_AUTH_METHOD": "pat",
        "AZURE_DEVOPS_PAT": "your-azure-devops-pat",
        "AZURE_DEVOPS_DEFAULT_PROJECT": "your-project"
      }
    }
  }
}
```

Set `"AZURE_DEVOPS_READ_ONLY": "true"` to restrict write operations, or use `"AZURE_DEVOPS_AUTH_METHOD": "azure-identity"` / `"azure-cli"` for Entra ID authentication.
