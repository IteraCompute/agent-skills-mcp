# DuckDuckGo MCP Server (`duckduckgo-mcp-server==0.7.0`)

## Prerequisites
- Python >= 3.10 and `uv` (`uvx`) installed. No API key is required.

## Setup
1. Add the JSON block above to your MCP client config (`claude_desktop_config.json`, `.mcp.json`, or Cursor MCP settings).
2. Customize optional environment variables such as `DDG_SAFE_SEARCH` (`STRICT`, `MODERATE`, `OFF`), `DDG_REGION` (e.g. `us-en`, `cn-zh`), or `DDG_PARSE_MODE` (`text`, `main`, `markdown`).
3. Optional `[browser]` extra (`curl_cffi`) can be installed if DuckDuckGo or target sites enforce TLS-fingerprint bot checks.
