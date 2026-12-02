# Security & Quality Audit — Apify MCP Server

- **Upstream**: `apify/apify-mcp-server` (`.`)
- **Pinned Commit**: `b70902e771cf189cf72a5965b661230ee20af516`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `470` (`5,677,707` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 5`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b70902e771cf189cf72a5965b661230ee20af516`
- **Package / Version**: `@apify/actors-mcp-server` `0.23.0` (`MIT`)

## Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/stdio.ts`, `src/telemetry.ts`, `src/instrument.ts`
- `.github/scripts/before-beta-release.js`, `evals/runner/run.ts`, `scripts/dev_standby.js`

## Preflight Findings Disposition
- **5x Medium (`shell-exec-call`)**:
  - `.github/scripts/before-beta-release.js:2,26`: CI release helper executing `pnpm view @apify/actors-mcp-server versions --json`. Not shipped in runtime `dist/`.
  - `evals/runner/run.ts:27,102`: Evaluation harness reading `git rev-parse --abbrev-ref HEAD`. Not part of MCP runtime.
  - `scripts/dev_standby.js:7`: Local dev watcher spawning `pnpm` workspace build/server processes. Not part of MCP runtime.

## Permissions, Env Vars & Caveats
- **Env Vars**: `APIFY_TOKEN` (optional for docs/search tools, required for Actor execution; also falls back to `~/.apify/auth.json` if `apify login` was run), `TOOLS`, `ACTORS`, `UI_MODE`, `TELEMETRY_ENABLED`.
- **Telemetry Caveat**: Segment analytics (`src/telemetry.ts`) and Sentry error tracking (`src/instrument.ts`) are enabled by default in stdio mode (explicitly documented in `README.md`, tokens masked via `maskAccessKeyTokens`). Set `--telemetry-enabled=false` or `TELEMETRY_ENABLED=false` to disable.
- **Cost & Scope**: Calling Apify Actors bills against the user's Apify account; full-permission Actors require explicit approval in Apify Console.
