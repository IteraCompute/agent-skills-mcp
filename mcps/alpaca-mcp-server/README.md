# Alpaca MCP Server Setup

Alpaca's official MCP server (v2.4.1) connects AI assistants to Alpaca's Trading and Market Data APIs over stdio.

## Configuration (`uvx` Pinned Version)

```json
{
  "mcpServers": {
    "alpaca": {
      "command": "uvx",
      "args": ["alpaca-mcp-server==2.4.1"],
      "env": {
        "ALPACA_API_KEY": "YOUR_ALPACA_API_KEY",
        "ALPACA_SECRET_KEY": "YOUR_ALPACA_SECRET_KEY",
        "ALPACA_PAPER_TRADE": "true"
      }
    }
  }
}
```

## Environment Variables
- `ALPACA_API_KEY` (required): Your Alpaca API key.
- `ALPACA_SECRET_KEY` (required): Your Alpaca API secret key.
- `ALPACA_PAPER_TRADE` (optional, default `true`): Keep `true` for paper trading; set `false` only for live trading.
- `ALPACA_TOOLSETS` (optional): Comma-separated subset of toolsets (e.g., `stock-data,crypto-data`) to restrict exposed tools.
