# StackQL MCP Server Setup

StackQL MCP (v1.0.888) lets AI assistants query and manage cloud and SaaS APIs using SQL. It starts in `safe` mode by default (`SELECT` queries run freely; mutating operations require approval).

## Option 1: Run with `npx` (Pinned Version)

```json
{
  "mcpServers": {
    "stackql": {
      "command": "npx",
      "args": ["-y", "@stackql/mcp-server@1.0.888"],
      "env": {
        "AWS_ACCESS_KEY_ID": "YOUR_AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY": "YOUR_AWS_SECRET_ACCESS_KEY"
      }
    }
  }
}
```

## Option 2: Run with `uvx` or Docker

```bash
uvx stackql-mcp-server==1.0.888
# or
docker run -i --rm stackql/stackql-mcp
```

## Credentials
- Provide standard cloud/SaaS environment variables (such as `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`) in your MCP config, or store them in `~/.stackql/.env`.
- On first run, the launcher downloads the signed `.mcpb` bundle for your OS/arch and verifies its SHA-256 hash against `platforms.json`.
