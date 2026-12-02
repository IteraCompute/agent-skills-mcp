# Security & Quality Audit — MCP Proxy Server (tbxark/mcp-proxy)

- **Upstream**: `tbxark/mcp-proxy` (`.`)
- **Pinned Commit**: `4525ba4251887b646abd329b0952178d9d8e725a`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `42` (`429,807` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security Audit: MCP Proxy Server (`tbxark/mcp-proxy`)

- **Pinned Commit**: `4525ba4251887b646abd329b0952178d9d8e725a`
- **Verdict**: `PASS`
- **Inspected Files**: `README.md`, `go.mod`, `main.go`, `http.go`, `client.go`, `oauth_store.go`, `config.json`, `Dockerfile`, `docker-compose.yaml`, `Makefile`, `docs/CONFIGURATION.md`, `docs/USAGE.md`

## Preflight Findings Disposition
- **Critical (`prompt-injection-silent-exfil` in `oauth_store.go:157`)**: Confirmed false positive. Line 157 is a Go comment (`// would silently send client_id="" and be rejected by the provider.`) explaining why RFC 7591 dynamic client registration metadata is persisted locally in `0700`/`0600` private JSON files.

## Runtime & Security Notes
- Genuine Go MCP proxy/aggregator built on `github.com/mark3labs/mcp-go` that serves downstream `stdio`, `sse`, and `streamable-http` MCP servers via Streamable HTTP or SSE.
- Strong security hygiene: constant-time bearer token validation (`subtle.ConstantTimeCompare`), loopback DNS-rebinding `hostGuardMiddleware`, `redactURLCredentials` on error/log outputs, and `ReadHeaderTimeout` slowloris protection.
- **Caveats**: `/_healthz` and `/_readyz` are unauthenticated (and may list unhealthy server names), and passing `-insecure` disables TLS verification for remote config URLs. Bind to loopback or protect behind a reverse proxy with `authTokens` configured.
