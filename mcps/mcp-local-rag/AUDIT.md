# Security & Quality Audit — MCP Local RAG

- **Upstream**: `shinpr/mcp-local-rag` (`.`)
- **Pinned Commit**: `f17795f129a4e12b2c3ba0675ac676d6c573f425`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `216` (`2,324,654` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 13`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `f17795f129a4e12b2c3ba0675ac676d6c573f425`

### Inspected Files
- `package.json` (`mcp-local-rag`, v`0.23.4`), `server.json`, `README.md`
- `src/index.ts`, `src/server-main.ts`, `src/utils/sensitive-path.ts`, `src/rerank/index.ts`, `src/rerank/command.ts`

### Preflight Findings Disposition
- `npm-lifecycle-hook` (`package.json`): Benign `"prepare": "husky"` for contributor git hooks.
- `sensitive-credential-path` (`src/utils/sensitive-path.ts:61`, `src/__tests__/cli/options.test.ts:362-363`): Security safeguard explicitly rejecting `~/.ssh`, `~/.gnupg`, `/etc`, `/usr`, `/sys`, `/proc`, and `/var` as `BASE_DIR`/`BASE_DIRS`, plus unit tests verifying rejection.
- `shell-exec-call` (`src/rerank/index.ts:10`, test/vitest scripts): `spawn(executable, argv, { stdio: ['pipe', 'pipe', 'ignore'] })` runs without a shell only when an operator sets `RAG_RERANK_CMD`, using strict quoting/argument parsing (`src/rerank/command.ts`) and a bounded timeout. Other occurrences are in test/runner files.

### Required Permissions & Env Vars
- `BASE_DIR` or `BASE_DIRS`: Directory root(s) containing documents to index (acts as security boundary).
- Optional: `DB_PATH`, `CACHE_DIR`, `MODEL_NAME` (default `Xenova/all-MiniLM-L6-v2`), `HF_ENDPOINT`, `MAX_FILE_SIZE`, `RAG_MAX_DISTANCE`, `RAG_HYBRID_WEIGHT`, `RAG_RERANK_CMD`.

### Caveats
- First run downloads the embedding model (~90 MB) from Hugging Face (`HF_ENDPOINT`) unless pre-cached in `CACHE_DIR`.
- Requires Node.js 22.20+.
