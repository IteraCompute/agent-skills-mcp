# Security & Quality Audit — Claw Orchestrator MCP Server

- **Upstream**: `Enderfga/claw-orchestrator` (`.`)
- **Pinned Commit**: `e6f02825073cbb4ef80694f402eaf3f6fa1c9f57`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `484` (`10,361,742` bytes)
- Findings: `critical: 8`, `high: 10`, `medium: 38`

## AI Security & Quality Review

## Security & Quality Audit: `claw-orchestrator-mcp`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `e6f02825073cbb4ef80694f402eaf3f6fa1c9f57`
- **Package Version**: `@enderfga/claw-orchestrator@8.1.0`

### Inspected Files
- `package.json`, `README.md`, `install.sh`, `bin/mcp-server.ts`, `src/index.ts`, `src/kernel/secrets.ts`
- `skills/references/mcp.md`, `skills/references/openai-compat.md`, `skills/references/claude-cli-tracking.md`

### Preflight Findings Disposition
- **Critical (`rce-pipe-shell`)** in `install.sh`, `README.md`, `CHANGELOG.md`, `skills/references/getting-started.md`, `skills/references/multi-engine.md`: Documentation references and optional OpenClaw plugin `install.sh` script. The `clawo-mcp` MCP server entrypoint (`bin/mcp-server.ts`) does not execute remote shell installers.
- **High (`unicode-zero-width`)** in `skills/references/openai-compat.md:246` and `CHANGELOG.md:2755`: Documentation illustrating defense against zero-width tag-smuggling attacks (`</\u200buser>`).
- **High (`sensitive-credential-path`)** in `skills/references/claude-cli-tracking.md:52`: Release note mentioning Claude CLI's own `.npmrc` prompt behavior.
- **Medium (`shell-exec-call`)** across `src/engine-spawn.ts`, `src/council.ts`, etc.: Expected subprocess orchestration for coding agent CLIs; `src/kernel/secrets.ts` (`withoutServerCredential`) strips `OPENCLAW_SERVER_TOKEN` and `CLAWO_AUTH_TOKEN` from child environments.

### Permissions, Environment Variables & Caveats
- **Env Vars**: Engine API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`), `CLAWO_MCP_TOOLS` (optional tool allowlist), `CLAWO_NO_EMBEDDED_SERVER` (set to `1` by `clawo-mcp`).
- **Caveats**: Exposes 86 powerful tools that spawn coding CLIs and run acceptance-test commands on the host; run only in trusted workspaces and restrict exposed tools with `CLAWO_MCP_TOOLS` when needed.
