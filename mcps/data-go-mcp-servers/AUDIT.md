# Security & Quality Audit — Korea Data.go.kr MCP Servers

- **Upstream**: `Koomook/data-go-mcp-servers` (`.`)
- **Pinned Commit**: `dd27f99490400b31fa14f96045a138fa217580a4`
- **License**: `Apache-2.0`
- **Category**: `government-public-data`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `86` (`445,949` bytes)
- Findings: `critical: 4`, `high: 0`, `medium: 2`

## AI Security & Quality Review

## Security & Quality Audit (`data-go-mcp-servers`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `dd27f99490400b31fa14f96045a138fa217580a4`
- **Inspected Files**: `pyproject.toml`, `README.md`, `scripts/create_mcp_server.py`, `src/*/pyproject.toml`, `src/nps-business-enrollment/data_go_mcp/nps_business_enrollment/server.py`, `src/nps-business-enrollment/data_go_mcp/nps_business_enrollment/api_client.py`

### Preflight Findings Disposition
1. **`critical` `rce-pipe-shell` (4 findings)**: Found in `CONTRIBUTING.md:31`, `README.md:289`, `docs/creating-new-mcp-server.md:28`, and `scripts/create_mcp_server.py:26`. All are printed/documented `curl ... | sh` instructions for installing `uv`; not executed by any MCP server.
2. **`medium` `shell-exec-call` (2 findings)**: Found in `scripts/create_mcp_server.py:15,147`, an interactive developer cookiecutter scaffolding script unused by the runtime packages.

### Architecture & Versions
- UV workspace publishing 6 independent FastMCP packages on PyPI: `data-go-mcp.nps-business-enrollment` (`0.2.0`), `data-go-mcp.nts-business-verification` (`0.2.0`), `data-go-mcp.pps-narajangteo` (`0.1.1`), `data-go-mcp.fsc-financial-info` (`0.2.0`), `data-go-mcp.presidential-speeches` (`0.1.0`), and `data-go-mcp.msds-chemical-info` (`0.1.1`).

### Required Permissions & Environment
- `API_KEY` issued by Korea's Public Data Portal (`data.go.kr`).

### Caveats
- `nps-business-enrollment` connects to `http://apis.data.go.kr` over plain HTTP with `verify=False` and passes `serviceKey` as a query parameter (per upstream data.go.kr endpoint requirements).
