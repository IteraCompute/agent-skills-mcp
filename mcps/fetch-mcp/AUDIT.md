# Security & Quality Audit — Fetch MCP Server

- **Upstream**: `modelcontextprotocol/servers` (`src/fetch`)
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `43` (`722,059` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64` (`modelcontextprotocol/servers`, `src/fetch`)
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `src/mcp_server_fetch/__init__.py`, `src/mcp_server_fetch/server.py`, `tests/test_protocol.py`
- **Preflight Disposition**:
  - `raw-public-ip-url` (`tests/test_protocol.py` lines 969, 1148, 1159): **Benign test fixture**. These occurrences are pytest assertions verifying that the SSRF guard refuses redirects and fetches to the AWS/cloud link-local metadata endpoint `169.254.169.254` by default (and tests `--allow-private-ips` behavior).
- **Permissions, Env Vars & Caveats**:
  - Performs outbound HTTP(S) GET requests capped at 5 MiB decoded response size and 30 s default timeout (`FETCH_TIMEOUT_MS` or `--timeout-ms`).
  - Refuses loopback, RFC 1918, link-local, CGNAT, and non-public IPv6 destinations at connect time (`pin_direct_connections`) unless `--allow-private-ips` is explicitly passed. Note: when using `--proxy-url` or `HTTP_PROXY`/`HTTPS_PROXY`/`ALL_PROXY`, the proxy performs the final DNS resolution and connection.
  - Autonomous `fetch` tool calls respect `robots.txt` unless `--ignore-robots-txt` is passed; `--allowed-hosts` restricts allowed domains/IPs.
  - Optionally invokes Node.js/npm for Readability.js HTML extraction unless `--no-readability-js` is set.
