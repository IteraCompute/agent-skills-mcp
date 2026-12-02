# Security & Quality Audit — Draw.io MCP Server

- **Upstream**: `lgazo/drawio-mcp-server` (`.`)
- **Pinned Commit**: `7fcbb85f0f350fae2e00229b523d9819b3919daf`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `356` (`4,728,743` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 18`

## AI Security & Quality Review

## Audit Summary

- **Pinned Commit**: `7fcbb85f0f350fae2e00229b523d9819b3919daf`
- **Verdict**: `PASS`
- **License**: `MIT`
- **Package Version**: `2.6.0` (`packages/drawio-mcp-server/package.json`)

### Inspected Files
- `package.json`, `Dockerfile`, `README.md`, `CONFIG.md`, `packages/drawio-mcp-server/package.json`, `packages/drawio-mcp-server/src/index.ts`, `packages/drawio-mcp-dev-proxy/package.json`, `packages/drawio-mcp-dev-proxy/scripts/install-caddy.mjs`, `packages/drawio-mcp-extension/package.json`, `packages/drawio-mcp-claude-plugin/commands/drawio-open.md`

### Preflight Findings Disposition
- `high` (`npm-lifecycle-hook` in `packages/drawio-mcp-dev-proxy/package.json` & `packages/drawio-mcp-extension/package.json`): Both are `"private": true` monorepo workspace packages excluded from the published `drawio-mcp-server` npm package and Docker `--prod` runtime. `install-caddy.mjs` downloads Caddy v2.8.4 with strict SHA-512 checksum verification, and `wxt prepare` generates extension types.
- `medium` (`shell-exec-call` across test files, `scripts/release.mjs`, `install-caddy.mjs`, and `packages/drawio-mcp-claude-plugin/commands/drawio-open.md`): Inspected `drawio-open.md:31`—it passes `$URL` via `process.argv[1]` to `spawn()` specifically to prevent shell injection. Remaining calls are Jest/Node test harnesses and dev/release scripts.
- `medium` (`large-non-text-asset`, `.roam/index.db`): Local code-graph index DB in the repo, unused at runtime.

### Permissions, Environment Variables & Caveats
- **Env Vars / Flags**: Optional `DRAWIO_MCP_EDITOR`, `DRAWIO_MCP_HTTP_PORT` (default `3000`), `DRAWIO_MCP_EXTENSION_PORT` (default `3333`), `DRAWIO_MCP_HOST` (default `127.0.0.1`), `DRAWIO_MCP_EXPORT_DIR`, `DRAWIO_MCP_TLS`.
- **Security Posture**: Includes explicit `Host`/`Origin` validation on `/mcp` and WebSocket handshakes, loopback binding by default, and export directory path confinement.
