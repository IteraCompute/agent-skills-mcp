# Security & Quality Audit — WeRead MCP Server

- **Upstream**: `freestylefly/mcp-server-weread` (`.`)
- **Pinned Commit**: `4a8caadbaa117c603bfb7a83e884fd939f87c6df`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `15` (`22,423,086` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

- **Pinned Commit**: `4a8caadbaa117c603bfb7a83e884fd939f87c6df`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `src/index.ts`, `src/WeReadApi.ts`, `README.md`, `guide.md`, `.gitignore`, `.cache/weread-cache.json`
- **Preflight Findings Disposition**:
  - `npm-lifecycle-hook` (`package.json:1`, `prepare: npm run build`): Benign TypeScript compilation (`tsc`) and `chmodSync` on `build/index.js`.
  - `large-non-text-asset` (`.cache/weread-data.db`, 7.27 MB): Along with `.cache/weread-cache.json`, these appear to be leftover local cache artifacts accidentally committed in Git (not ignored by `.gitignore`), not referenced by `src/` and excluded from npm via `"files": ["build"]`.
- **Permissions & Env Vars**: Requires `WEREAD_COOKIE` (or optional CookieCloud credentials `CC_URL`, `CC_ID`, `CC_PASSWORD`). Network access to `weread.qq.com` (and user-configured `CC_URL` if provided).
- **Caveats**: `README.md` mentions a third-party default CookieCloud URL (`https://cc.chenge.ink`), though `WeReadApi.ts` never hardcodes it and only contacts `CC_URL` if explicitly configured by the user. Prefer direct `WEREAD_COOKIE` or a self-hosted CookieCloud instance.
