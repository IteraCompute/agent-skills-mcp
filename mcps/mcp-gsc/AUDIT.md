# Security & Quality Audit — Google Search Console MCP Server

- **Upstream**: `AminForou/mcp-gsc` (`.`)
- **Pinned Commit**: `fb2330c16f45c0adf0a8c4981364a4b26f30df41`
- **License**: `MIT`
- **Category**: `seo-growth-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `29` (`1,932,202` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `fb2330c16f45c0adf0a8c4981364a4b26f30df41`

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `README.md`, `gsc_server.py`

### Disposition of Preflight Findings
- `README.md:127` (`rce-pipe-shell`): Standard `uv` installation instructions (`curl -LsSf https://astral.sh/uv/install.sh | sh`) in documentation only; no executable install hooks or hidden scripts exist.

### Functionality & Security Review
- `gsc_server.py` implements a genuine `FastMCP("gsc-server")` server (`mcp-search-console` `0.4.2`, Python `>=3.11`) supporting `stdio` (default) and `sse` (`MCP_TRANSPORT=sse`) transports.
- Requests `webmasters.readonly` OAuth scope by default; destructive tools (`add_site`, `delete_site`, `delete_sitemap`) are disabled unless `GSC_ALLOW_DESTRUCTIVE=true`.
- Blocking Google Search Console API calls are offloaded with `asyncio.to_thread`, and OAuth tokens are persisted in the user config dir (`platformdirs.user_config_dir("mcp-gsc")` or `GSC_CONFIG_DIR`).

### Permissions, Environment Variables & Caveats
- Credentials: Provide either `GSC_OAUTH_CLIENT_SECRETS_FILE` (Desktop OAuth JSON) or `GSC_CREDENTIALS_PATH` + `GSC_SKIP_OAUTH=true` (Service Account JSON). Do not set both to non-existent paths, as startup checks fail fast on missing explicit credential paths.
- Optional env vars: `GSC_ALLOW_DESTRUCTIVE` (`false` default), `GSC_DATA_STATE` (`all`/`final`), `GSC_CONFIG_DIR`, `MCP_TRANSPORT` (`stdio`/`sse`), `MCP_HOST`, `MCP_PORT`.
- Caveat: When `MCP_TRANSPORT=sse` is enabled for remote/Docker use, DNS-rebinding protection is explicitly disabled for custom `MCP_HOST` binding.
