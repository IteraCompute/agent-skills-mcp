# Security & Quality Audit — MCP Atlassian (Jira & Confluence)

- **Upstream**: `sooperset/mcp-atlassian` (`.`)
- **Pinned Commit**: `fdcec2e0ef46613ab7a4116a59278321592746a1` (`v0.24.10`)
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-11`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Upstream repo scanned: `443` files (`7,151,045` bytes)
- Findings: `critical: 0`, `high: 30`, `medium: 1`, `info: 0`

## AI Line-by-Line Inspection

### Inspected Files
- `pyproject.toml`, `README.md`, `LICENSE`
- `src/mcp_atlassian/__init__.py`
- Preflight-flagged sections in `src/mcp_atlassian/jira/client.py`, `src/mcp_atlassian/confluence/client.py`, `src/mcp_atlassian/jira/config.py`, `src/mcp_atlassian/utils/ssl.py`, and `tests/unit/**`

### Preflight Findings Disposition
- **High (`sensitive-credential-path` in `jira/client.py`, `confluence/client.py`, `utils/ssl.py`, `docs/configuration.mdx`)**: Defensive security design explicitly setting `trust_env = False` on PAT and OAuth sessions so local `.netrc` cannot override or intercept explicit API tokens.
- **High (`unicode-zero-width` in `src/mcp_atlassian/jira/config.py:34`)**: Sanitization list stripping zero-width Unicode characters (`\u200b`, `\u200c`, `\u200d`, `\u2060`, `\ufeff`) from configuration values.
- **High / Medium (`raw-public-ip-url`, `sensitive-credential-path`, `shell-exec-call` in `tests/unit/**`)**: Unit test fixtures verifying SSRF protections against `169.254.169.254`, path-traversal guards against `../../../etc/shadow`, and attachment content safety checks.

### Permissions, Env Vars & Caveats
- Requires `JIRA_URL` / `JIRA_USERNAME` / `JIRA_API_TOKEN` (or `JIRA_PERSONAL_TOKEN` for Server/DC) and/or `CONFLUENCE_*` equivalents.
- Uses `truststore` for OS-native CA verification and pins modern AEAD TLS ciphers (`ECDHE+AESGCM:ECDHE+CHACHA20`) when serving HTTP/HTTPS transports.
- Supports `READ_ONLY_MODE=true` and `ENABLED_TOOLS` filtering for least-privilege deployments.
