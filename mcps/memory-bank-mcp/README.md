# Memory Bank MCP Server Setup

Run the pinned npm package `@allpepper/memory-bank-mcp@0.2.1` via `npx` and configure `MEMORY_BANK_ROOT` to a dedicated directory for your project memory banks:

```json
{
  "mcpServers": {
    "allpepper-memory-bank": {
      "command": "npx",
      "args": ["-y", "@allpepper/memory-bank-mcp@0.2.1"],
      "env": {
        "MEMORY_BANK_ROOT": "/path/to/memory-bank"
      }
    }
  }
}
```

Available tools include `memory_bank_read`, `memory_bank_write`, `memory_bank_update`, `list_projects`, and `list_project_files`.
