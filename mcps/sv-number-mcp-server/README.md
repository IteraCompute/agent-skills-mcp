# SV Number MCP Server Setup

Provides AI agents with virtual phone numbers across 200+ countries for receiving SMS verification codes, plus local RFC 6238 TOTP code generation.

## Prerequisites
- Node.js >= 18 (`npx`).
- An API key from [sms-verification-number.com](https://sms-verification-number.com/en/user/profile/) with a funded balance.

## Configuration
Add the pinned npm package configuration to your MCP client (`claude_desktop_config.json`, Cursor, or `.mcp.json`):

```json
{
  "mcpServers": {
    "sv-number": {
      "command": "npx",
      "args": ["-y", "sv-number-mcp@1.0.3"],
      "env": {
        "SVN_API_KEY": "your_svn_api_key_here",
        "SVN_LANG": "en"
      }
    }
  }
}
```

### Optional Environment Variables
- `SVN_API_BASE`: Override the API endpoint base URL.
- `SVN_POLL_SECONDS`: Polling interval in seconds for `wait_for_code` (default `4`).
