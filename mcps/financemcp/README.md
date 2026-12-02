# FinanceMCP Setup

Multi-source financial data MCP server (`finance-mcp@4.11.2`) providing 19 tools across A-shares, HK/US equities, funds, convertible bonds, macro indicators, crypto, and financial news.

## Local Stdio Configuration (`npx`)

```json
{
  "mcpServers": {
    "finance-mcp": {
      "command": "npx",
      "args": ["-y", "finance-mcp@4.11.2"],
      "env": {
        "TUSHARE_TOKEN": "YOUR_TUSHARE_TOKEN",
        "QVERIS_API_KEY": "YOUR_QVERIS_API_KEY",
        "TWINGLY_API_KEY": "YOUR_TWINGLY_API_KEY",
        "FINANCE_SOURCE_PRIORITY": "tushare,twingly,qveris,binance"
      }
    }
  }
}
```

## Notes

- All three API credentials are optional depending on the tools you use; Binance public K-lines and public news search work without keys.
- Note that the author's public hosted endpoint is currently paused; use local stdio (`npx`) or self-host Streamable HTTP via the repository `Dockerfile`.
