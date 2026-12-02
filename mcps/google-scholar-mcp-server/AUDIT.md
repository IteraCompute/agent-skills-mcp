# Security & Quality Audit — Google Scholar MCP Server

- **Upstream**: `JackKuo666/Google-Scholar-MCP-Server` (`.`)
- **Pinned Commit**: `738d60a4d69464731e7c5b3a61767c06ff2cec0d`
- **License**: `NOASSERTION`
- **Category**: `academic-research-papers`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`16,928` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `738d60a4d69464731e7c5b3a61767c06ff2cec0d`

### Inspected Files
- `pyproject.toml`, `requirements.txt`, `README.md`, `google_scholar_server.py`, `google_scholar_web_search.py`

### Preflight Findings
- 0 critical, 0 high, 0 medium, 0 info findings.

### Security & Quality Assessment
- Genuine FastMCP server exposing three academic lookup tools (`search_google_scholar_key_words`, `search_google_scholar_advanced`, `get_author_info`) backed by `requests`/`BeautifulSoup` and `scholarly`.
- No credential access, exfiltration, prompt injection, or malicious install hooks present.

### Permissions, Env Vars & Caveats
- **Network**: Outbound HTTPS to `scholar.google.com`.
- **Env Vars**: None required.
- **Caveats**:
  1. `license_spdx` is `NOASSERTION` (no `LICENSE` file in repository).
  2. `pyproject.toml` defines no `[project.scripts]` entrypoint, and `README.md` references `-m google_scholar_mcp_server` while the actual entrypoint file is `google_scholar_server.py`.
  3. Direct HTML scraping of Google Scholar may encounter rate limits or CAPTCHAs, and `advanced_google_scholar_search` builds query strings without URL-encoding parameters.
