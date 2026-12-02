# Apple Health MCP Server Setup

Requires Node.js 22+ and an unzipped CSV export from the **Simple Health Export CSV** iOS app.

```json
{
  "mcpServers": {
    "apple-health": {
      "command": "npx",
      "args": ["-y", "@neiltron/apple-health-mcp@1.4.5"],
      "env": {
        "HEALTH_DATA_DIR": "/path/to/your/unzipped/health-export"
      }
    }
  }
}
```

## Environment Variables
- `HEALTH_DATA_DIR` (required): Path to the directory containing your exported Apple Health CSV files.
- `MAX_MEMORY_MB` (optional): In-memory DuckDB limit in MB (default: `2048`).
- `CACHE_SIZE` (optional): Maximum number of cached query results (default: `100`).

## Available Tools
- `health_schema`: Discover available CSV tables, columns, units, and sample rows.
- `health_query`: Run read-only DuckDB `SELECT` analytical queries (JSON, CSV, or summary output).
- `health_report`: Generate weekly, monthly, or custom date-range health summaries.
