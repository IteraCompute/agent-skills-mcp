# Security & Quality Audit — Spotify MCP Server

- **Upstream**: `marcelmarais/spotify-mcp-server` (`.`)
- **Pinned Commit**: `8c772fe5628bb63df41ed1358f6d84d20422e49a`
- **License**: `MIT`
- **Category**: `audio-speech-music`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `33` (`247,846` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security & Quality Audit — `spotify-mcp-server`

- **Pinned Commit**: `8c772fe5628bb63df41ed1358f6d84d20422e49a`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `Dockerfile`, `src/index.ts`, `src/server.ts`, `src/utils.ts`, `src/http.ts`, `src/auth.ts`, `test/mcp.test.js`, `README.md`

### Preflight Findings Disposition
- **Medium (`shell-exec-call`) at `test/mcp.test.js:2`**: `spawn` from `node:child_process` is used exclusively inside the Node test runner (`node --test`) to verify stdio startup and clean exit of `build/index.js`. No shell execution occurs in production source under `src/`.

### Functionality & Permissions
- Genuine MCP server (`@modelcontextprotocol/server` v2.3.1) exposing 31 Spotify read, playback, album, and playlist management tools over `stdio` or Streamable HTTP (`MCP_TRANSPORT=http`).
- Supports local OAuth2 (`spotify-config.json` written atomically with `0o600` permissions) or stateless per-request Bearer OAuth (`MCP_AUTH=spotify`, RFC 9728 protected-resource metadata) with loopback DNS-rebinding guards in `src/http.ts`.
- **Required Configuration**: Spotify Developer app credentials in `spotify-config.json` (stdio mode) or OAuth Bearer tokens (HTTP mode).
- **Caveats**: Requires Node.js `>=26.8.1`, a Spotify Premium account for playback control, and building from source (`npm ci && npm run build`) or Docker.
