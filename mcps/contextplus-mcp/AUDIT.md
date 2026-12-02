# Security & Quality Audit — Context+ MCP Server

- **Upstream**: `forloopcodes/contextplus` (`.`)
- **Pinned Commit**: `1b59b37f313047bd99d95e50ad8e5f0e2e38467f`
- **License**: `MIT`
- **Category**: `code-review-refactoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `99` (`1,272,261` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

## Security Audit: `contextplus-mcp` (`forloopcodes/contextplus`)
- **Pinned Commit**: `1b59b37f313047bd99d95e50ad8e5f0e2e38467f`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `src/index.ts`, `src/tools/static-analysis.ts`, `src/tools/propose-commit.ts`, `src/core/embeddings.ts`, `agent-instructions.md`, `README.md`
- **Preflight Findings Disposition**:
  - `shell-exec-call` (`src/tools/static-analysis.ts:4`): Uses `execFile` (no shell interpolation) against a fixed allowlist (`tsc`, `eslint`, `python -m py_compile`, `cargo check`, `go vet`) scoped to `rootDir`. Other hits are in unit tests (`test/main/*.test.mjs`).
- **Security Findings & Caveats**:
  - `src/index.ts:54,175-188` exposes the `contextplus://instructions` MCP resource by fetching unpinned remote Markdown from `https://contextplus.vercel.app/api/instructions` at read time (while startup server instructions load local `agent-instructions.md`). Operators should avoid reading that remote resource if strict prompt-source pinning is required.
  - Embedding calls use local Ollama by default (`OLLAMA_EMBED_MODEL`, `OLLAMA_CHAT_MODEL`), or send file headers/symbols to `OPENAI_BASE_URL` if `CONTEXTPLUS_EMBED_PROVIDER=openai` and `OPENAI_API_KEY` are configured.
  - `propose_commit` and `undo_change` write/restore workspace files under `rootDir` using shadow restore points.
