# Security & Quality Audit — Gemini MCP Tool

- **Upstream**: `jamubc/gemini-mcp-tool` (`.`)
- **Pinned Commit**: `588e73dfff07c29f5eeec988e886b46cc8cd6330`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `99` (`1,697,782` bytes)
- Findings: `critical: 2`, `high: 2`, `medium: 15`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `588e73dfff07c29f5eeec988e886b46cc8cd6330`

### Inspected Files
- `package.json`, `README.md`, `src/index.ts`, `src/constants.ts`, `src/tools/index.ts`
- `src/utils/commandExecutor.ts`, `src/utils/geminiExecutor.ts`, `src/backends/agyCapabilities.ts`, `src/backends/agyOutput.ts`
- `test/unit/utils/geminiExecutor.test.ts`

### Disposition of Preflight Findings
- `README.md:37` & `src/constants.ts:116` (`rce-pipe-shell`): `AGY_INSTALL_CMD` (`curl -fsSL https://antigravity.google/cli/install.sh | bash`) is only formatted into `buildEnoentErrorMessage()` user guidance when `agy` is missing; it is never executed.
- `src/utils/commandExecutor.ts`, `src/backends/agyCapabilities.ts`, `src/backends/agyOutput.ts`, `scripts/*`, `test/e2e/harness.ts` (`shell-exec-call`): `resolveCommandForExecution()` restricts resolution to `gemini` and `agy`; `executeCommand()` quotes arguments on Windows (`quoteForCmd`) and passes prompts via `stdin` to prevent command injection. `agyOutput.ts` uses `script(1)` with `shSingleQuote()` only when opt-in `AGY_MCP_PTY=1` is set.
- `src/utils/geminiExecutor.ts:27` & `test/unit/utils/geminiExecutor.test.ts:24` (`sensitive-credential-path`): JSDoc and unit test for `assertSafeFileReferences()`, which explicitly blocks `@~/.ssh/id_rsa`, `@/etc/passwd`, traversal, and symlinks escaping `process.cwd()` (mitigating CVE-2026-0755).

### Permissions, Environment Variables & Caveats
- Requires an authenticated local `agy` (Antigravity CLI, default backend since `2026-06-18`) or `gemini` CLI (`GEMINI_MCP_BACKEND=gemini`).
- Env vars: `GEMINI_MCP_BACKEND` (`agy`|`gemini`), `AGY_CLI_PATH`, `GEMINI_CLI_PATH`, `GEMINI_MCP_TIMEOUT`, `AGY_PRINT_TIMEOUT`, `AGY_MCP_PTY`.
- Caveat: As documented in `README.md`, the `agy` backend print mode is unsandboxed and ignores model/sandbox overrides.
