# Security & Quality Audit — Magic MCP (21st.dev)

- **Upstream**: `21st-dev/magic-mcp` (`.`)
- **Pinned Commit**: `6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55`
- **License**: `ISC`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `21` (`57,763` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55` (`@21st-dev/magic@0.2.3`)

### Inspected Files
- `package.json`, `server.json`, `smithery.yaml`, `Dockerfile`, `README.md`
- `src/index.ts`

### Preflight Findings Disposition
- **Medium (`shell-exec-call` x1):** `.github/workflows/npm-publish.yml:57` uses `execFileSync` in CI release automation only; not present in runtime code.

### Permissions, Env Vars & Caveats
- `@21st-dev/magic@0.2.3` is an active official compatibility stdio-to-HTTP proxy forwarding MCP JSON-RPC calls to `https://21st.dev/api/mcp` (overridable via `MCP_URL_21ST`).
- Requires a valid 21st.dev API key (`API_KEY_21ST` or `TWENTY_FIRST_API_KEY`; legacy Magic console keys were reset).
- Upstream also recommends direct Streamable HTTP (`https://21st.dev/api/mcp` per `server.json`) or `npx @21st-dev/cli` for new setups. No secret exfiltration or unauthorized behavior found.
