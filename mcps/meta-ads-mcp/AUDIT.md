# Security & Quality Audit — Meta Ads MCP Server

- **Upstream**: `pipeboard-co/meta-ads-mcp` (`.`)
- **Pinned Commit**: `5ba9b7da21aca61392d546f3b3d59ef05ea021a1`
- **License**: `Apache-2.0`
- **Category**: `digital-marketing-ads`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `111` (`1,518,009` bytes)
- Findings: `critical: 0`, `high: 22`, `medium: 0`

## AI Security & Quality Review

## Security Audit: meta-ads-mcp

- **Pinned Commit:** `5ba9b7da21aca61392d546f3b3d59ef05ea021a1`
- **Verdict:** `PASS_WITH_NOTES`
- **Package Version:** `1.0.128` (`pyproject.toml`)
- **Inspected Files:** `pyproject.toml`, `Dockerfile`, `server.json`, `smithery.yaml`, `README.md`, `meta_ads_mcp/__init__.py`, `meta_ads_mcp/__main__.py`, `meta_ads_mcp/core/server.py`, `meta_ads_mcp/core/auth.py`, `meta_ads_mcp/core/utils.py`

### Preflight Disposition
- **0 critical, 22 high, 0 medium, 0 info** findings — all 22 `raw-public-ip-url` hits are false positives from SSRF defense documentation and testing:
  - `SECURITY.md` and `meta_ads_mcp/core/utils.py` (line 223 comment explaining cloud metadata `169.254.169.254` blocking in `validate_public_url`).
  - `tests/test_ssrf_url_validation.py`: Unit tests asserting that `169.254.169.254`, `100.64.0.0/10`, `1.1.1.1`, `8.8.8.8`, and internal redirects are blocked.

### Security & Functionality Assessment
- Genuine FastMCP Python server exposing 28+ Meta Ads tools (campaigns, ad sets, ads, creatives, image upload/download, insights, targeting).
- Implements SSRF validation (`validate_public_url` + redirect hook), secret redaction (`redact_secret`), and `0o600`/`0o700` file permissions on POSIX for local `token_cache.json` and `meta_ads_debug.log`.
- `PIPEBOARD_API_TOKEN` exchange was intentionally removed in code with clear stderr warning; local mode authenticates directly against Meta Graph API (`graph.facebook.com`).

### Required Permissions & Environment Variables
- Recommended local auth: `META_ACCESS_TOKEN` (from your own Meta Developer App).
- Alternative OAuth flow: `META_APP_ID` and optional `META_APP_SECRET` (starts temporary `localhost` callback server and opens browser).

### Caveats
- **License discrepancy:** Repository metadata reports `Apache-2.0`, but `pyproject.toml` and `README.md` specify `BUSL-1.1` (Business Source License 1.1, converting to Apache 2.0 on 2029-01-01).
- `auth.py` defines a default fallback `META_APP_ID` (`779761636818489`) if `META_APP_ID` and `META_ACCESS_TOKEN` are unset; always supply your own `META_ACCESS_TOKEN` or `META_APP_ID` for local runs.
- Streamable HTTP mode disables DNS rebinding protection for nginx reverse-proxy compatibility; restrict to trusted loopback/private networks.
