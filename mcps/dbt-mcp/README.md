# dbt MCP Server Setup

## Prerequisites
- Python 3.12–3.14 and [`uv`](https://docs.astral.sh/uv/) (or `pip`)
- Access to a dbt Core/Fusion project directory and/or a dbt Platform account with a service token.

## MCP Client Configuration
Add to your MCP client configuration using `uvx`:

```json
{
  "mcpServers": {
    "dbt-mcp": {
      "command": "uvx",
      "args": ["dbt-mcp==2.10.3"],
      "env": {
        "DBT_HOST": "cloud.getdbt.com",
        "DBT_PROD_ENV_ID": "your-production-environment-id",
        "DBT_USER_ID": "your-user-id",
        "DBT_TOKEN": "your-dbt-service-token",
        "DBT_PROJECT_DIR": "/path/to/your/dbt/project"
      }
    }
  }
}
```

## Optional Tool Controls
Use `DISABLE_TOOLS` or `DBT_MCP_ENABLE_*` environment variables to scope which tool groups (SQL, Semantic Layer, Discovery, Admin API, dbt CLI, Codegen, LSP) are exposed.
