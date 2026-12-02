# Security & Quality Audit — Vibe Check MCP Server

- **Upstream**: `PV-Bhat/vibe-check-mcp-server` (`.`)
- **Pinned Commit**: `ed8452f2d626011526b0c62f7be7d0a6f67794c1`
- **License**: `MIT`
- **Category**: `critical-thinking-verification`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `121` (`3,165,445` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 10`

## AI Security & Quality Review

## Security & Quality Audit — `vibe-check-mcp-server`

- **Pinned Commit**: `ed8452f2d626011526b0c62f7be7d0a6f67794c1`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `server.json`, `smithery.yaml`, `Dockerfile`, `src/index.ts`, `src/cli/index.ts`, `src/tools/vibeCheck.ts`, `src/tools/vibeLearn.ts`, `src/tools/constitution.ts`, `src/utils/llm.ts`, `src/utils/storage.ts`, `scripts/security-check.cjs`, `README.md`

### Preflight Findings Disposition
- **High (`npm-lifecycle-hook` in `package.json`)**: `"prepare": "npm run build"` runs standard `tsc` and `chmodSync` on `build/index.js` and `build/cli/index.js`.
- **High (`sensitive-credential-path` in `.gitignore:40`)**: Standard `.npmrc` ignore entry.
- **Medium (`shell-exec-call`)**: Occurrences in `test-client.ts`, `test.js`, `tests/cli-version.test.ts`, `tests/startup.test.ts` are test harnesses; `scripts/security-check.cjs` runs `npm audit --omit=dev --json` and scans `src/` for `eval`/`child_process`.

### Functionality & Permissions
- Genuine MCP server (`@pv-bhat/vibe-check-mcp@2.9.0`) exposing `vibe_check`, `vibe_learn`, `update_constitution`, `reset_constitution`, and `check_constitution` over `stdio` and Streamable HTTP.
- **Required Env Vars**: At least one LLM key (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, or `ANTHROPIC_API_KEY`; falls back to static reflection questions if omitted). Optional: `DEFAULT_LLM_PROVIDER`, `DEFAULT_MODEL`, `USE_LEARNING_HISTORY`.
- **Caveats**: Upstream README states the project is in maintenance mode (security/bug patches only; v2.9.0 remains functional). `vibe_learn` writes local logs to `~/.vibe-check/vibe-log.json`.
