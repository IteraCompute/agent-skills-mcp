# Security & Quality Audit — Hass-MCP (Home Assistant)

- **Upstream**: `voska/hass-mcp` (`.`)
- **Pinned Commit**: `583ccdaa14c6b950936b2344b29ccad00083dbe5`
- **License**: `MIT`
- **Category**: `smart-home-iot`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `32` (`412,788` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`\n- **Pinned Commit**: `583ccdaa14c6b950936b2344b29ccad00083dbe5`\n- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `CHANGELOG.md`, `SECURITY.md`, `.env.example`, `app/__main__.py`, `app/run.py`, `app/config.py`\n- **Preflight Findings**: 0 critical/high/medium/info findings.\n- **Security Review**: Genuine Python MCP server (`hass-mcp`, latest tagged release `0.6.2` in `CHANGELOG.md`, `hatch-vcs` dynamic versioning) supporting stdio (default) and optional `--http` streamable HTTP bound to `127.0.0.1` by default. Validates Home Assistant identifiers before REST path construction, uses OS truststore for TLS, and creates automatic dashboard backups (`HASS_MCP_BACKUP_DIR`) with dry-run previews and write locks before Lovelace edits.\n- **Required Env Vars**: `HA_URL` (e.g. `http://homeassistant.local:8123`), `HA_TOKEN` (Home Assistant Long-Lived Access Token), optional `HASS_MCP_BACKUP_DIR`, `MCP_HOST`, `MCP_PORT`.\n- **Caveats**: Requires Python >= 3.13 (or Docker image `voska/hass-mcp:0.6.2`); mount a persistent volume for `HASS_MCP_BACKUP_DIR` if running in Docker.
