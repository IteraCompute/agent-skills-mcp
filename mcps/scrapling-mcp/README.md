# Scrapling MCP Server (`scrapling[ai]==0.5.2`)

Official 17-tool MCP server from `D4Vinci/Scrapling` for HTTP requests with TLS fingerprint impersonation, stealth browser rendering, ARIA snapshot extraction, browser actions, network history inspection, and prompt-injection-sanitized Markdown/HTML extraction.

## Prerequisites

- Python >= 3.10 and `uv` (`uvx`)
- One-time browser runtime installation if using browser tools:
  ```bash
  uvx --from "scrapling[ai]==0.5.2" scrapling install
  ```

## Usage

- **stdio (default, recommended for desktop/coding clients):**
  Run `uvx --from "scrapling[ai]==0.5.2" scrapling-mcp` (see `mcp.json`).
- **Streamable HTTP mode:**
  Pass `--http --host 127.0.0.1 --port 8000` and set `SCRAPLING_MCP_AUTH_TOKEN` (required by default unless `--no-auth` is explicitly supplied; pass `--allowed-host` when exposed beyond localhost).
- **Optional custom browser:** Set `SCRAPLING_EXECUTABLE_PATH` to an existing Chromium-compatible executable path.
