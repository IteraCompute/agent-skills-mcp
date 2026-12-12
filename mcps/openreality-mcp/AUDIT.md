# Security & Quality Audit — Open Reality 3D & Robotics MCP Server

- **Upstream**: `reality-opened/openreality` (`mcp`)
- **Pinned Commit**: `86f545d1ff1c9191cedc3e85dbae9b65fec29ced`
- **License**: `BSD-2-Clause` (`LICENSE`)
- **Category**: `spatial-3d-robotics`
- **Audit Date**: `2026-12-12`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Package subdirectory scanned (`mcp/`): `65` files (`675,735` bytes) — `critical: 0`, `high: 0`, `medium: 3` (`node:child_process` `spawn` in `src/login.ts:17` and unit test mocks `test/hardware.cli.test.ts:7`, `test/login.test.ts:11`)
- Monorepo root scanned (`.staging/openreality`): `369` files (`44,457,870` bytes) — `critical: 1` (benign prose comment in `server/server/ingest/frame_names.py:13` matching `prompt-injection-silent-exfil`), `high: 0`, `medium: 9` (6 demo `.mp4`/`.gif` assets in `docs/demo/` + the 3 `spawn` items above).

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `86f545d1ff1c9191cedc3e85dbae9b65fec29ced` (`reality-opened/openreality`, BSD-2-Clause)  
**Package / Version:** `openreality-mcp@0.4.0` (verified on npm)

### Inspected Files
- `mcp/package.json`, `mcp/README.md`, `mcp/skills/openreality/SKILL.md`, `LICENSE`, `README.md`
- `mcp/src/cli.ts` (305 lines), `mcp/src/app.ts` (84 lines), `mcp/src/config.ts` (49 lines)
- `mcp/src/login.ts` (145 lines), `mcp/src/http.ts` (151 lines), `mcp/src/session.ts` (174 lines)
- `mcp/src/hardware.ts` (102 lines), `mcp/src/services/broker.ts` (49 lines)
- `mcp/src/plugins/workspace.ts`, `mcp/src/plugins/scene.ts`, `mcp/src/plugins/export.ts`, `mcp/src/unzip.ts` (77 lines)

### Findings & Security Disposition
- **Runtime & Auth (`login.ts`, `session.ts`, `http.ts`):** Interactive `openreality-mcp login` binds a `127.0.0.1` ephemeral loopback server with a 32-byte `randomBytes` CSRF `state` check (`login.ts:21,53-89`) and uses `spawn(..., { detached: true, stdio: 'ignore' })` only to open the user's browser for `/cli-auth`. Credentials are written with `0o600` permissions to `~/.config/openreality/credentials.json` (`session.ts:69-73`) or supplied via `OPENREALITY_TOKEN`.
- **Filesystem & Archive Safety (`export.ts`, `unzip.ts`):** Export downloads normalize keys against `..` traversal (`export.ts:32`) and `extractZip` (`unzip.ts:63-75`) explicitly rejects absolute paths or `..` Zip Slip entries before writing to `OPENREALITY_ARTIFACTS_DIR`.
- **Hardware Bridge (`hardware.ts`):** Disabled by default unless the user explicitly creates `<OPENREALITY_DIR>/hardware.json` or sets `OPENREALITY_HARDWARE`. Strict Zod schema validation prevents tool namespace collisions with built-in prefixes.
- **Dependencies:** Only `@modelcontextprotocol/sdk`, `cordis`, and `zod`; no install hooks (`preinstall`/`postinstall`).
- **Notes & Caveats:**
  - By default (`DEFAULT_BROKER` in `config.ts:17`), the MCP server connects to the hosted Open Reality Modal broker (`https://galois77777--vggt-slam-streaming-web.modal.run`) and requires an account token (`OPENREALITY_TOKEN`). Users preferring offline or private execution can run `openreality-mcp simulator` or self-host the backend via `OPENREALITY_URL` (upstream notes self-hosted reconstruction models carry non-commercial upstream model weights restrictions).
