# Phone Harness MCP Setup

Drive cloud-hosted real iPhones and Android emulators from any MCP client using `phone-harness-mcp==0.1.0`.

## Prerequisites

1. **Python 3.10+** and **uv** (`pip install uv`)
2. A **Phone Harness Cloud** account and API key (`pck_...`) from [phone-harness.com/dashboard](https://phone-harness.com/dashboard)

## Installation

Run directly via `uvx` or install with `pip`:

```bash
pip install phone-harness-mcp==0.1.0
```

## MCP Client Configuration (stdio)

```json
{
  "mcpServers": {
    "phone-harness": {
      "command": "uvx",
      "args": ["phone-harness-mcp==0.1.0"],
      "env": {
        "PHONE_HARNESS_API_KEY": "your-phone-harness-api-key"
      }
    }
  }
}
```

## Remote Streamable HTTP Alternative

You can also connect directly to the hosted Streamable HTTP endpoint (`https://mcp.phone-harness.com/mcp`) using OAuth or a Bearer API key.
