# Security & Quality Audit — Hugging Face MCP Server

- **Upstream**: `huggingface/hf-mcp-server` (`.`)
- **Pinned Commit**: `a8e6cb6a1e772c5357307cc1507065ca0331416b`
- **License**: `MIT`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `521` (`5,257,477` bytes)
- Findings: `critical: 2`, `high: 2`, `medium: 5`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `a8e6cb6a1e772c5357307cc1507065ca0331416b`
- **Inspected Files**: `package.json`, `Dockerfile`, `README.md`, `start-test-server.sh`, `packages/mcp/package.json`, `packages/app/package.json`, `packages/app/src/server/stdio.ts`, `packages/app/src/web/components/SettingsCopyPage.tsx`, `packages/mcp/src/ptc/core/refs.test.ts`, `packages/mcp/src/ptc/tools/spaces.test.ts`
- **Preflight Disposition**:
  - `2 critical` (`rce-pipe-shell`): `start-test-server.sh:30` is an `echo` hint printed when `hf` CLI is missing; `packages/app/src/web/components/SettingsCopyPage.tsx:625` is a UI copyable setup snippet for the `fx` client. Neither is executed by the MCP server.
  - `2 high` (`raw-public-ip-url`): `refs.test.ts:62` and `spaces.test.ts:457` assert that SSRF targets (`169.254.169.254`) are explicitly rejected.
  - `5 medium` (`shell-exec-call`): `node:child_process` usage confined to cluster E2E tests and developer diagnostic/load scripts (`scripts/diagnose-oauth.mjs`, `scripts/sandbox-e2e-utils.mjs`, `scripts/load/run-cluster-load.mjs`).
- **Required Permissions / Env Vars**: `DEFAULT_HF_TOKEN` or `HF_TOKEN` (optional for anonymous read-only Hub queries; required for private repos, repo creation, Spaces, and Jobs).
- **Caveats**: Supports both STDIO (`npx @llmindset/hf-mcp-server@0.5.3`) and stateless Streamable HTTP (`streamableHttpJson` on port 3000) or the hosted `https://huggingface.co/mcp` endpoint.
