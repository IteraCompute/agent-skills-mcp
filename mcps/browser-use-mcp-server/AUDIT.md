# Security & Quality Audit — Browser Use MCP Server

- **Upstream**: `kontext-security/browser-use-mcp-server` (`.`)
- **Pinned Commit**: `a9864a400979e6e80fac9bff3e38adf3fa4e64cb`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `30` (`260,883` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: browser-use-mcp-server

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `a9864a400979e6e80fac9bff3e38adf3fa4e64cb`
- **Inspected Files**: `pyproject.toml`, `uv.lock`, `Dockerfile`, `.env.example`, `.cursor/mcp.json`, `README.md`, `server/server.py`, `src/browser_use_mcp_server/cli.py`, `src/browser_use_mcp_server/server.py`, `.github/workflows/python-publish.yml`.
- **Preflight Findings Disposition**:
  - `critical` (`rce-pipe-shell` in `README.md:26`): `curl -LsSf https://astral.sh/uv/install.sh | sh` appears solely as a prerequisite installation instruction in `README.md` (not in Python source, Dockerfile, or install hooks). Omitted from generated `mcp_readme_md`.
- **Security & Architecture Review**:
  - Implements an async Playwright/`browser-use` MCP server (`browser_use`, `browser_get_result`, and `resource://browser_task/<id>`) using `ChatOpenAI(model="gpt-4o")`.
  - No credential exfiltration or hidden instructions.
- **Required Env Vars / Caveats**:
  - Requires `OPENAI_API_KEY`; optional `CHROME_PATH`, `PATIENT` (`true`/`false`), `ANONYMIZED_TELEMETRY=false`.
  - `server/server.py` binds Uvicorn to `0.0.0.0` by default, and `--stdio` mode spawns an external `mcp-proxy` subprocess (`subprocess.Popen`). In async mode (`PATIENT=false`), tool responses instruct clients to poll every 5 seconds. Dockerfile uses a default VNC password (`browser-use`) unless `/run/secrets/vnc_password` is mounted.
