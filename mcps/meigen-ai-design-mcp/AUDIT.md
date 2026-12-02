# Security & Quality Audit — MeiGen AI Design MCP

- **Upstream**: `jau123/MeiGen-AI-Design-MCP` (`.`)
- **Pinned Commit**: `95a983cf639fea264db4335491b697ee9c7e429f`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `64` (`2,726,546` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 17`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `95a983cf639fea264db4335491b697ee9c7e429f`  
**License:** `MIT`  

### Inspected Files
- `package.json`, `Dockerfile`, `README.md`, `SETUP.md`
- `bin/meigen-mcp.js`, `bin/oauth-bootstrap.mjs`, `bin/oauth-lifecycle.cjs`
- `src/index.ts`, `src/config.ts`, `src/oauth-bridge.ts`, `src/token-bridge.ts`, `src/cli/init.ts`
- `scripts/release.mjs`

### Preflight Disposition
- **1 high (`sensitive-credential-path`)**: `scripts/release.mjs:42` references `.npmrc.release` in a maintainer-only npm publish script (`NPM_TOKEN` check explicitly rejects `meigen_sk_` keys). Not executed at runtime or included in the published npm `files` list.
- **17 medium (`shell-exec-call`)**: All 17 findings are `spawnSync`/`spawn` calls inside `scripts/release.mjs` (maintainer release tool) and `scripts/ci/*.test.mjs` / `test/*.test.mjs` (automated test suites).

### Security & Quality Notes
- Genuine stdio-to-Streamable-HTTP MCP bridge (`meigen@4.0.0`, Node `>=22.19.0`) forwarding to `https://www.meigen.ai/api/mcp`.
- Enforces strict URL pinning (`REMOTE_URL = 'https://www.meigen.ai/api/mcp'`), rejects custom `MEIGEN_BASE_URL` or BYOK keys so credentials are never routed elsewhere, disables redirects (`redirect: 'error'`), and validates OAuth authorize URLs before printing.
- **Caveats:** Cloud image/video generation on MeiGen uses purchased account credits; OAuth mode uses `bin/oauth-bootstrap.mjs` which monkey-patches `mcp-remote@0.16.5` internals at runtime (version-checked strictly against `0.16.5`). Optional `MEIGEN_API_TOKEN` or `--oauth` flag supported.
