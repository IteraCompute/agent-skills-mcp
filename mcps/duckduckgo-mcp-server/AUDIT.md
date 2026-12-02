# Security & Quality Audit — DuckDuckGo MCP Server

- **Upstream**: `nickclyde/duckduckgo-mcp-server` (`.`)
- **Pinned Commit**: `8182af3f2295017ca90527a924f48147fbf18d5b`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `16` (`375,793` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 0`

## AI Security & Quality Review

**Verdict:** PASS  
**Pinned Commit:** `8182af3f2295017ca90527a924f48147fbf18d5b`  

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `README.md`
- `src/duckduckgo_mcp_server/server.py` (all 1767 lines), `src/duckduckgo_mcp_server/test_server.py` (SSRF test cases)

### Preflight Findings Disposition
- **1 High (`sensitive-credential-path` in `.gitignore:171`):** Lists `.pypirc` to prevent accidental commit of PyPI credentials. Benign.
- **6 High (`raw-public-ip-url` in `src/duckduckgo_mcp_server/test_server.py`):** Unit tests verifying `_validate_public_url` blocks metadata/CGNAT/private IPs (`169.254.169.254`, `100.64.0.1`, `100.127.255.254`) and permits public IPs (`1.1.1.1`, `8.8.8.8`). Benign test assertions.

### Security & Runtime Notes
- Genuine MCP server (`duckduckgo-mcp-server==0.7.0`) exposing `search`, `fetch_content`, and `expand_link` tools with built-in rate limiting, in-memory TTL cache, and per-hop SSRF validation (`_validate_public_url`).
- **Optional Env Vars:** `DDG_SAFE_SEARCH`, `DDG_REGION`, `DDG_CA_CERTS`, `DDG_SEARCH_RPM`, `DDG_FETCH_RPM`, `DDG_PARSE_MODE`, `DDG_ALLOW_PRIVATE_URLS` (off by default).
- **Caveats:** No API key required. Do not enable `DDG_ALLOW_PRIVATE_URLS` or `DDG_SSL_VERIFY=0` in untrusted environments.
