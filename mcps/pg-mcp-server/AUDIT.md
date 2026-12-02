# Security & Quality Audit — PostgreSQL MCP Server (pg-mcp)

- **Upstream**: `stuzero/pg-mcp-server` (`.`)
- **Pinned Commit**: `d693c43b3df7fdbaf8a5e4505f9fcafa6c577119`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `44` (`267,604` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`
**Pinned Commit:** `d693c43b3df7fdbaf8a5e4505f9fcafa6c577119`

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `docker-compose.yml`, `.env.example`, `README.md`
- `server/app.py`, `server/config.py`, `server/database.py`, `server/tools/connection.py`, `server/tools/query.py`, `server/tools/viz.py`, `server/resources/data.py`

### Preflight Findings Disposition
- Preflight reported `0` findings across 44 files.
- Manual inspection confirmed `server/app.py` serves FastMCP over Starlette/Uvicorn SSE (`0.0.0.0:8000`), `server/database.py` isolates DSNs behind deterministic UUIDv5 `conn_id`s, and enforces read-only transactions (`default_transaction_read_only: true` and `SET TRANSACTION READ ONLY`).

### Permissions, Env Vars & Caveats
- **Env Vars:** `LOG_LEVEL` (default `DEBUG`) on server; example clients use `DATABASE_URL`, `PG_MCP_URL`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `OLLAMA_URL`, `OLLAMA_MODEL`.
- **Caveats:** `server/app.py` binds to `0.0.0.0:8000` with no built-in SSE authentication (keep bound to localhost or behind auth proxy); `connect` accepts PostgreSQL DSNs as tool arguments (potential SSRF if exposed); `viz.py` interpolates `col.name`/`sql_query` into wrapper `SELECT` statements; `Dockerfile` fetches `https://astral.sh/uv/install.sh` without hash pinning.
