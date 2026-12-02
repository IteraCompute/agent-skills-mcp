# Security & Quality Audit — Paws-on-MCP

- **Upstream**: `hemanth/paws-on-mcp` (`.`)
- **Pinned Commit**: `4714b37d81d343f339bde711f15697d0456ea511`
- **License**: `NOASSERTION`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `14` (`248,838` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `4714b37d81d343f339bde711f15697d0456ea511`
- **Inspected Files**: `README.md`, `requirements.txt`, `src/mcp_server.py`, `src/mcp_cli_client.py`, `tests/test_mcp_tools.py`
- **Preflight Disposition**: `0` critical, `0` high, `0` medium, `0` info findings.
- **Required Permissions / Env Vars**: Outbound HTTPS access to `hacker-news.firebaseio.com` and `api.github.com` (no API keys required for unauthenticated rate-limited queries); binds `http://127.0.0.1:8000/mcp/` via `streamable-http`.
- **Caveats**: Not published as a versioned PyPI package (`requirements.txt` contains unpinned `mcp[cli]`, `pillow`, `httpx`, `requests`, `rich`); defaults to `streamable-http` rather than `stdio`; internal wrapper tools (`analyze_hackernews_trends_with_ai`, `code_review_with_ai`) expect a `{"content": ...}` shape when calling sibling tool functions directly. Safe for local MCP specification testing and learning.
