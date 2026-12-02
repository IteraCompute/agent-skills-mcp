# AI-Trader MCP Server Setup

Run the `ai-trader` MCP server (v0.3.4) over stdio using `uvx` or a Python virtual environment.

## Option 1: Run with `uvx` (Pinned Version)

```json
{
  "mcpServers": {
    "ai-trader": {
      "command": "uvx",
      "args": ["--from", "ai-trader==0.3.4", "python", "-m", "ai_trader.mcp"]
    }
  }
}
```

## Option 2: Install via `pip`

```bash
pip install "ai-trader==0.3.4"
python -m ai_trader.mcp
```

## Notes
- Note: `TA-Lib` may require system libraries installed prior to `pip` / `uvx` build if prebuilt wheels are unavailable for your platform.
- Provides `run_backtest`, `quick_backtest`, `fetch_market_data`, and `list_strategies` tools.
