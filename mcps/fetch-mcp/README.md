# Fetch MCP Server

Official MCP server for retrieving web pages and converting HTML content to Markdown for LLM consumption.

## Requirements
- Python >= 3.11.5 (automatically provisioned when running via `uvx`)
- Optional: Node.js for Readability.js extraction (disable with `--no-readability-js` to stay pure Python)

## Setup
Use `uvx` to run `mcp-server-fetch==2026.11.27` over stdio (see `mcp_config_json`).

## Useful CLI Flags & Environment Variables
- `--allowed-hosts <host1> <host2>`: Restrict fetches to specific domains (`*.example.com`) or IP literals.
- `--allow-private-ips`: Disabled by default for SSRF protection; add only if intentionally fetching local/intranet services.
- `--ignore-robots-txt`: Disable `robots.txt` checks on autonomous tool calls.
- `--no-readability-js`: Force pure-Python HTML extraction without invoking Node.js.
- `--proxy-url` / `HTTP_PROXY` / `HTTPS_PROXY` / `ALL_PROXY`: Optional proxy configuration.
- `FETCH_TIMEOUT_MS` or `--timeout-ms`: Request timeout in milliseconds (100–600000, default 30000).
