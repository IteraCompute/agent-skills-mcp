# Security & Quality Audit — Codex MCP Server

- **Upstream**: `tuannvm/codex-mcp-server` (`.`)
- **Pinned Commit**: `a57acb6080ae41139211fdfabf2bce4851a86b1a`
- **License**: `NOASSERTION`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `38` (`454,392` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 4`

## AI Security & Quality Review

## Security & Quality Audit: `codex-mcp-server`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `a57acb6080ae41139211fdfabf2bce4851a86b1a`
- **Package Version**: `codex-mcp-server@1.4.10`

### Inspected Files
- `package.json`, `README.md`, `docs/plan.md`
- `src/index.ts`, `src/server.ts`, `src/utils/command.ts`, `src/tools/handlers.ts`

### Preflight Findings Disposition
- **Medium (`shell-exec-call`)** in `src/utils/command.ts`, `src/__tests__/mcp-stdio.test.ts`, and `docs/plan.md`: Expected behavior—the server wraps the local `codex` CLI via `child_process.spawn` with Zod-validated tool schemas (`codex`, `review`, `websearch`, `ping`, `help`, `listSessions`) and enforces a 10 MB stdout/stderr cap.

### Permissions, Environment Variables & Caveats
- **Prerequisites**: Requires `@openai/codex` CLI (`>=0.75.0`) installed and authenticated (`codex login --api-key`).
- **Optional Env Vars**: `CODEX_MCP_CALLBACK_URI`, `CODEX_DEFAULT_MODEL`, `STRUCTURED_CONTENT_ENABLED`.
- **Caveats**: On Windows (`win32`), `executeCommand` and `executeCommandStreaming` set `shell: true` with `escapeArgForWindows`; users should only pass trusted prompts and working directories, and avoid `fullAuto: true` in untrusted repositories.
