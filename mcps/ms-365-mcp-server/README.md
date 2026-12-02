# Microsoft 365 MCP Server Setup

Run the server over stdio using `npx` (Node.js >= 20 required). Because `semantic-release` injects the release version at publish time, pin the latest published npm version (e.g. `@softeria/ms-365-mcp-server@<version>`) in production:

```json
{
  "mcpServers": {
    "ms365": {
      "command": "npx",
      "args": ["-y", "@softeria/ms-365-mcp-server", "--read-only"],
      "env": {
        "MS365_MCP_CLIENT_ID": "<your-azure-client-id>",
        "MS365_MCP_TENANT_ID": "common"
      }
    }
  }
}
```

## Authentication & Flags
- **Interactive login**: Run `npx -y @softeria/ms-365-mcp-server --login` once to authenticate via Microsoft device code flow, or call the `login` MCP tool.
- **Work/School accounts**: Add `--org-mode` to `args` for Teams, SharePoint, and organization tools.
- **Least privilege**: Keep `--read-only`, use `--preset mail,calendar,files`, or restrict Graph permissions with `--allowed-scopes` (`MS365_MCP_ALLOWED_SCOPES`).
- **Custom Azure App (optional)**: Provide `MS365_MCP_CLIENT_ID`, `MS365_MCP_TENANT_ID`, and `MS365_MCP_CLIENT_SECRET` (required for `--app-mode` or GCC High `--cloud gcc-high`).
