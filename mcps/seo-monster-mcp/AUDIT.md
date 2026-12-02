# Security & Quality Audit — SEOMonster MCP Server

- **Upstream**: `avansaber/seo-monster` (`.`)
- **Pinned Commit**: `700811aca2b9eb76bf734b7decec3dc2c026af20`
- **License**: `MIT`
- **Category**: `seo-growth-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `235` (`2,441,240` bytes)
- Findings: `critical: 2`, `high: 5`, `medium: 0`

## AI Security & Quality Review

## Security Audit: seo-monster-mcp

- **Pinned Commit**: `700811aca2b9eb76bf734b7decec3dc2c026af20`
- **Verdict**: `PASS`
- **Inspected Files**: `pyproject.toml`, `server.json`, `README.md`, `src/seo_mcp/__init__.py`, `src/seo_mcp/auth.py`, `src/seo_mcp/server.py`, `tests/test_public_default.py`, `tests/test_serp_path_hardening.py`, `companion/evaluation/fixtures/serp_malicious.json`

### Preflight Findings Disposition
- `companion/evaluation/fixtures/serp_malicious.json:11` & `tests/test_serp_path_hardening.py:321` (`prompt-injection-override`, critical): synthetic untrusted SERP test strings used specifically to verify that injected instructions are flagged as untrusted data and never executed.
- `tests/test_public_default.py` & `tests/test_serp_path_hardening.py` (`raw-public-ip-url`, 5 high): mocked SSRF regression tests verifying that `HttpClient` blocks loopback (`127.0.0.1`), cloud metadata (`169.254.169.254`, `168.63.129.16`), and private IP ranges, including across redirects.

### Architecture & Security Controls
- Genuine Python MCP server (`seo-monster` v`0.11.2`) exposing 70 typed tools across Google Search Console, GA4, PageSpeed Insights, CrUX, Cloudflare, IndexNow, AI citation tracking, and technical SEO audits.
- Strong SSRF defenses (publicly routable targets only, proxy bypass refusal), read-first defaults, and destructive Cloudflare operations gated behind `SEO_MCP_ALLOW_DESTRUCTIVE` plus per-call confirmation tokens.

### Permissions, Env Vars & Caveats
- User-credential-driven; no hardcoded secrets. Optional credentials include `SEO_MCP_GOOGLE_OAUTH_CLIENT`, `SEO_MCP_GOOGLE_TOKEN` (or `SEO_MCP_GOOGLE_CREDENTIALS`), `PSI_API_KEY`, `CF_API_TOKEN`, `SEO_MCP_INDEXNOW_KEY`, and optional AI/SERP provider keys.
- Run `uvx seo-monster==0.11.2 auth` in a terminal once before using Google OAuth tools in GUI MCP clients.
