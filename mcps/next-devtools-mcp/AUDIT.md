# Security & Quality Audit — Next.js DevTools MCP

- **Upstream**: `vercel/next-devtools-mcp` (`.`)
- **Pinned Commit**: `1b212fcfcdcbe258fde6a1111ae75a3d522692bf`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `70` (`398,352` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 16`

## AI Security & Quality Review

## Security Audit: next-devtools-mcp

- **Pinned Commit**: `1b212fcfcdcbe258fde6a1111ae75a3d522692bf`
- **Verdict**: `PASS_WITH_NOTES`
- **Package Version**: `0.4.2` (`package.json`; note `server.json` still lists `0.4.0`)
- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/index.ts`, `src/_internal/nextjs-runtime-manager.ts`, `src/tools/browser-eval.ts`, `src/tools/nextjs-docs.ts`, `src/tools/nextjs_index.ts`, `src/tools/nextjs_call.ts`, `src/telemetry/flush-events.ts`, `src/telemetry/telemetry-storage.ts`, `src/telemetry/mcp-telemetry-tracker.ts`

### Preflight Findings Disposition
All 16 medium `shell-exec-call` findings are benign and scoped:
1. `src/index.ts:11`: Spawns detached `telemetry/flush-events.js` on shutdown to flush aggregated session counts.
2. `src/_internal/nextjs-runtime-manager.ts:3`: Runs `ss -tlnp` (Linux) or `netstat -ano` (Windows) with numeric PIDs from `find-process` solely to locate local Next.js dev server listening ports.
3. `src/tools/browser-eval.ts:2,41,49`: Executes hardcoded `where agent-browser` / `command -v agent-browser` and `agent-browser --version` checks.
4. `test/**`: Unit and E2E test runners (`pnpm build`, `taskkill`, `vi.mock`).

### Permissions, Environment Variables & Caveats
- **Env Vars**: `NEXT_TELEMETRY_DISABLED=1` (opt out of default-on usage telemetry sent to `https://telemetry.nextjs.org/api/v1/record`), `NEXT_DEVTOOLS_HOST` (defaults to `localhost`), `NODE_TLS_REJECT_UNAUTHORIZED=0` (opt-in self-signed HTTPS for local `/_next/mcp`).
- **Caveats**: Usage telemetry (tool invocation counts, OS/Node metadata, salted cwd hash, anonymous/session IDs) is enabled by default and documented in `README.md`; users should set `NEXT_TELEMETRY_DISABLED=1` if strict offline privacy is required. Requires Next.js 16+ for `/_next/mcp` runtime tools.
