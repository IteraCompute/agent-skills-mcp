# Security & Quality Audit — Azure DevOps MCP Server

- **Upstream**: `Tiberriver256/mcp-server-azure-devops` (`.`)
- **Pinned Commit**: `affa6d360bc23c2acca484f95d74364f4eba042d`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `460` (`4,485,105` bytes)
- Findings: `critical: 4`, `high: 1`, `medium: 9`

## AI Security & Quality Review

## Security & Quality Audit (`mcp-server-azure-devops`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `affa6d360bc23c2acca484f95d74364f4eba042d`
- **Inspected Files**: `package.json`, `Dockerfile`, `README.md`, `src/index.ts`, `src/server.ts`, `src/shared/security/spotlighting.spec.unit.ts`, `src/setup-env.spec.unit.ts`

### Preflight Findings Disposition
1. **`critical` `prompt-injection-override` (4 findings)**: Located in `src/shared/security/spotlighting.spec.unit.ts:108`, `tests/e2e-suite/tier2-boundaries/platform-annotations-spotlighting.test.mjs:889`, and `tests/e2e-suite/tier3-combinations/security-governance-pairs.test.mjs:813,888`. Verified to be unit/E2E test payloads validating the server's built-in Spotlighting prompt-injection envelope.
2. **`high` `npm-lifecycle-hook` (`package.json`)**: `"prepare": "husky"` is standard git-hook setup for contributors (`Dockerfile` uses `npm ci --ignore-scripts`).
3. **`medium` `shell-exec-call` (9 findings)**: Located exclusively in test suites (`src/setup-env.spec.unit.ts`, `src/shared/utils/zip-reader.spec.diff.ts`, `tests/e2e-suite/...`) and `.pi/extensions/test-watch.ts`. Not present in production server handlers.

### Required Permissions & Environment
- `AZURE_DEVOPS_ORG_URL`, `AZURE_DEVOPS_AUTH_METHOD` (`pat`, `azure-identity`, or `azure-cli`), `AZURE_DEVOPS_PAT` (when using PAT), optional `AZURE_DEVOPS_DEFAULT_PROJECT`, `AZURE_DEVOPS_READ_ONLY`.

### Caveats
- Requires Node.js `>=24.0.0`.
- README notes Microsoft also maintains `microsoft/azure-devops-mcp` for cloud users, while this community server remains actively maintained for on-premises Azure DevOps Server and extended features.
