# Security & Quality Audit — World Intelligence MCP Server

- **Upstream**: `marc-shade/world-intel-mcp` (`.`)
- **Pinned Commit**: `fdebf9a8de6e00ed688053dd647cafedc179708b`
- **License**: `MIT`
- **Category**: `osint-global-intelligence`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `293` (`6,054,161` bytes)
- Findings: `critical: 0`, `high: 6`, `medium: 2`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `fdebf9a8de6e00ed688053dd647cafedc179708b`
- **Inspected Files**: `pyproject.toml`, `README.md`, `src/world_intel_mcp/__init__.py`, `src/world_intel_mcp/server.py`, `src/world_intel_mcp/tests/test_guide.py`, `src/world_intel_mcp/tests/test_sources_cyclone_forecasts.py`
- **Preflight Findings Disposition**:
  - `high` (`unicode-zero-width`) at `test_guide.py:1793,1802` and `test_sources_cyclone_forecasts.py:1357`: Defensive unit tests verifying prompt rendering strips `Cc`/`Cf` zero-width characters, blocks disguised tool names, and refuses malformed URLs.
  - `high` (`raw-public-ip-url`) at `test_sources_cyclone_forecasts.py:1230,1236,1251`: `respx` mock tests verifying that HTTP 302 redirects to `169.254.169.254` (metadata SSRF) and `10.0.0.5` are refused and never followed.
  - `medium` (`bulk-env-access`) in `test_gdelt_floor.py` and `test_guide.py`: Subprocess test harness copying `os.environ`.
- **MCP Verification**: Genuine Python MCP server (`world-intel-mcp==0.11.0`) exposing 160 tools, 29 prompts, and 3 resources across 30+ global intelligence domains over stdio.
- **Permissions / Env Vars / Caveats**: Most feeds use free unauthenticated public APIs; optional keys include `FRED_API_KEY`, `ACLED_EMAIL`, `ACLED_PASSWORD`, `UCDP_ACCESS_TOKEN`, `NASA_FIRMS_API_KEY`, `EIA_API_KEY`, `CLOUDFLARE_API_TOKEN`, `OPENSKY_CLIENT_ID`, `OPENSKY_CLIENT_SECRET`, `TOMTOM_API_KEY`, and `WINDY_API_KEY`. Writes SQLite cache/history under `~/.cache/world-intel-mcp/`.
