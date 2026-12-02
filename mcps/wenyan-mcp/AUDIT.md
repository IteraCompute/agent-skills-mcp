# Security & Quality Audit — Wenyan MCP Server

- **Upstream**: `caol64/wenyan-mcp` (`.`)
- **Pinned Commit**: `0336e0ca7a47a064824f2d01a6de937bf10b3ac7`
- **License**: `Apache-2.0`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `33` (`308,617` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security Audit: wenyan-mcp

- **Pinned Commit:** `0336e0ca7a47a064824f2d01a6de937bf10b3ac7`
- **Verdict:** `PASS`
- **Package Version:** `2.0.5` (`package.json`, package `@wenyan-md/mcp`, Apache-2.0 License)
- **Inspected Files:** `package.json`, `Dockerfile`, `README.md`, `run-inspector.js`, `src/index.ts`, `src/mcpServer.ts`, `src/publish.ts`, `src/utils.ts`

### Preflight Disposition
- **0 critical, 0 high, 1 medium, 0 info** finding:
  - `shell-exec-call` in `run-inspector.js` (line 3): Local development helper (`pnpm inspector`) that spawns `@modelcontextprotocol/inspector` against `./dist/index.js`. Excluded from the published `dist/` package (`"files": ["dist"]`).

### Security & Functionality Assessment
- Genuine STDIO MCP server built with `@modelcontextprotocol/sdk` and `@wenyan-md/core/wrapper`.
- Exposes four clear tools: `publish_article`, `list_themes`, `register_theme`, and `remove_theme`.
- Supports local publishing directly to WeChat Official Account APIs (`WECHAT_APP_ID` / `WECHAT_APP_SECRET`) or optional remote Wenyan Server client mode (`--server` and `--api-key` CLI flags).
- No prompt injection, hidden telemetry, or unsafe install scripts found.

### Required Permissions & Environment Variables
- Local mode: `WECHAT_APP_ID`, `WECHAT_APP_SECRET` (host IP must be allowlisted in WeChat MP admin backend); read access to referenced local Markdown/image files.
- Remote client mode (optional): `--server <url>` and `--api-key <key>`.

### Caveats
- `publish_article` accepts local file paths (`file`) or remote Markdown URLs (`content_url`) and uploads referenced images to the configured WeChat Official Account draft box.
