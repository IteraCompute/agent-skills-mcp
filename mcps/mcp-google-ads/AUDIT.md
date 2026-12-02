# Security & Quality Audit — Google Ads MCP Server

- **Upstream**: `cohnen/mcp-google-ads` (`.`)
- **Pinned Commit**: `461a1d673cf1c369e8b95fc9b5b1d9cb7f3ebb4a`
- **License**: `MIT`
- **Category**: `digital-marketing-ads`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `21` (`786,283` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`mcp-google-ads`)

- **Pinned Commit:** `461a1d673cf1c369e8b95fc9b5b1d9cb7f3ebb4a`
- **Verdict:** `PASS_WITH_NOTES`

### Inspected Files
- `pyproject.toml`, `requirements.txt`, `.env.example`, `README.md`
- `google_ads_server.py`

### Preflight Findings Disposition
- Preflight reported **0 critical, 0 high, 0 medium, and 0 info** findings.
- Manual inspection of `google_ads_server.py` confirms standard Google Ads API v19 REST/GAQL queries via `requests` and `google-auth` / `google-auth-oauthlib`, exposing FastMCP stdio tools (`list_accounts`, `execute_gaql_query`, `get_campaign_performance`, `get_ad_performance`, `run_gaql`, `list_resources`, image asset analysis).

### Required Permissions & Environment Variables
- `GOOGLE_ADS_DEVELOPER_TOKEN` (required)
- `GOOGLE_ADS_CREDENTIALS_PATH` (required path to OAuth client secret / token JSON or service account JSON)
- `GOOGLE_ADS_AUTH_TYPE` (`oauth` or `service_account`, default `oauth`)
- Optional: `GOOGLE_ADS_LOGIN_CUSTOMER_ID`, `GOOGLE_ADS_CLIENT_ID`, `GOOGLE_ADS_CLIENT_SECRET`, `GOOGLE_ADS_IMPERSONATION_EMAIL`.

### Caveats
- `pyproject.toml` (`0.1.0`) defines no `[project.scripts]` entrypoint and is not published as a standalone CLI on PyPI, so users must clone the pinned commit and run `google_ads_server.py` via `uv` or Python venv.
- In `oauth` mode, first-time interactive login opens a local OAuth server (`InstalledAppFlow.run_local_server`) and caches the token JSON at `GOOGLE_ADS_CREDENTIALS_PATH`.
