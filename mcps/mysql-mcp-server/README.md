# MySQL MCP Server Setup

Run the pinned MySQL MCP server locally via `uvx` (Python >= 3.11) or `pip`:

```bash
pip install mysql-mcp-server==0.4.5
```

Or configure directly in your MCP client using `uvx`:

```json
{
  "mcpServers": {
    "mysql": {
      "command": "uvx",
      "args": ["--from", "mysql-mcp-server==0.4.5", "mysql_mcp_server"],
      "env": {
        "MYSQL_HOST": "localhost",
        "MYSQL_PORT": "3306",
        "MYSQL_USER": "your_mysql_user",
        "MYSQL_PASSWORD": "your_mysql_password",
        "MYSQL_DATABASE": "your_mysql_database"
      }
    }
  }
}
```

### Security Notes
- Use a dedicated MySQL user with minimal privileges (e.g. `SELECT`-only for read-only workflows).
- Omit `MYSQL_DATABASE` to enable multi-database mode.
- Configure `MYSQL_SSL_MODE=REQUIRED` (or `VERIFY_CA` / `VERIFY_IDENTITY`) for encrypted remote connections.
