# Security & Quality Audit — pRESTd Read-Only SQL MCP Server

- **Upstream**: `prest/prest`
- **Pinned Commit**: `d450cefc101722031371345bbeb37453ecf81fa2`
- **Release Version**: `v2.6.0`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-10`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `604` (`3,869,730` bytes)
- License: `MIT`
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Inspected Files**:
  - `LICENSE` (MIT), `README.md`
  - `router/router.go`, `controllers/mcp.go`, `telemetry/otel.go`
- **Security & Architecture Review**:
  - **Read-only MCP surface (`controllers/mcp.go`)**: `/_mcp` supports `GET` discovery and `POST` JSON-RPC (`initialize`, `tools/list`, `tools/call`, `ping`) across MCP revisions `2025-06-18`, `2025-03-26`, and `2024-11-05`, exposing only read-only catalog inspection (`prest.list_databases`, `prest.list_schemas`, `prest.list_tables`, `prest.describe_table`) and `SELECT` queries (`prest.select_table` / `prest.select.*`) capped at `mcpMaxRows = 100`.
  - **Auth & ACL enforcement (`router/router.go:46,129-140`)**: `/_mcp` is wrapped in `authRoute(cfg, h.MCP.Handler())` and enforces `ExposureMiddleware` rules (`DatabaseListingAllowed`, `SchemaListingAllowed`, `TableListingAllowed`) plus configured table permissions.
  - **Opt-in OpenTelemetry (`telemetry/otel.go`)**: Telemetry setup fails closed when `cfg.Otel.Enabled` is `false` (default), returning `noopShutdown` with zero outbound network connections.
- **Caveats**:
  - `authRoute` only enforces JWT authentication when `cfg.AuthEnabled` (`PREST_AUTH_ENABLED=true`) is enabled; operators must keep auth enabled or bind strictly to `127.0.0.1` (`PREST_HTTP_HOST=127.0.0.1`) so `/_mcp` is not exposed unauthenticated.
  - Template interpolation in optional `_QUERIES` endpoints (outside `/_mcp`) requires `{{sqlVal}}` binding for untrusted parameters.
