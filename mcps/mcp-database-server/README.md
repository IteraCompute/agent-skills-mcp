# MCP Database Server Setup

Run the ExecuteAutomation multi-database MCP server using `npx` with a pinned package version (`1.1.0`).

## SQLite Configuration

```json
{
  "mcpServers": {
    "database": {
      "command": "npx",
      "args": [
        "-y",
        "@executeautomation/database-server@1.1.0",
        "/path/to/your/database.db"
      ]
    }
  }
}
```

## PostgreSQL / MySQL / SQL Server

Pass the corresponding connection flags in `args`:
- PostgreSQL: `["-y", "@executeautomation/database-server@1.1.0", "--postgresql", "--host", "localhost", "--database", "your_db", "--user", "your_user", "--password", "your_password"]`
- MySQL: `["-y", "@executeautomation/database-server@1.1.0", "--mysql", "--host", "localhost", "--database", "your_db", "--port", "3306", "--user", "your_user", "--password", "your_password"]`
- SQL Server: `["-y", "@executeautomation/database-server@1.1.0", "--sqlserver", "--server", "localhost", "--database", "your_db", "--user", "your_user", "--password", "your_password"]`

Always connect using a least-privilege database user.
