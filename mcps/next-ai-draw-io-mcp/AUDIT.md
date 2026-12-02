# Security & Quality Audit — Next AI Draw.io MCP

- **Upstream**: `DayuanJiang/next-ai-draw-io` (`.`)
- **Pinned Commit**: `f89e9c60a9c092281767e7c0db05baec7ac3927c`
- **License**: `Apache-2.0`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `681` (`13,668,330` bytes)
- Findings: `critical: 2`, `high: 8`, `medium: 9`

## AI Security & Quality Review

## Audit Summary — Next AI Draw.io MCP (`PASS_WITH_NOTES`)

- **Pinned Commit**: `f89e9c60a9c092281767e7c0db05baec7ac3927c` (`DayuanJiang/next-ai-draw-io`)
- **Verdict**: `PASS_WITH_NOTES`
- **Package**: `@next-ai-drawio/mcp-server` v`0.4.15` (Apache-2.0)

### Inspected Files
- `package.json`, `packages/mcp-server/package.json`, `packages/mcp-server/server.json`, `packages/mcp-server/README.md`
- `packages/mcp-server/src/index.ts`, `tests/unit/admin-providers-route.test.ts`

### Preflight Findings Disposition
- **2 Critical**:
  1. `packages/mcp-server/src/index.ts:1407` (`prompt-injection-conceal`): **False positive** — part of `SCREENSHOT_CHECKLIST` instructing the model *not* to falsely claim a diagram passed inspection (`Do not tell the user the check passed while problems remain`).
  2. `tests/unit/admin-providers-route.test.ts:162` (`hardcoded-secret-token`): **False positive** — standard AWS example test fixture (`AKIAIOSFODNN7EXAMPLE`) in unit tests.
- **8 High**: Root `package.json` `prepare: husky` (monorepo dev hook, absent from `packages/mcp-server/package.json`) and SSRF unit tests checking rejection of `169.254.169.254` / `100.64.0.1`.
- **9 Medium**: `spawn` in `packages/mcp-server/src/index.ts:540` opens the local preview URL in the user's browser on Windows, plus monorepo build/packaging scripts.

### Permissions, Env Vars & Caveats
- Binds a local HTTP preview server on `127.0.0.1` (`PORT`, default `6002`) with an embedded session token and writes `.drawio` session history under `DRAWIO_DATA_DIR` (default `~/.next-ai-drawio`, disable with `off`). Set `BROWSER=none` on headless hosts. Keep `DRAWIO_PREVIEW_URL` private if exposed behind a reverse proxy.
