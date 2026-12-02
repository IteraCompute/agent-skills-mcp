# 12306-mcp Setup

Requires Node.js >= 18 and outbound network access to `12306.cn` (no API keys or login credentials required).

- **stdio (recommended for desktop clients):** Run `npx -y 12306-mcp@0.3.10`.
- **HTTP / SSE mode:** Pass `--port 8080` (and optionally `--host 127.0.0.1`) to expose Streamable HTTP and SSE endpoints.
