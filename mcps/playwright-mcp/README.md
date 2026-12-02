# Playwright MCP (`@playwright/mcp`)

Official Microsoft Model Context Protocol server for browser automation using [Playwright](https://playwright.dev) structured accessibility snapshots.

- **Upstream Repository**: https://github.com/microsoft/playwright-mcp
- **Official MCP Registry ID**: `io.github.microsoft/playwright-mcp`
- **Audited Package Version**: `@playwright/mcp@0.0.86` (commit `1c3292069e5e04b6f206734eaa64464c6fc10cea`)
- **License**: `Apache-2.0`
- **Runtime Requirement**: Node.js >= 20

## Quick Setup

Copy [`mcp.json`](mcp.json) into your MCP client configuration (Antigravity, Claude Desktop, Cursor, VS Code, Windsurf, etc.). Notice the package version is explicitly pinned (`@playwright/mcp@0.0.86`) rather than floating `@latest`.

## Security & Operational Notes

- Runs locally over `stdio` without requiring API keys.
- Use isolated browser profiles (avoid pointing `--user-data-dir` at your daily authenticated browser profile unless strictly required).
- Review [`AUDIT.md`](AUDIT.md) before enabling in sensitive environments.
