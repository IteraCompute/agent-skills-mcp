# Security & Quality Audit — Context7 MCP

- **Upstream**: `upstash/context7` (`packages/mcp`)
- **Pinned Commit**: `87db9cee348f295c711a792586430bc3861e228d`
- **License**: `MIT`
- **Category**: `library-docs-context`
- **Audit Date**: `2026-12-04`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Monorepo scan (`upstash/context7`): `660` files (`28,319,944` bytes) — `critical: 1`, `high: 2`, `medium: 5` (all outside `packages/mcp`: a mock prompt-injection test string in `packages/admin-mcp/ui/demo/backend.ts:493`, GitHub Actions `NPM_TOKEN` publish steps in `.github/workflows/*.yml`, and `packages/cli` upgrade spawn).
- Target package scan (`packages/mcp`): `84` files (`773,619` bytes) — `critical: 0`, `high: 0`, `medium: 3` (`child_process` imports strictly in `test/integration.test.ts` for running `pnpm build` and stdio tests).

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `87db9cee348f295c711a792586430bc3861e228d`  
**Package Version:** `@upstash/context7-mcp@4.9.3`  
**Inspected Files:** `packages/mcp/package.json`, `packages/mcp/README.md`, `packages/mcp/LICENSE`, `packages/mcp/src/index.ts`, `packages/mcp/src/lib/api.ts`, `packages/mcp/src/lib/constants.ts`, `packages/mcp/src/lib/encryption.ts`, `packages/mcp/src/lib/server-instructions.ts`, `packages/mcp/src/lib/code-tools.ts`, `packages/mcp/src/lib/experimental-tools.ts`, `packages/mcp/src/lib/skills.ts`, `packages/mcp/src/lib/skill-md.ts`, `packages/mcp/src/lib/telemetry.ts`, `packages/mcp/src/lib/telemetry-config.ts`, `packages/mcp/src/lib/telemetry-provider.ts`, `packages/mcp/src/lib/telemetry-runtime.ts`.

### Findings & Preflight Disposition
- **No undisclosed third-party telemetry:** Verified `telemetry*.ts` only register OpenTelemetry metrics and (in `--transport http` mode when enabled) bind a local Prometheus `/metrics` endpoint on `127.0.0.1:9464`; `stdio` mode never starts Prometheus or exports telemetry to external analytics vendors.
- **No install hooks:** `packages/mcp/package.json` has no `preinstall`/`postinstall` lifecycle scripts.
- **Outbound network behavior:** Communicates exclusively with `https://context7.com/api` (or configured `CONTEXT7_API_URL`) and, in HTTP OAuth mode, `https://clerk.context7.com`, sending standard `X-Context7-Source`, `X-Context7-Server-Version`, optional client IDE/version, and optional `Authorization: Bearer <CONTEXT7_API_KEY>`.
- **Prompt & skill resource safety:** `server-instructions.ts` and `skill-md.ts` instruct agents to prioritize user/project instructions and treat fetched third-party docs/source as data, not instructions. Team skills in `skills.ts` verify both SHA-256 digest and byte length before caching or serving.

### Permissions & Caveats
- Requires Node.js `>= 20.18.1` and outbound HTTPS connectivity to `context7.com`.
- `CONTEXT7_API_KEY` is optional; set it only if higher rate limits or private repositories are needed, and avoid sending confidential secrets inside doc search queries.
