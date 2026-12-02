# Ui.Vision RPA MCP Server (`uivision-mcp-bridge`)

## Prerequisites
- Node.js >= 18
- Install the **Ui.Vision RPA** browser extension (Chrome, Edge, or Firefox).
- Optional: Install Ui.Vision XModules for desktop mouse/keyboard automation.

## Setup
1. Add the MCP configuration (pinned to `uivision-mcp-bridge@1.7.18`) to your MCP client, or run `npx uivision-mcp-bridge@1.7.18 --setup` to auto-register supported clients.
2. Open the Ui.Vision browser side panel -> **Settings -> AI -> MCP bridge** and enable the bridge on port `50888` (configurable via `UIVISION_MCP_PORT`).
3. Click **Test** to verify connection. Modern browsers authenticate automatically via extension origin; if prompted for a fallback token, check `~/.uivision_mcp_token` or set `UIVISION_MCP_TOKEN`.
4. Keep the side panel open (or allow `open_panel` to reopen it) while running `run_macro`, `browser_snapshot`, or `screenshot`.
