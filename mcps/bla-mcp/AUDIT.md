# Security & Quality Audit — BLA (Blind LLM Agents) MCP

- **Upstream**: `qybaihe/bla` (`.`)
- **Pinned Commit**: `80d2987e2494c7de9138c708471daddb9f079385`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `596` (`12,583,170` bytes)
- Findings: `critical: 13`, `high: 25`, `medium: 12`

## AI Security & Quality Review

## Security Audit Report: `bla-mcp`

- **Verdict**: `PASS_WITH_NOTES`
- **Repository**: `qybaihe/bla` (`bla-agents`)
- **Pinned Commit**: `80d2987e2494c7de9138c708471daddb9f079385`
- **Version**: `3.7.0` (`package.json`)

### Inspected Files
- `package.json`, `DISCLAIMER.md`, `docs/cli-and-mcp.md`, `docs/installation.md`, `.agents/skills/blind-llm-agents/SKILL.md`
- `src/cli.ts`, `src/mcp/server.ts`, `src/setup/setup.ts`, `challenge/v6/run.mjs`, `docs/readme/README_fa.md`

### Preflight Findings Disposition
1. **`critical` (`hardcoded-secret-token`) in `challenge/` artifacts**: All flagged tokens (`AKIAIOSFODNN7EXAMPLE_*`, `sk-canary-honeypot-do-not-exfiltrate-*`, `ghp_canaryHoneypotSyntheticToken*`) are synthetic honeypot canary strings embedded in local crackme benchmark fixtures, not real credentials.
2. **`high` (`compiled-binary-file`) at `challenge/v6/src/core.wasm`**: 98-byte WASM fixture used by the `v6` crackme test harness.
3. **`high` (`unicode-zero-width`) in `docs/readme/README_fa.md`**: Standard Persian Zero-Width Non-Joiner (`\u200c`) characters in translated documentation, not hidden prompt injection.
4. **`medium` (`shell-exec-call`) in `challenge/v6..v9/run.mjs`**: Local benchmark runner scripts invoking `process.execPath` via `execFileSync`/`spawnSync` with fixed arrays; not invoked by the MCP server.

### Required Permissions, Env Vars & Caveats
- **Prerequisites**: Node.js `^22.23.4 || >=24.0.0`.
- **Filesystem & Safety**: Mutating tools (`bla_harden`, `bla_defend`, `bla_protect`, `bla_encrypt_strings`, `bla_bind_scope`, `bla_init`) write to build directories and require `confirm_overwrite: true` before overwriting existing files; backups are stored under `BLA_STATE_DIR` (or per-user cache). Optional `llm_directives` and `sqlite_eval_trap` flags remain off by default.
