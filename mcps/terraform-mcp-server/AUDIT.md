# Security & Quality Audit — Terraform MCP Server

- **Upstream**: `hashicorp/terraform-mcp-server` (`.`)
- **Pinned Commit**: `235f6faecbb6e677ff9b16305212cae64c35875f`
- **License**: `MPL-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `447` (`2,321,811` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Pinned Commit**: `235f6faecbb6e677ff9b16305212cae64c35875f`
- **Verdict**: `PASS`
- **License**: `MPL-2.0`
- **Package Version**: `1.5.0`

### Inspected Files
- `go.mod`, `Dockerfile`, `server.json`, `README.md`, `cmd/terraform-mcp-server/main.go`

### Preflight Findings Disposition
- `0` critical, `0` high, `0` medium, `0` info findings. No prompt injection, credential exfiltration, or unpinned remote execution patterns observed. `Dockerfile` builds a scratch non-root (`65532:65532`) binary with pinned base image digests.

### Permissions, Environment Variables & Caveats
- **Env Vars**: `TFE_ADDRESS` (optional, defaults to `https://app.terraform.io`), `TFE_TOKEN` (optional; required only for HCP Terraform / Terraform Enterprise workspace operations), `ENABLE_TF_OPERATIONS` (defaults to `false`; gates mutating/approval-required tools).
- **Network**: Queries public Terraform Registry APIs or configured HCP Terraform / TFE endpoint; supports optional OTel/Instana telemetry when explicitly enabled.
