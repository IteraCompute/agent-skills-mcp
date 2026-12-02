# AntV MCP Server Chart Setup

`@antv/mcp-server-chart` (`0.9.11`) provides 27 visualization tools over `stdio`, `sse`, and `streamable` transports.

## Optional Environment Variables
- `VIS_REQUEST_SERVER`: Chart rendering endpoint (defaults to `https://antv-studio.alipay.com/api/gpt-vis`; set to your self-hosted `GPT-Vis-SSR` URL for private deployments so chart data never leaves your network).
- `SERVICE_ID`: Optional tracking identifier for AntV mini-program records.
- `DISABLED_TOOLS`: Optional comma-separated list of tool names to disable.

Requires Node.js >= 18.
