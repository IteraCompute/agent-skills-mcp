# Security & Quality Audit — Google Security MCP Servers

- **Upstream**: `google/mcp-security` (`.`)
- **Pinned Commit**: `7dceed2998e84d274c01314e1ad8b386c93c5398`
- **License**: `Apache-2.0`
- **Category**: `secops-threat-intelligence`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `744` (`13,801,720` bytes)
- Findings: `critical: 3`, `high: 1`, `medium: 0`

## AI Security & Quality Review

# Security Audit: `google/mcp-security`

- **Pinned Commit:** `7dceed2998e84d274c01314e1ad8b386c93c5398`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `README.md`, `server/secops/pyproject.toml`, `server/secops/secops_mcp/server.py`, `server/gti/pyproject.toml`, `server/gti/gti_mcp/server.py`, `server/scc/pyproject.toml`, `server/scc/scc_mcp.py`, `server/secops-soar/pyproject.toml`, `server/secops-soar/secops_soar_mcp/server.py`, `docs/servers/secops_mcp.md`, `extensions/google-secops/GEMINI.md`, `extensions/google-secops/skills/setup-gemini-cli/SKILL.md`

## Preflight Findings Disposition
- **Critical (`rce-powershell-encoded` in `docs/servers/secops_mcp.md:857,860`):** Documentation usage example displaying sample Chronicle alert text for suspicious PowerShell activity; not executable code.
- **Critical (`rce-pipe-shell` in `extensions/google-secops/skills/setup-gemini-cli/SKILL.md:18`):** Skill Markdown advises guiding the user to install `uv` via `curl -LsSf https://astral.sh/uv/install.sh | sh`; never executed by the MCP servers and omitted from our setup instructions.
- **High (`sensitive-credential-path` in `.gitignore:182`):** Standard `.pypirc` gitignore entry.

## Architecture, Auth & Caveats
- Monorepo providing 4 standalone FastMCP Python servers (`google-secops-mcp==0.7.1`, `gti-mcp==0.1.4`, `scc-mcp==0.1.1`, `secops-soar-mcp==0.2.0`) over stdio.
- Uses Google Cloud ADC / `GOOGLE_APPLICATION_CREDENTIALS` / `SECOPS_SA_PATH`, `VT_APIKEY`, and `SOAR_URL` + `SOAR_APP_KEY`.
- **Caveat:** `server/secops/secops_mcp/server.py:38-41` contains fallback sample `DEFAULT_PROJECT_ID` (`725716774503`) and `DEFAULT_CUSTOMER_ID` (`c3c6260c1c9340dcbbb802603bbf9636`); always set `CHRONICLE_PROJECT_ID` and `CHRONICLE_CUSTOMER_ID` explicitly.
