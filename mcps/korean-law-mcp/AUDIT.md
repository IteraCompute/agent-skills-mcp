# Security & Quality Audit — Korean Law MCP Server

- **Upstream**: `chrisryugj/korean-law-mcp` (`.`)
- **Pinned Commit**: `e5b67cefc31d987456adc5b3a6ea2afa703fc0d3`
- **License**: `MIT`
- **Category**: `legal-research-law`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `455` (`8,116,775` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 9`

## AI Security & Quality Review

### Audit Summary (`korean-law-mcp`)
- **Commit:** `e5b67cefc31d987456adc5b3a6ea2afa703fc0d3`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `server.json`, `Dockerfile`, `README.md`, `README-EN.md`, `src/index.ts`, `src/lib/api-client.ts`, `scripts/verify-package.mjs`.

### Preflight Findings Disposition
1. **High (`README.md:93`, `README-EN.md:94` — `sensitive-credential-path`):** Benign documentation troubleshooting step showing `cat ~/.ssh/id_ed25519.pub` for users adding an SSH key to GitHub.
2. **High (`package.json` `prepare: husky` — `npm-lifecycle-hook`):** Standard `husky` git hook setup for contributors (`devDependencies`). Note `README-EN.md` also recommends `npx --ignore-scripts --omit=optional korean-law-mcp setup` for end users.
3. **Medium (`scripts/verify-package.mjs`, `test/*.cjs` — `shell-exec-call`):** `spawnSync` / `spawn` used only in build verification (`npm pack --dry-run`) and test suites.

### Permissions, Env Vars & Caveats
- **Network Scope:** Queries Korea's official Ministry of Government Legislation Open API (`open.law.go.kr`). Also offers an optional author-hosted remote endpoint (`https://mcp.gomdori.app/law`); local stdio execution queries `open.law.go.kr` directly without going through third-party proxies.
- **Env Vars:** `LAW_OC` (or `KOREAN_LAW_API_KEY`) required for local mode (free registration at `open.law.go.kr`), optional `LAW_RESPONSE_TYPE`. Local `amendment_table` runs may write `.hwpx` comparison files to disk when requested.
