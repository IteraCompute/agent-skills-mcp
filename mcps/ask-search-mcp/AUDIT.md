# Security & Quality Audit — ask-search MCP Server

- **Upstream**: `ythx-101/ask-search` (`.`)
- **Pinned Commit**: `901c1ec1f80704a0b0556c9281826d8b047ac581`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `13` (`33,260` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`
**Pinned Commit:** `901c1ec1f80704a0b0556c9281826d8b047ac581`

### Inspected Files
- `README.md`, `SKILL.md`, `install.sh`, `mcp/server.py`, `scripts/core.py`, `searxng/docker-compose.yml`

### Preflight Findings Disposition
- Preflight reported `0` findings across 13 files.
- Manual inspection confirmed `mcp/server.py` runs `FastMCP("ask-search")` over stdio exposing `web_search`, `web_search_news`, and `web_search_tavily`. `scripts/core.py` invokes `subprocess.run(["curl", "-sS", "--max-time", "15", url])` without `shell=True` using `urllib.parse.urlencode`, and `install.sh` only creates a local CLI wrapper without remote script piping.

### Permissions, Env Vars & Caveats
- **Env Vars:** `SEARXNG_URL` (default `http://localhost:8080`), optional `SEARCH_PROVIDER` (`searxng` or `tavily`), and optional `TAVILY_API_KEY` (only used by `web_search_tavily` / Tavily mode).
- **Caveats:** No `pyproject.toml` is provided; requires Python >= 3.10 with `pip install mcp` (and `tavily-python>=0.5.0` if using Tavily), plus `curl` on `PATH` and a running SearxNG instance with `json` enabled in `search.formats`.
