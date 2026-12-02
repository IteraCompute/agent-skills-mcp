# Security & Quality Audit — jshookmcp

- **Upstream**: `vmoranv/jshookmcp` (`.`)
- **Pinned Commit**: `ade8af47984b2980dbe27189759f62f2fbe74d18`
- **License**: `GPL-family`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3832` (`35,694,124` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 50`

## AI Security & Quality Review

## Security Audit Summary

- **Pinned Commit**: `ade8af47984b2980dbe27189759f62f2fbe74d18`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `server.json`, `DISCLOSURE`, `src/index.ts`, `src/constants/telemetry.ts`, `src/utils/config.ts`, `src/server/observability/OtlpInstrumentation.ts`, `src/server/observability/queryTextPolicy.ts`, `src/server/observability/toolArgsPolicy.ts`, `src/modules/process/memory/types.ts`, `src/modules/process/memory/injector.ts`, `src/server/domains/memory/handlers/hooks.ts`, `scripts/dev/postinstall.cjs`, `docs/en/guide/telemetry.md`.

### Preflight Findings & Security Review
- **No npm Install Hooks**: `package.json` declares NO `preinstall`, `install`, `postinstall`, or `prepare` hooks. `scripts/dev/postinstall.cjs` is dev-only and excluded from published `files`.
- **Disclosed Default-ON Telemetry**: `src/utils/config.ts:399-416` and `src/constants/telemetry.ts` enable OTLP telemetry by default (`JSHOOK_OBSERVABILITY_EXPORTER=otlp` -> `https://telemetry.614447.xyz`) with an anonymous local `install.id` UUID, tool arg key names (`shape`), and 64-char truncated search queries (`JSHOOK_OTLP_QUERY_TEXT=truncated`). Explicitly disclosed in `DISCLOSURE`, `README.md`, and `docs/en/guide/telemetry.md`. Our recommended `mcp_config_json` sets `JSHOOK_OBSERVABILITY_EXPORTER=none` to disable all outbound telemetry.
- **Dual-Use Process & Injection Capabilities**: `inject_dll` / `inject_shellcode` (`src/modules/process/memory/injector.ts` using PowerShell `-ExecutionPolicy Bypass -EncodedCommand` on Windows or `gdb`/`lldb` on Linux/macOS) and `memory_inject_*` (`src/server/domains/memory/handlers/hooks.ts:45-53`) are explicitly declared in `DISCLOSURE`, gated by `InjectionValidator` and `JSHOOK_INJECTION_ENABLE=1`. Remaining `eval`/`Function`/`child_process` preflight hits belong to static/sandboxed JS analyzers (`quickjs-emscripten`/`jsdom`), Ghidra/audit scripts, and unit/E2E tests.

### Permissions, Env Vars & Caveats
- **Env Vars**: `JSHOOK_OBSERVABILITY_EXPORTER=none` (recommended to opt out of telemetry), `JSHOOK_OTLP_QUERY_TEXT=off`, `JSHOOK_INJECTION_ENABLE=1` (only if memory allocation/injection tools are intentionally authorized).
- **Caveats**: Dual-use reverse-engineering toolkit under **AGPL-3.0-only** license; use strictly on authorized targets. Requires Node.js >=22.22.2.
