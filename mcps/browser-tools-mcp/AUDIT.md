# Security & Quality Audit — BrowserTools MCP

- **Upstream**: `AgentDeskAI/browser-tools-mcp` (`.`)
- **Pinned Commit**: `2b30d11677e73e09bfab72c479be83f2836da425`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `132` (`1,220,464` bytes)
- Findings: `critical: 3`, `high: 19`, `medium: 4`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `2b30d11677e73e09bfab72c479be83f2836da425` (`@agentdeskai/browser-tools-mcp@2.0.5`)

### Inspected Files
- `browser-tools-mcp/package.json`, `server.json`, `README.md`
- `browser-tools-mcp/src/index.ts`, `browser-tools-mcp/src/mcp/server.ts`
- `chrome-extension/manifest.json`

### Preflight Findings Disposition
- **Critical (`hardcoded-secret-token` x2):** `browser-tools-mcp/test/unit/tab-extension.test.ts:305` and `tab-listing.test.ts:41` use the synthetic placeholder `ghp_abcdefghijklmnopqrstuvwxyz0123456789` to unit-test credential redaction (`btmcpScrubText`) and tab exclusion; no live tokens exist.
- **High (`raw-public-ip-url` x18):** All occurrences in `test/e2e/audit.e2e.test.ts`, `test/integration/audit-ssrf-poc.test.ts`, `connector-security.test.ts`, `egress-proxy.test.ts`, and `capability-gates.test.ts` verify SSRF/egress blocking against cloud metadata and reserved test IPs (`169.254.169.254`, `192.0.2.1`, `198.18.0.5`, `100.100.100.200`, `168.63.129.16`, `127.0.0.2`).
- **High (`sensitive-credential-path` x1):** `.gitignore:25` excludes `.npmrc` from commits.
- **Medium (`shell-exec-call` x4):** `test/e2e/launch-mode.e2e.test.ts` and `test/integration/mcp-stdio.test.ts` spawn Node for CLI `--doctor` / `--version` tests.

### Permissions, Env Vars & Caveats
- Requires Node `>=22.19` and manual installation of the unpacked `chrome-extension/` in Chrome.
- Binds `127.0.0.1` only with per-run bearer authentication and automatic secret redaction. `getBrowserStorage` withholds values unless `includeValues: true` is passed, and cookie access uses Chrome's `optional_permissions: ["cookies"]`.
- Optional env vars: `BROWSER_TOOLS_PORT`, `BROWSER_TOOLS_SCREENSHOT_DIR`, `BROWSER_TOOLS_TOOLS`.
