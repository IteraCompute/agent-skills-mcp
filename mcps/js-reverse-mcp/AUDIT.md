# Security & Quality Audit — JS Reverse MCP Server

- **Upstream**: `zhizhuodemao/js-reverse-mcp` (`.`)
- **Pinned Commit**: `bf7dc506e8743ba1ec5bd3325c91818b9192e40e`
- **License**: `Apache-2.0`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `95` (`5,114,532` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 3`

## AI Security & Quality Review

### Audit Summary (`js-reverse-mcp`)
- **Commit:** `bf7dc506e8743ba1ec5bd3325c91818b9192e40e`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `README.md`, `src/index.ts`, `src/main.ts`, `src/browser.ts`, `src/cloak.ts`, `src/LocalFileAccess.ts`.

### Preflight Findings Disposition
1. **High (`.gitignore:157` — `sensitive-credential-path`):** Benign. `.npmrc` is listed in `.gitignore` to avoid committing developer npm credentials.
2. **Medium (`images/ipwo-residential-proxy.png` — `large-non-text-asset`):** Static sponsor banner image referenced in `README.md`.
3. **Medium (`scripts/run-tests.ts` — `shell-exec-call`):** `spawnSync` is used solely inside the project's test runner script, not in runtime MCP code.

### Permissions, Env Vars & Caveats
- **Runtime Behavior:** Launches or connects to Chrome via CDP (`@zhizhuodemao/patchright`, or optional `cloakbrowser` binary when `--cloak` is passed, which downloads ~200MB browser binary on demand).
- **Filesystem & Browser Caveats:** `save_script_source`, `list_network_requests`, and `evaluate_script` can read/write local files unless `--allowedRoots` is passed (strongly recommended). Persistent browser profiles under `~/.cache/chrome-devtools-mcp/` retain cookies/login state unless `--isolated` is set. Avoid `DEBUG=*` logging so cookies/headers are not logged.
- **Env Vars:** Optional `DEBUG=mcp:*`.
