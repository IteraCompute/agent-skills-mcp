# Security & Quality Audit — dbt MCP Server

- **Upstream**: `dbt-labs/dbt-mcp` (`.`)
- **Pinned Commit**: `7c7e29ea4b08699d7dbb85bc204b414b6438b1ba`
- **License**: `Apache-2.0`
- **Category**: `data-analysis-visualization`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `590` (`3,724,081` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit: `dbt-mcp`

- **Verdict**: `PASS`
- **Pinned Commit**: `7c7e29ea4b08699d7dbb85bc204b414b6438b1ba`
- **Package Version**: `dbt-mcp==2.10.3` (verified via `CHANGELOG.md` and PyPI)

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `manifest.json`, `.env.example`, `README.md`, `CHANGELOG.md`
- `src/dbt_mcp/main.py`, `.github/workflows/run-checks-pr.yaml`

### Preflight Findings Disposition
- **Critical (`rce-pipe-shell`)** in `.github/workflows/run-checks-pr.yaml:78`: GitHub Actions PR documentation check step installing `d2` v0.9.0; not included in the Python package or runtime MCP server.

### Permissions, Environment Variables & Caveats
- **Env Vars**: `DBT_HOST`, `DBT_PROD_ENV_ID`, `DBT_DEV_ENV_ID`, `DBT_USER_ID`, `DBT_TOKEN`, `DBT_PROJECT_DIR`, `DBT_PATH`, plus feature flags such as `DBT_MCP_ENABLE_SQL`, `DBT_MCP_ENABLE_SEMANTIC_LAYER`, `DBT_MCP_ENABLE_DBT_CLI`, `DBT_MCP_ENABLE_ADMIN_API`, and `DISABLE_TOOLS`.
- **Caveats**: Enabling dbt CLI tools (`run`, `build`, `clone`, `show`) allows the MCP client to execute dbt commands against your configured warehouse; keep destructive/CLI toolsets disabled unless intended.
