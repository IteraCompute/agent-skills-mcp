# Microsoft SQL Server MCP Server Setup

Run the server using `uvx` with the pinned PyPI package `microsoft-sql-server-mcp==0.1.1` (requires `freetds` on macOS or `freetds-dev` on Linux).

## Claude Desktop / Client Configuration

```json
{
  "mcpServers": {
    "mssql": {
      "command": "uvx",
      "args": ["--from", "microsoft-sql-server-mcp==0.1.1", "mssql_mcp_server"],
      "env": {
        "MSSQL_SERVER": "localhost",
        "MSSQL_DATABASE": "your_database",
        "MSSQL_USER": "your_username",
        "MSSQL_PASSWORD": "your_password"
      }
    }
  }
}
```

By default, only single read-only `SELECT` / `WITH` queries are allowed. Pair with a least-privilege SQL login; only set `MSSQL_ALLOW_WRITES=1` if writes are explicitly required.
