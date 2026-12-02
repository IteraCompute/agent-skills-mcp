# Financial Datasets MCP Server Setup

1. Clone the repository and install dependencies with `uv` (Python 3.11+ required):

```bash
git clone https://github.com/financial-datasets/mcp-server financial-datasets-mcp-server
cd financial-datasets-mcp-server
uv sync
```

2. Obtain an API key from [financialdatasets.ai](https://www.financialdatasets.ai/) and configure your MCP client:

```json
{
  "mcpServers": {
    "financial-datasets": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/financial-datasets-mcp-server",
        "run",
        "server.py"
      ],
      "env": {
        "FINANCIAL_DATASETS_API_KEY": "your-financial-datasets-api-key"
      }
    }
  }
}
```
