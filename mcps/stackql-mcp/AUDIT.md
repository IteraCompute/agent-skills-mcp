# Security & Quality Audit — StackQL MCP Server

- **Upstream**: `stackql/stackql` (`.`)
- **Pinned Commit**: `1b0bbd8de656ecc481455a8c54e72c1afaf65f6e`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1633` (`143,900,643` bytes)
- Findings: `critical: 27`, `high: 9`, `medium: 14`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `1b0bbd8de656ecc481455a8c54e72c1afaf65f6e`
- **Inspected Files**: `README.md`, `go.mod`, `Dockerfile`, `packaging/claude-plugin/README.md`, `packaging/claude-plugin/server/platforms.json`, `packaging/claude-plugin/server/bin/stackql-mcp.js`, `packaging/mcpb/npm/package.json`, `packaging/mcpb/pypi/pyproject.toml`, `cicd/mcp-wringer/mcp-server.mjs`, `docs/examples/scripts/powershell/setup-win-vm.ps1`
- **Preflight Findings Disposition**:
  - `critical` (`hardcoded-secret-token`) in `.vscode/launch.json` and `.vscode/mcp.json`: Dummy local test fixture paths (`functional-test-dummy-sa-key.json`) and local dev Postgres DSN (`postgres://stackql:stackql@127.0.0.1:8432`), not production secrets.
  - `critical` (`rce-pipe-shell`) in `get-app/`: Source, tests, and docs for StackQL's `get-stackql.io` web installer, not executed by the MCP server.
  - `high` (`powershell-iex`) in `docs/examples/scripts/powershell/setup-win-vm.ps1`: Legacy Windows dev scratchpad for Chocolatey, unrelated to MCP runtime.
  - `high` (`sensitive-credential-path`) in `packaging/mcpb/.gitignore`: Simply ignores `.pypirc`.
  - `medium` (`shell-exec-call`) in `packaging/claude-plugin/server/bin/stackql-mcp.js` and `cicd/mcp-wringer/mcp-server.mjs`: Uses `spawn` without a shell and passes controlled argument arrays.
- **MCP Verification**: Genuine official StackQL MCP server (`@stackql/mcp-server@1.0.888` / `stackql-mcp-server==1.0.888`) starting `stackql mcp --mcp.server.type=stdio` in `safe` mode by default.
- **Permissions / Env Vars / Caveats**: On first launch, the npm/PyPI wrapper downloads the platform `.mcpb` bundle from `releases.stackql.io` and verifies its SHA-256 against `platforms.json` before extracting to `~/.stackql/mcp-server-bin/`. Cloud/SaaS provider credentials are supplied via standard env vars (e.g., `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`) or `~/.stackql/.env`.
