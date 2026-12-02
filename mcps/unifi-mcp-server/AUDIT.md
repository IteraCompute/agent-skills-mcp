# Security & Quality Audit — UniFi MCP Server

- **Upstream**: `enuno/unifi-mcp-server` (`.`)
- **Pinned Commit**: `5c57d2f54af801f7be6f12960a82a620a0d733b1`
- **License**: `Apache-2.0`
- **Category**: `smart-home-iot`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `817` (`17,091,809` bytes)
- Findings: `critical: 10`, `high: 4`, `medium: 1`

## AI Security & Quality Review

**Verdict:** `PASS` | **Pinned Commit:** `5c57d2f54af801f7be6f12960a82a620a0d733b1` (`v0.13.0`)

**Inspected Files:** `pyproject.toml`, `package.json`, `server.json`, `Dockerfile`, `README.md`, `.env.example`, `src/main.py`, `.agents/skills/skill-card-generator/scripts/discover_assets.py`, `tests/unit/prompts/test_inventory_prompt.py`, `tests/unit/prompts/test_prompt_mcp_boundary.py`, `tests/unit/api/test_protect_client.py`, `.github/workflows/plugin-validation.yml`.

**Preflight Findings Disposition:**
- `sensitive-credential-path` in `discover_assets.py` (lines 186–188): Benign `SENSITIVE_FILENAMES` redaction list used to strip secrets from generated skill cards.
- `rce-pipe-shell` in `.github/workflows/*.yml`: GitHub Actions CI setup for `uv` and a comment rule; not part of the runtime MCP server.
- `raw-public-ip-url` in `tests/unit/api/test_protect_client.py:130`: Mock test assertion against RFC 5737 documentation IP `192.0.2.1`.
- `prompt-injection-override` in `tests/unit/prompts/*.py`: Negative security tests confirming hostile arguments are treated as untrusted data.
- `large-non-text-asset`: Project logo PNG (`assets/unifi-mcp-serer-logo.png`).

**Permissions, Env Vars & Caveats:**
- Requires `UNIFI_API_KEY`; optional `UNIFI_API_TYPE` (`local`, `cloud-ea`, `cloud-v1`), `UNIFI_LOCAL_HOST`, `UNIFI_READ_ONLY`, `UNIFI_DRY_RUN`, and `MCP_AUTH_TOKEN` (enforced for non-stdio network transports).
- Optional telemetry/notes integrations (`AGNOST_ENABLED`, `SUPERMEMORY_ENABLED`) are disabled by default. Note `package.json` is an npm metadata stub pointing to the Python PyPI/Docker distribution.
