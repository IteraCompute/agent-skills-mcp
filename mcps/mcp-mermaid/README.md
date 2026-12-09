# MCP Mermaid Setup

`mcp-mermaid` (`0.4.1`) is a lightweight TypeScript Model Context Protocol (MCP) server that validates and renders Mermaid diagrams and charts locally via `mermaid-isomorphic` and Playwright Chromium, supporting `base64` PNG, inline `svg`, raw `mermaid`, local `file`, and optional shareable `mermaid.ink` URL outputs.

## Prerequisites

- **Node.js** `>=18`
- **Playwright Chromium**: Installed automatically via package `postinstall` (`playwright install --with-deps chromium`) on first install; on restricted/non-root Linux hosts, pre-install Chromium separately if `--with-deps` cannot invoke system package managers.

## Configuration

```json
{
  "mcpServers": {
    "mcp-mermaid": {
      "command": "npx",
      "args": ["-y", "mcp-mermaid@0.4.1"]
    }
  }
}
```

## Available Tools

- `generate_mermaid_diagram` — Validate and render Mermaid syntax with configurable `theme` (`default`, `base`, `forest`, `dark`, `neutral`), `look` (`classic` or `handDrawn`), `backgroundColor`, and `outputType` (`base64`, `svg`, `mermaid`, `file`, `svg_url`, `png_url`).

## Security Notes

- Prefer `base64`, `svg`, `mermaid`, or `file` for confidential architecture diagrams; `svg_url` and `png_url` encode the diagram source into public `https://mermaid.ink/...` links.
- Prefer default `stdio` transport. Optional `--transport sse` and `--transport streamable` HTTP servers do not enforce authentication and set permissive CORS (`origin: "*"`), so bind them strictly to `127.0.0.1` (`--host 127.0.0.1`) if used.
