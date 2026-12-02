# MetaTrader MCP Server Setup

Connect your MCP client to a local **MetaTrader 5** terminal (Windows) using pinned package version `0.5.1`.

## Prerequisites

1. **Python 3.10+** and **uv** (`pip install uv`) or **pip**
2. **MetaTrader 5** desktop terminal installed and logged in
3. In MetaTrader 5, enable **Tools → Options → Expert Advisors → Allow algorithmic trading**

## Installation

Install the pinned release via `pip` or run directly with `uvx`:

```bash
pip install metatrader-mcp-server==0.5.1
```

## MCP Client Configuration (stdio)

```json
{
  "mcpServers": {
    "metatrader": {
      "command": "uvx",
      "args": [
        "metatrader-mcp-server==0.5.1",
        "--login", "YOUR_MT5_LOGIN",
        "--password", "YOUR_MT5_PASSWORD",
        "--server", "YOUR_MT5_SERVER",
        "--transport", "stdio"
      ]
    }
  }
}
```

If MT5 is installed in a non-default location, append `"--path", "C:\\Program Files\\MetaTrader 5\\terminal64.exe"`.

## Safety Note

This server can execute real trades immediately. Start with a **MetaTrader demo account** before using live credentials.
