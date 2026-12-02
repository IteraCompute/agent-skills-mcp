# mcp-proxy Setup

Run `mcp-proxy` via `uvx` (`uvx mcp-proxy==0.15.2`) or install with `uv tool install mcp-proxy==0.15.2`.

- **stdio to SSE/Streamable HTTP:** Pass the remote server URL (add `--transport=streamablehttp` for Streamable HTTP) and optionally set `API_ACCESS_TOKEN` for Bearer authentication.
- **SSE/Streamable HTTP to stdio:** Pass a local stdio command (e.g., `mcp-proxy --port=8080 -- uvx mcp-server-fetch`), optionally setting `MCP_PROXY_AUTH_TOKEN` to require inbound Bearer auth.
