# Korea Data.go.kr MCP Servers Setup

This repository provides six independently packaged MCP servers for Korea's Public Data Portal (`data.go.kr`), runnable via `uvx` or `pip` (Python >= 3.10).

## Configuration

Obtain an API key from `data.go.kr` and configure the servers you need with pinned package versions:

```json
{
  "mcpServers": {
    "data-go-mcp.nps-business-enrollment": {
      "command": "uvx",
      "args": ["data-go-mcp.nps-business-enrollment==0.2.0"],
      "env": { "API_KEY": "your-data-go-kr-api-key" }
    },
    "data-go-mcp.nts-business-verification": {
      "command": "uvx",
      "args": ["data-go-mcp.nts-business-verification==0.2.0"],
      "env": { "API_KEY": "your-data-go-kr-api-key" }
    },
    "data-go-mcp.fsc-financial-info": {
      "command": "uvx",
      "args": ["data-go-mcp.fsc-financial-info==0.2.0"],
      "env": { "API_KEY": "your-data-go-kr-api-key" }
    }
  }
}
```

Additional available servers: `data-go-mcp.pps-narajangteo==0.1.1`, `data-go-mcp.presidential-speeches==0.1.0`, and `data-go-mcp.msds-chemical-info==0.1.1`.
