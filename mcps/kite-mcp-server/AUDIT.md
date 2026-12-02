# Security & Quality Audit — Kite MCP Server

- **Upstream**: `zerodha/kite-mcp-server` (`.`)
- **Pinned Commit**: `5e044dc11c0846794af1a3f1e74bf50701cf44e3`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `41` (`293,141` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict: `PASS_WITH_NOTES`** | **Pinned Commit:** `5e044dc11c0846794af1a3f1e74bf50701cf44e3`

### Inspected Files
- `go.mod`, `main.go`, `app/app.go`, `mcp/mcp.go`, `kc/manager.go`, `.env.example`, `justfile`, `README.md`, `.github/workflows/release.yml`

### Security & Preflight Disposition
- **Preflight findings:** `0` critical, `0` high, `0` medium, `0` info.
- Manual review confirms clean Go source using `github.com/mark3labs/mcp-go v0.31.0` and official `github.com/zerodha/gokiteconnect/v4 v4.3.5`.
- Browser OAuth callbacks use HMAC-signed MCP session IDs (`SessionSigner.VerifySessionID`).

### Permissions, Env Vars & Caveats
- **Required env vars (self-hosted):** `KITE_API_KEY`, `KITE_API_SECRET`. Optional: `APP_MODE` (`stdio`, `http`, `sse`, `hybrid`), `APP_PORT`, `APP_HOST`, `PUBLIC_BASE_URL`, `EXCLUDED_TOOLS`, `LOG_LEVEL`.
- **Financial/trading risk caveat:** Exposes live order-placement and GTT modification tools (`place_order`, `modify_order`, `cancel_order`, `place_gtt_order`, `modify_gtt_order`, `delete_gtt_order`). Set `EXCLUDED_TOOLS=place_order,modify_order,cancel_order,place_gtt_order,modify_gtt_order,delete_gtt_order` for read-only market/portfolio access.
