# Browser MCP Setup Guide

Run `@browsermcp/mcp` over stdio (requires Node.js >= 24 and the Browser MCP Chrome extension installed and paired):

```json
{
  "mcpServers": {
    "browsermcp": {
      "command": "npx",
      "args": ["-y", "@browsermcp/mcp@2.5.0"]
    }
  }
}
```

### Pairing & Optional Environment Variables
1. Install the Browser MCP Chrome extension from the Chrome Web Store (or load a self-built `apps/extension/.output/chrome-mv3`).
2. On first tool invocation, verify the 6-digit pairing code in the extension popup and click **Allow**.
3. Optional environment variables:
   - `BROWSER_MCP_HOME`: Override the daemon state directory (defaults to `~/.browsermcp`).
   - `BROWSER_MCP_EXTENSION_IDS`: Comma-separated list of self-built extension IDs to allow.
