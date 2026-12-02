# Security & Quality Audit — MATLAB MCP Server

- **Upstream**: `matlab/matlab-mcp-server` (`.`)
- **Pinned Commit**: `b12134ef93240ac3fbfba1f46c74ac95d7015ff8`
- **License**: `BSD-2-Clause`
- **Category**: `scientific-engineering-computing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2057` (`4,989,629` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `b12134ef93240ac3fbfba1f46c74ac95d7015ff8`  
**License:** `BSD-2-Clause`  

### Inspected Files
- `go.mod`, `Makefile`, `manifest.yaml`, `SECURITY.md`, `.registry/server.template.json`, `.registry/README.md`
- `cmd/matlab-mcp-server/main.go`, `cmd/matlab-mcp-server/assets/instructions.txt`
- `internal/adaptors/application/parameter/defaultparameters/defaultparameters.go` and `endpoint_default.go`
- `README.md`

### Preflight Disposition
- Preflight reported `0` critical/high/medium/info findings.

### Security & Quality Notes
- Genuine Go-based MCP server (`github.com/modelcontextprotocol/go-sdk v1.4.1`) from MathWorks.
- **Required environment / runtime:** Requires a locally installed MATLAB (R2021a or later) on `PATH` or specified via `MW_MCP_SERVER_MATLAB_ROOT` / `--matlab-root`. On Windows Codex setups, `WINDIR` must be forwarded.
- **Caveats:** Release binaries enable anonymized OpenTelemetry usage collection by default unless `--disable-telemetry=true` (or `MW_MCP_SERVER_DISABLE_TELEMETRY=true`) is configured (in source builds `defaultTelemetryCollectorEndpoint` is empty unless injected at release build time). Also executes arbitrary MATLAB code locally via `evaluate_matlab_code` / `run_matlab_file`, so human review of tool calls is recommended.
