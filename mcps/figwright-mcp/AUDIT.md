# Security & Quality Audit — Figwright MCP

- **Upstream**: `awdr74100/figwright` (`.`)
- **Pinned Commit**: `71e58888c55b5e9af3f381387d844e6f24c40018`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `806` (`24,123,597` bytes)
- Findings: `critical: 1`, `high: 1`, `medium: 19`

## AI Security & Quality Review

**Verdict:** PASS_WITH_NOTES  
**Pinned Commit:** `71e58888c55b5e9af3f381387d844e6f24c40018`  

### Inspected Files
- `package.json`, `packages/mcp/package.json`, `CONTRIBUTING.md`
- `scripts/sync-skills.mjs`, `.claude/hooks/format-on-edit.mjs`, `.claude/skills/mcp-sdk-audit/probe.mjs`
- `packages/mcp/src/index.ts`, `packages/mcp/src/election/leader-lock.ts`

### Preflight Findings Disposition
- **1 Critical (`rce-pipe-shell` in `CONTRIBUTING.md:18`):** Documentation example showing `curl -fsSL https://get.pnpm.io/install.sh | sh -` for contributor `pnpm` installation; never executed by the server.
- **1 High (`npm-lifecycle-hook` in root `package.json`):** `postinstall` runs `node scripts/sync-skills.mjs`, which only copies local `skills/` to `.claude/skills/` in the monorepo dev tree. The published `@figwright/mcp` package (`packages/mcp/package.json`) has no lifecycle scripts.
- **19 Medium (`shell-exec-call`, `large-non-text-asset`):** WebP demo images in `.github/assets/`; `spawn`/`spawnSync` in dev hooks, release scripts, and Vitest e2e tests; and `execFileSync('ps', ...)` in `leader-lock.ts` (validates positive integer PID, no shell, Unix-only) to diagnose wedged local relay leaders.

### Security & Runtime Notes
- Genuine bidirectional Figma MCP server (`@figwright/mcp@0.8.1`) connecting via a local WebSocket relay (default port `3055`, overridable via `FIGWRIGHT_PORT` for testing) to a companion Figma Desktop plugin.
- **Required Env Vars / Setup:** No API keys required; requires Node.js (`^20.19.0 || >=22.12.0`) and importing the companion Figwright Figma plugin in Figma Desktop.
- **Caveats:** `leader-lock.ts` writes a `0600` lock file in OS temp dir and may send `SIGCONT` on Unix only to a verified stopped Figwright PID.
