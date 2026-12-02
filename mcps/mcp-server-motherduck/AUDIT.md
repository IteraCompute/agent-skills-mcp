# Security & Quality Audit — MotherDuck & DuckDB MCP Server

- **Upstream**: `motherduckdb/mcp-server-motherduck` (`.`)
- **Pinned Commit**: `181ad176d09993b10d6aa6073810a30fe12623db`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `47` (`565,456` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`
**Pinned Commit:** `181ad176d09993b10d6aa6073810a30fe12623db`

### Inspected Files
- `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `.gitignore`
- `src/mcp_server_motherduck/__init__.py`, `src/mcp_server_motherduck/configs.py`, `src/mcp_server_motherduck/server.py`, `src/mcp_server_motherduck/database.py`

### Preflight Findings Disposition
- **High (`sensitive-credential-path` at `.gitignore:183`):** False positive; `.gitignore` simply lists `.pypirc` so PyPI credentials are ignored by Git. No source code accesses `.pypirc`.

### Permissions, Env Vars & Caveats
- **Env Vars:** `motherduck_token` / `MOTHERDUCK_TOKEN` (MotherDuck auth), `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `AWS_DEFAULT_REGION`, `AWS_ENDPOINT` (optional S3 attachment), `HOME` (DuckDB extensions/config), plus `MCP_*` CLI env equivalents.
- **Security Controls:** Local files and MotherDuck connections default to read-only (`--read-write` opt-in); MotherDuck read-only mode validates read-scaling tokens (`__md_duckling_id()`). For untrusted multi-tenant use, enable `--motherduck-saas-mode` or `--init-sql` DuckDB restrictions as documented in `README.md`.
