# Security & Quality Audit — Obsidian MCP Server

- **Upstream**: `cyanheads/obsidian-mcp-server` (`.`)
- **Pinned Commit**: `2cc31859678d0354a4d6840b093aad7820d81820`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `242` (`3,845,563` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 21`

## AI Security & Quality Review

## Audit Summary (`obsidian-mcp-server`)

- **Pinned Commit:** `2cc31859678d0354a4d6840b093aad7820d81820`
- **Verdict:** `PASS_WITH_NOTES`

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`
- `scripts/devcheck.ts`
- `framework-skills/release-and-publish/SKILL.md`

### Preflight Findings Disposition
- **High (`sensitive-credential-path` in `framework-skills/release-and-publish/SKILL.md:187,193`):** Maintainer release documentation describing `~/.npmrc` auth for `bun publish`. Not executed by the MCP server.
- **High (`sensitive-credential-path` in `scripts/devcheck.ts:732,733`):** Benign Git pre-release secret-leak guard (`git ls-files` checking that `.npmrc` / `.netrc` are not tracked in git).
- **Medium (`shell-exec-call` across `scripts/*.ts` and `tests/**/*.test.ts`):** Build, packaging, lint, and Vitest integration test harnesses (`spawn`/`execFile`); not shipped or executed in runtime tool handlers.

### Required Permissions & Environment Variables
- `OBSIDIAN_API_KEY` (required): Bearer token from the Obsidian Local REST API community plugin.
- Optional: `OBSIDIAN_BASE_URL` (default `http://127.0.0.1:27123`; HTTPS `https://127.0.0.1:27124`), `OBSIDIAN_VERIFY_SSL` (default `false` for self-signed cert), `OBSIDIAN_READ_PATHS`, `OBSIDIAN_WRITE_PATHS`, `OBSIDIAN_DENY_PATHS`, `OBSIDIAN_READ_ONLY`, `OBSIDIAN_ENABLE_COMMANDS` (default `false`), `OBSIDIAN_DELETE_ELICITATION` (default `false`).

### Caveats
- Requires the Obsidian Local REST API plugin (`v4.0.0+`) running locally. `OBSIDIAN_VERIFY_SSL` defaults to `false` to accommodate the plugin's self-signed HTTPS certificate on loopback (`127.0.0.1:27124`). Keep `OBSIDIAN_ENABLE_COMMANDS=false` unless command execution is explicitly desired.
