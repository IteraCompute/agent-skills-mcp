# Security & Quality Audit — Anki MCP Server

- **Upstream**: `ankimcp/anki-mcp-server` (`.`)
- **Pinned Commit**: `cba16a6dccbc31647d21f765d7da4480be242f32`
- **License**: `MIT`
- **Category**: `education-learning-guides`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `279` (`5,144,652` bytes)
- Findings: `critical: 1`, `high: 21`, `medium: 8`

## AI Security & Quality Review

- **Pinned Commit**: `cba16a6dccbc31647d21f765d7da4480be242f32`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `server.json`, `bin/ankimcp.js`, `README.md`, `llms-full.txt`, `src/http/guards/origin-validation.guard.ts`, `src/services/ngrok.service.ts`, `src/tunnel/commands/perform-login.ts`
- **Preflight Findings Disposition**:
  - `rce-pipe-shell` (`llms-full.txt:3790`): Documentation text from an embedded MCP SDK guide mentioning `uv` installation; never executed by this Node.js server.
  - `npm-lifecycle-hook` (`package.json`): `prepare: husky` (standard dev git hook setup).
  - `sensitive-credential-path` & `raw-public-ip-url` (`*.spec.ts`, `CHANGELOG.md`): Unit tests asserting that media tools block `.ssh/id_rsa`, `/etc/shadow`, and metadata IP `169.254.169.254` (SSRF and path-traversal protections).
  - `suspicious-exfil-endpoint` & `shell-exec-call`: `OriginValidationGuard` tests wildcard `ALLOWED_ORIGINS` (`*.ngrok.io`); `NgrokService` spawns `ngrok` only when `--tunnel` is requested; `performLogin` uses `execFile` safely (no shell) during explicit `--login`.
- **Permissions & Env Vars**: Connects to local AnkiConnect (`ANKI_CONNECT_URL`, default `http://localhost:8765`), optional `ANKI_CONNECT_API_KEY`, `READ_ONLY`, `DISABLED_TOOLS`, `MEDIA_IMPORT_DIR`. Requires Node.js `>=22.12.0` and `--stdio` flag for STDIO transport.
