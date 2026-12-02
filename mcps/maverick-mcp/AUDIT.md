# Security & Quality Audit — MaverickMCP

- **Upstream**: `wshobson/maverick-mcp` (`.`)
- **Pinned Commit**: `3c97ada5dc53a935a30f01f01a554d9f378049dd`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `417` (`5,251,475` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Audit Summary (`maverick-mcp`)

- **Pinned Commit:** `3c97ada5dc53a935a30f01f01a554d9f378049dd`
- **Verdict:** `PASS_WITH_NOTES`

### Inspected Files
- `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`
- `maverick/server/app.py`, `maverick/server/assembly.py`
- `tests/server/test_app.py`

### Preflight Findings Disposition
- **Medium (`bulk-env-access` at `tests/server/test_app.py:25`):** `snapshot = dict(os.environ)` is part of the `restore_environ` pytest fixture that snapshots and restores `os.environ` around `load_dotenv` unit tests. No secret exfiltration or runtime exposure; benign test hygiene.

### Required Permissions & Environment Variables
- **Core tools (Yahoo Finance / finviz / SQLite):** No API key required.
- **Optional DB/Cache:** `DATABASE_URL` (defaults to `sqlite:///maverick.db`), `REDIS_HOST`, `REDIS_PORT`.
- **Optional Research extra (BYOK):** `LLM_PROVIDER`, `LLM_API_KEY`, `LLM_MODEL`, `LLM_BASE_URL`, `EXA_API_KEY` or `RESEARCH_SEARCH_BACKEND=searxng` + `SEARXNG_BASE_URL`.

### Caveats
- **PyPI Name Collision:** `README.md` warns that the PyPI package `maverick-mcp-server` currently belongs to an unrelated project pending transfer; install/run via the pinned Git tag `v1.2.1` with `uvx` or the official Docker image (`ghcr.io/wshobson/maverick-mcp:1.2.1`).
- Educational/research use only; market data may be delayed or incomplete.
