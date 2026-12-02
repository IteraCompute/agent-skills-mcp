# Security & Quality Audit — SearXNG MCP Server

- **Upstream**: `ihor-sokoliuk/mcp-searxng` (`.`)
- **Pinned Commit**: `4b3f5c48e16803509db87d5a62da4897c0990d59`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `149` (`2,195,477` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 22`

## AI Security & Quality Review

## Security Audit: mcp-searxng

- **Pinned Commit:** `4b3f5c48e16803509db87d5a62da4897c0990d59`
- **Verdict:** `PASS`
- **Package Version:** `2.12.0` (`package.json`, MIT License)
- **Inspected Files:** `package.json`, `Dockerfile`, `README.md`, `src/cli.ts`, `src/index.ts`, `src/url-reader.ts`, `src/credential-output.ts`, `scripts/verify-packed-consumer.mjs`, `scripts/publish-mcp-registry.mjs`

### Preflight Disposition
- **0 critical, 4 high, 22 medium** findings — all located exclusively in `__tests__/` and `scripts/`, with zero findings in runtime `src/`:
  - `raw-public-ip-url` (2 high in `__tests__/unit/url-security.test.ts`): Unit tests asserting `assertUrlAllowed()` blocks `http://100.64.0.1/`.
  - `sensitive-credential-path` (1 high in `scripts/verify-packed-consumer.mjs`): Creates a blank `user.npmrc` inside an isolated `mkdtempSync` directory for npm pack verification; never reads host credentials.
  - `shell-exec-call` (22 medium in `__tests__/` and `scripts/`): Vitest/tsx CLI spawn tests and release/verification scripts (`execFile` / `spawnSync` without shell interpolation).

### Security & Functionality Assessment
- Genuine TypeScript/Node.js (`>=22`) MCP server connecting to an operator-configured SearXNG instance (`searxng_web_search`, suggestions, instance info, HTML/PDF URL reading).
- Runtime code enforces SSRF validation (`url-security.ts`), bounded downloads, and output credential sanitization (`credential-output.ts`, `diagnostic-sanitizer.ts`).

### Required Permissions & Environment Variables
- Required: `SEARXNG_URL` (URL of a trusted/self-hosted SearXNG instance with JSON format enabled).
- Optional: HTTP transport settings (`MCP_HTTP_PORT`, bearer/OAuth config), proxy/browser-solver env vars if configured.

### Caveats
- Point `SEARXNG_URL` only to an instance you operate or trust; `web_url_read` fetches external web pages/PDFs subject to the built-in SSRF policy.
