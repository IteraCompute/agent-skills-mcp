# TradingMCP Setup Guide

TradingMCP (`tradingview-mcp`) provides 13 market analysis tools over `stdio` (and `streamable-http` for Docker/remote use), covering quotes, options chains, smart-money proxies, strategy backtesting, and financial news sentiment.

## Prerequisites
- `uv` installed and Python 3.10–3.13 available (Python 3.14 is not yet supported).
- Optional: a free `MARKETAUX_API_TOKEN` from marketaux.com for `financial_news` and `market_sentiment`.

## Configuration
Because the PyPI package is an older release, install from the pinned commit (`e63079c60905ba845302a24093737637db908f80`) using `uvx`:

```json
{
  "mcpServers": {
    "tradingmcp": {
      "command": "uvx",
      "args": [
        "--python",
        "3.13",
        "--from",
        "git+https://github.com/atilaahmettaner/tradingmcp@e63079c60905ba845302a24093737637db908f80",
        "tradingview-mcp"
      ],
      "env": {
        "MARKETAUX_API_TOKEN": "your-optional-marketaux-api-token"
      }
    }
  }
}
```
