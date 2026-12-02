# Security & Quality Audit — MCP Reddit Server

- **Upstream**: `adhikasp/mcp-reddit` (`.`)
- **Pinned Commit**: `5dcae6742a5246a33dee6da2ad77e7b703715491`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `10` (`22,463` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS`  
**Pinned Commit**: `5dcae6742a5246a33dee6da2ad77e7b703715491`

### Inspected Files
- `pyproject.toml`, `smithery.yaml`, `Dockerfile`, `README.md`, `src/mcp_reddit/reddit_fetcher.py`

### Preflight Findings
- 0 critical, 0 high, 0 medium, 0 info findings.

### Security & Quality Assessment
- Exposes two read-only MCP tools (`fetch_reddit_hot_threads` and `fetch_reddit_post_content`) using `fastmcp` and `redditwarp`.
- Reads optional environment variables `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, and `REDDIT_REFRESH_TOKEN` via `os.getenv` solely to initialize `redditwarp.ASYNC.Client`.
- No prompt injection, credential exfiltration, obfuscated loaders, or unsafe install hooks found.

### Permissions, Env Vars & Caveats
- **Network**: Outbound requests to Reddit API.
- **Optional Env Vars**: `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_REFRESH_TOKEN`.
- **Caveat**: Upstream `README.md` uses an unpinned `git+` URL; `mcp_config_json` pins installation to commit `5dcae6742a5246a33dee6da2ad77e7b703715491`.
