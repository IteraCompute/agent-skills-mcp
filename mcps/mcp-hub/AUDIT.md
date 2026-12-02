# Security & Quality Audit — MCP Hub

- **Upstream**: `ravitemer/mcp-hub` (`.`)
- **Pinned Commit**: `9c7670a4c341ed3cf738a6242c0fde1cea40bccf`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `48` (`569,786` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 10`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`
**Pinned Commit:** `9c7670a4c341ed3cf738a6242c0fde1cea40bccf`

### Inspected Files
- `package.json`, `README.md`
- `src/utils/cli.js`, `src/server.js`, `src/mcp/server.js`, `src/utils/env-resolver.js`, `src/marketplace.js`

### Preflight Findings Disposition
- **Medium (`shell-exec-call` x10):**
  - `src/utils/env-resolver.js`: Implements `${cmd: ...}` (and legacy `$:`) shell command execution via `child_process.exec` for resolving secrets/values inside user-provided MCP server configs.
  - `src/marketplace.js`: Implements `executeCurl` fallback via `child_process.exec` when `fetch()` fails to download `https://ravitemer.github.io/mcp-registry/registry.json` or GitHub READMEs.
  - `examples/node-client.js` & `tests/*.test.js`: Example runner and Vitest mocks; non-production.

### Permissions, Env Vars & Caveats
- **Env Vars & CLI:** Requires `--port` and `--config <path>`; optionally reads `MCP_HUB_ENV` (JSON string injected into managed servers).
- **Caveats:** Runs an HTTP/SSE/Streamable-HTTP proxy (`/mcp` and `/api/*`) rather than stdio MCP; `EnvResolver` executes arbitrary shell commands in `${cmd: ...}` placeholders and `MCPHub` spawns child stdio MCP processes, so only load trusted `mcp-servers.json` files and bind/expose ports carefully.
