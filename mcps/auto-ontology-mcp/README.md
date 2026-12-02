# Auto Ontology MCP Setup

Requires Python 3.12+ and `uv` (`uvx`). Add the pinned commit configuration to your MCP client:

```json
{
  "mcpServers": {
    "auto-ontology": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/gogoymh/auto-ontology-mcp@f647efa3214a8d6ac930086b0e5d21a01cea21fe",
        "auto-ontology-mcp"
      ]
    }
  }
}
```

## Optional Database Drivers
For external databases beyond SQLite, pass `--with` in `args` (e.g., `psycopg[binary]` for PostgreSQL, `pymysql` for MySQL, `duckdb-engine` for DuckDB, or `oracledb` for Oracle).

## Optional Environment Variables
- `AUTO_ONTOLOGY_HOME`: Custom storage directory (defaults to `~/.auto-ontology-mcp`).
- `AUTO_ONTOLOGY_SCAN_TABLES`: Comma-separated table globs for schema profiling.
- `AUTO_ONTOLOGY_PII_COLUMNS`: Comma-separated column globs to exclude from sampling.
