# Security & Quality Audit — AOCI-CODE MCP Server

- **Upstream**: `aoci-spec/aoci-code` (`.`)
- **Pinned Commit**: `b419b4f5d4dfe2d55ec7d8fde1e6301c0f8ca027`
- **License**: `NOASSERTION`
- **Category**: `architecture-planning`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1841` (`15,468,043` bytes)
- Findings: `critical: 1`, `high: 1`, `medium: 5`

## AI Security & Quality Review

### Audit Summary (`aoci-code-mcp`)
- **Commit:** `b419b4f5d4dfe2d55ec7d8fde1e6301c0f8ca027`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `go.mod`, `README.md`, `CHANGELOG.md`, `LICENSE`, `cmd/aoci/main.go`, `internal/cli/mcp.go`, `internal/cli/init.go`, `internal/mcptools/server.go`, `internal/fs/safe_inventory.go`, `scripts/blackbox/mcp_lifecycle.py`, `internal/businesssource/manifest.go`.

### Preflight Findings Disposition
1. **High (`internal/fs/safe_inventory.go:829` — `sensitive-credential-path`):** Benign. `sensitiveBaseV1()` checks filenames such as `.env`, `.netrc`, `.npmrc`, `.pypirc`, `credentials.json`, `.pem`, `id_rsa`, and `id_ed25519` specifically to **exclude** sensitive credential/key files from safe inventory and indexing.
2. **Critical (`scripts/blackbox/mcp_lifecycle.py:352` — `prompt-injection-silent-exfil`):** False positive. It is a Python test comment (`# fixture edit cannot silently send 8.x SQL to a 5.7 server.`) inside MySQL fixture rewrite verification.
3. **Medium (`scripts/blackbox/mcp_lifecycle.py`, `mcp_scenarios.py` — `shell-exec-call`):** `subprocess.run(..., shell=True)` appears solely inside offline blackbox test harnesses, not in the compiled `aoci` Go binary.

### Permissions, Env Vars & Caveats
- **Permissions/Scope:** Reads repository files and optional database catalog metadata (PostgreSQL, MySQL, openGauss, SQLite); writes `.aoci/` state and index files (`aoci.txt`, `aoci.meta.txt`, `aoci.code.txt`, `aoci.database.txt`) inside the target repository. No outbound internet telemetry.
- **Env Vars:** Optional DB connection-string env var referenced by name (never stored on disk).
- **License Caveat:** Licensed under **FSL-1.1-MIT** (`NOASSERTION` on GitHub), which prohibits competing commercial products/services until conversion to MIT on the second anniversary.
