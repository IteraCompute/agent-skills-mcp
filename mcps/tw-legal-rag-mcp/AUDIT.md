# Security & Quality Audit — Taiwan Legal RAG MCP Server

- **Upstream**: `aa0101181514/tw-legal-rag` (`.`)
- **Pinned Commit**: `55092e24b17bcde5b9a51d0b9325000b645da1d6`
- **License**: `NOASSERTION`
- **Category**: `legal-research-law`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `42` (`373,850` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `tw-legal-rag-mcp`

- **Pinned Commit**: `55092e24b17bcde5b9a51d0b9325000b645da1d6`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `server.json`, `pyproject.toml`, `LICENSE`, `README.md`, `README.en.md`, `twlegalrag/cli.py`, `twlegalrag/retrieval.py`, `twlegalrag/faithful/section_segmenter.py`, `docs/tlr_oauth_cli.py`, `skills/tw-legal-rag/SKILL.md`, `skills/tw-legal-rag/scripts/search_judgments.py`

### Preflight Findings Disposition
- `high` (`twlegalrag/faithful/section_segmenter.py:100`): `_ZW = '\u200b\u200c\u200d\ufeff'` strips zero-width Unicode characters when normalizing Taiwan court judgment text for deterministic citation verification. Benign.

### Required Authentication & Data Flow
- Remote MCP endpoint (`https://tlr.dr-legal.com.tw/mcp`, Streamable HTTP) uses OAuth 2.0 dynamic client registration; users sign in to a free Dr.Legal account on first connection.
- Optional local CLI (`twlegalrag==2.3.4`) uses `TWLEGALRAG_TLR_API_KEY` or OAuth PKCE tokens stored in `~/.twlegalrag/tlr_oauth.json` (`0600`).

### Caveats
- **Hosted remote service**: Only the CLI client, citation checker, and MCP docs are open/source-available (Elastic License 2.0 for v2.0.0+); the 22M+ judgment database and retrieval backend run remotely on `tlr.dr-legal.com.tw`.
- Search queries are sent to `tlr.dr-legal.com.tw` and may be logged for retrieval quality analysis; do not submit confidential client data. Retrieval aid only, not legal advice.
