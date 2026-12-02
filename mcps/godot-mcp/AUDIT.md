# Security & Quality Audit — Godot MCP Server

- **Upstream**: `tugcantopaloglu/godot-mcp` (`.`)
- **Pinned Commit**: `48ab61c7804eb86e681d0ee49695cced5932f7e4`
- **License**: `MIT`
- **Category**: `game-engine-3d-dev`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `40` (`913,068` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 9`

## AI Security & Quality Review

# Security Audit: `@tugcantopaloglu/godot-mcp`

- **Pinned Commit:** `48ab61c7804eb6e681d0ee49695cced5932f7e4`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `server.json`, `README.md`, `scripts/build.js`, `src/index.ts`, `src/security.ts`

## Preflight Findings Disposition
- **High (`npm-lifecycle-hook` in `package.json:1`):** `prepare: npm run build` compiles TypeScript (`tsc`) and runs `scripts/build.js` to `chmod 755 build/index.js` and copy local `.gd` scripts into `build/scripts/`. Benign build step.
- **Medium (`shell-exec-call` in `src/index.ts:14` and `tests/*`):** `spawn`/`execFile` in `src/index.ts` launches the configured local Godot binary (`GODOT_PATH`) for headless scene operations and runtime debugging; test-file hits are isolated to Vitest suites.

## Security Controls & Caveats
- `src/security.ts` canonicalizes paths (`realpathSync`) and enforces project-directory containment as well as optional `GODOT_MCP_ALLOWED_DIRS` root restrictions.
- Loopback interaction bridge listens on `127.0.0.1` (dynamic or port `9090`).
- **Caveat:** `game_eval` and script generation execute within the Godot process permissions; set `GODOT_MCP_ALLOWED_DIRS` and run untrusted Godot projects in an isolated account or container.
