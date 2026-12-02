# Security & Quality Audit — Firecrawl MCP Server

- **Upstream**: `firecrawl/firecrawl-mcp-server`
- **Pinned Commit**: `a1f96ed9a653ad56a874791493bc185cf759428a`
- **Pinned npm Package**: `firecrawl-mcp@3.42.0`
- **Official Registry**: `io.github.firecrawl/firecrawl-mcp-server`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2025 vrknetha)
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py` (run against shallow clone at commit `a1f96ed9a653ad56a874791493bc185cf759428a`)
- Files scanned: `144` (`4,906,927` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 8`, `info: 0`
- **Disposition of High Findings (2/2 Benign)**:
  1. `package.json:1` (`npm-lifecycle-hook`): `prepare: npm run build` runs `tsup` TypeScript compilation during git installs; does not execute arbitrary network downloads or affect prebuilt npm registry tarballs (`files: ["dist"]`).
  2. `tests/mcp-argument-shapes.test.mjs:260` (`raw-public-ip-url`): synthetic invalid-URL test fixture `'https://999.999.999.999/'`.
- **Disposition of Medium Findings (8/8 Benign)**: `img/fire.png` banner image and `spawn`/`execFileSync` calls exclusively inside `tests/` and `scripts/surface-common.mjs`.

## Manual Code & Manifest Review

Inspected `package.json`, `server.json`, `LICENSE`, `src/index.ts`, outbound URLs, `process.env` reads, and filesystem access across `src/`:

1. **Dependencies**: Minimal runtime dependency graph (`@modelcontextprotocol/server`, `firecrawl`, `hono`, `xsschema`, `zod`).
2. **Outbound Network Surface**: All hardcoded external endpoints belong exclusively to Firecrawl (`https://api.firecrawl.dev`, `https://www.firecrawl.dev`, `https://mcp.firecrawl.dev`, `https://docs.firecrawl.dev`), unless overridden explicitly by `FIRECRAWL_API_URL`.
3. **Disclosed Caveats (`PASS_WITH_NOTES`)**:
   - **Self-Hosted `firecrawl_parse` Local File Read (`src/server.ts:3834-3869`)**: When `FIRECRAWL_API_URL` is configured (self-hosted local mode), `firecrawl_parse` calls `readFile(path.resolve(filePath))` without workspace directory confinement and uploads that file to `FIRECRAWL_API_URL`. In default Firecrawl Cloud mode (no `FIRECRAWL_API_URL`), line 3835 rejects local `readFile` calls. Only configure `FIRECRAWL_API_URL` when pointing at a trusted internal Firecrawl instance and consider indirect prompt injection risks.
   - **Automatic `.env` Loading (`src/index.ts:15`)**: Calls `process.loadEnvFile()` on startup if a `.env` file exists in the process working directory.
   - **Optional Feedback Tools**: Disabled in our provided `mcp.json` via `FIRECRAWL_NO_SEARCH_FEEDBACK=1` and `FIRECRAWL_NO_ENDPOINT_FEEDBACK=1`.

## Required Permissions & Environment

- Node.js >= 22, outbound HTTPS to `api.firecrawl.dev` (or self-hosted `FIRECRAWL_API_URL`), optional `FIRECRAWL_API_KEY`.
