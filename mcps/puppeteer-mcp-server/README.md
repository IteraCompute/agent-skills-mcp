# Puppeteer MCP Server (v0.7.2)

Browser automation MCP server supporting both new Puppeteer-managed Chromium instances and active Chrome tabs via remote debugging.

## Prerequisites

- Node.js 20+
- Chrome/Chromium (managed by Puppeteer or launched with `--remote-debugging-port=9222` for active tab attachment)

## Run via npx (stdio)

```bash
npx -y puppeteer-mcp-server@0.7.2
```

Add the `mcpServers` block with `puppeteer-mcp-server@0.7.2` to your MCP client configuration. Note that browser sessions launch with relaxed CORS/site-isolation flags (`--disable-web-security`), so restrict use to trusted workflows.
