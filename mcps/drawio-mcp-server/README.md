# Draw.io MCP Server Setup

Run the pinned npm package `drawio-mcp-server@2.6.0` (Node.js >= 20 required, v22+ recommended):

1. With the built-in Draw.io editor enabled (`--editor`), start via `npx -y drawio-mcp-server@2.6.0 --editor` and open `http://localhost:3000/` in your browser.
2. If you prefer connecting to `https://app.diagrams.net/` via the Chrome/Firefox browser extension instead, omit `--editor` (WebSocket bridge listens on `127.0.0.1:3333`; Firefox requires `--tls --tls-auto` or `--tls-cert/--tls-key`).
3. Optional environment variables: `DRAWIO_MCP_HTTP_PORT` (`3000`), `DRAWIO_MCP_EXTENSION_PORT` (`3333`), `DRAWIO_MCP_EXPORT_DIR`, and `DRAWIO_MCP_ALLOWED_HOSTS`.
