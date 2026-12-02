# Security & Quality Audit — WhatsApp MCP Server

- **Upstream**: `verygoodplugins/whatsapp-mcp` (`.`)
- **Pinned Commit**: `26c695714eac2e0227b0dfd29a218edd0cf68e5b`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `87` (`4,079,908` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS`\n- **Pinned Commit**: `26c695714eac2e0227b0dfd29a218edd0cf68e5b`\n- **Inspected Files**: `server.json`, `README.md`, `.env.example`, `whatsapp-mcp-server/pyproject.toml`, `whatsapp-mcp-server/main.py`, `whatsapp-mcp-server/mcp_config.py`, `whatsapp-mcp-server/transcription.py`, `whatsapp-bridge/main.go`\n- **Preflight Findings**:\n  - 3 high (`sensitive-credential-path`): `whatsapp-bridge/main.go:2570` is a security comment explaining why `validateMediaPath` blocks reading `/Users/x/.ssh/id_rsa`; `whatsapp-mcp-server/transcription.py:120` and `README.md:372` explain disabling `.netrc`, redirects, and ambient proxies via `session.trust_env = False` and `allow_redirects=False`.\n  - 1 medium (`large-non-text-asset`): `example-use.png` (3.15 MB README screenshot).\n- **Security Review**: Strong defensive posture with `WHATSAPP_MEDIA_ROOTS` outbox path confinement, `.bridge-token` bearer auth (0600), SQLite parameterized queries, localhost default binding, and `SECURITY.md`.\n- **Required Permissions / Env**: Requires running the companion Go `whatsapp-bridge` (`go run .` + QR pairing) and configuring `WHATSAPP_DB_PATH`, `WHATSMEOW_DB_PATH`, `WHATSAPP_API_URL`, plus optional `WHATSAPP_BRIDGE_TOKEN`, `WHATSAPP_MEDIA_ROOTS`, `WHISPER_MODEL` / `WHATSAPP_TRANSCRIPTION_*`.\n- **Caveats**: Uses local SQLite message stores and optional outbound webhook forwarding (`WEBHOOK_ENABLED`/`WEBHOOK_URL` in Go bridge); `whatsapp-mcp-server` v0.7.0 is invoked via `uv --directory ... run main.py`.
