# Coolify MCP Server Setup

## Prerequisites
- Node.js 20+
- A running Coolify v4 instance and an API token (Coolify -> Keys & Tokens -> API tokens).

## MCP Client Configuration
Add the following to your MCP client configuration:

```json
{
  "mcpServers": {
    "coolify": {
      "command": "npx",
      "args": ["-y", "@masonator/coolify-mcp@3.10.1"],
      "env": {
        "COOLIFY_BASE_URL": "https://your-coolify-instance.example.com",
        "COOLIFY_ACCESS_TOKEN": "your-coolify-api-token"
      }
    }
  }
}
```

## Verify Configuration
Run the built-in diagnostic check:

```bash
COOLIFY_BASE_URL="https://your-coolify-instance.example.com" COOLIFY_ACCESS_TOKEN="your-coolify-api-token" npx -y @masonator/coolify-mcp@3.10.1 doctor
```
