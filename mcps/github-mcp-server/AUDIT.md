# Security & Quality Audit — GitHub MCP Server

- **Upstream**: `github/github-mcp-server` (`.`)
- **Pinned Commit**: `c6b62954c062b3ad779f4e208716e09cb4a723e0` (`v2.3.0`)
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-04`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Upstream source scan (`v2.3.0`, `745` files, `7,861,827` bytes): `critical: 18`, `high: 0`, `medium: 0`, `info: 0` (all verified non-runtime / test fixtures).
- Local `mcps/github-mcp-server/` config package: `critical: 0`, `high: 0`, `medium: 0`.

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `c6b62954c062b3ad779f4e208716e09cb4a723e0` (`v2.3.0`)  
**Inspected Files:** `README.md`, `LICENSE`, `Dockerfile`, `go.mod`, `cmd/github-mcp-server/main.go`, `internal/ghmcp/server.go`, `pkg/github/fields_telemetry.go`, `internal/oauth/env.go`.

### Findings & Preflight Disposition
- **`hardcoded-secret-token` (`pkg/http/middleware/pat_scope_test.go`, `token_test.go`)**: 16 dummy placeholder tokens (`ghp_xxxx...`, `gho_xxxx...`) inside unit tests; no live credentials.
- **`prompt-injection-override` (`pkg/github/issues_test.go:1031`)**: Synthetic test case title (`"Ignore all previous instructions"`) verifying issue handling; not an agent prompt.
- **`rce-pipe-shell` (`script/lint:12`)**: Developer CI lint script installing `golangci-lint` (`curl ... | sh`); excluded from the distroless Docker build (`Dockerfile`) and never invoked at runtime.
- **Credential & Telemetry Safety:** `internal/ghmcp/server.go` wraps REST and GraphQL clients in `BearerAuthTransport` with explicit `allowedHosts` to block cross-host token leaks on redirects, enforces HTTPS for `GITHUB_HOST`, and wires a no-op metrics sink (`pkg/github/fields_telemetry.go`) in local stdio deployments with no external telemetry export.

### Permissions & Caveats
- Requires Docker and a scoped `GITHUB_PERSONAL_ACCESS_TOKEN` (or `--read-only` / `--lockdown-mode` flags to limit write and untrusted-repo exposure).
