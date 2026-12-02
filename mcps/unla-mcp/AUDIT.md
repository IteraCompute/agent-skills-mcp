# Security & Quality Audit — Unla MCP Gateway

- **Upstream**: `AmoyLab/Unla` (`.`)
- **Pinned Commit**: `de8ab0b980ce48e7b82e062c26d25667a75a6205`
- **License**: `MIT`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `650` (`8,163,061` bytes)
- Findings: `critical: 1`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `de8ab0b980ce48e7b82e062c26d25667a75a6205`

### Inspected Files
- `go.mod`, `pkg/version/VERSION`, `README.md`, `docs/README.zh-CN.md`
- `cmd/mcp-gateway/main.go`, `configs/mcp-gateway.yaml`, `configs/proxy-mock-server.yaml`
- `internal/core/server.go`, `internal/core/internal_network_test.go`
- `deploy/docker/base/Dockerfile`, `deploy/docker/allinone/Dockerfile`, `deploy/helm/Chart.yaml`, `web/package.json`

### Disposition of Preflight Findings
- `deploy/docker/base/Dockerfile:29` (`rce-pipe-shell`): `RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash -` inside the Docker base image build to install Node.js 20; not executed at runtime by MCP clients.
- `internal/core/internal_network_test.go:82` (`raw-public-ip-url`): Unit test `TestCreateHTTPClient_RedirectToInternalBlocked` verifying that Unla's SSRF guard (`internalNetEnabled`) blocks redirects to cloud metadata IP `169.254.169.254` as well as loopback/private/IPv4-mapped IPv6 ranges unless explicitly allowlisted.

### Permissions, Environment Variables & Caveats
- Unla (`v0.10.0`) runs as a Go gateway service (`mcp-gateway` + `apiserver` + web UI) exposing MCP SSE (`/mcp/user/sse`) and Streamable HTTP (`/mcp/user/mcp`) endpoints rather than a single-process stdio tool.
- Required deployment secrets/env vars: `APISERVER_JWT_SECRET_KEY`, `SUPER_ADMIN_USERNAME`, `SUPER_ADMIN_PASSWORD` (replace README sample credentials before running).
- Caveat: As noted in README, the project is under rapid iteration and backward compatibility is not guaranteed across minor upgrades; ensure internal-network access policies (`internalNetEnabled`) remain enabled in multi-tenant deployments.
