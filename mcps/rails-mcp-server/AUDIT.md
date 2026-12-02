# Security & Quality Audit — Rails MCP Server

- **Upstream**: `maquina-app/rails-mcp-server` (`.`)
- **Pinned Commit**: `f28bbfb1faf6c68129abac88310cb3d0d2d54aca`
- **License**: `MIT`
- **Category**: `backend-api-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `83` (`337,238` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `f28bbfb1faf6c68129abac88310cb3d0d2d54aca`
- **Verdict**: `PASS`
- **Inspected Files**: `rails-mcp-server.gemspec`, `lib/rails-mcp-server/version.rb`, `exe/rails-mcp-server`, `lib/rails-mcp-server/utilities/path_validator.rb`, `README.md`
- **Preflight Findings Disposition**:
  - `sensitive-credential-path` (`lib/rails-mcp-server/utilities/path_validator.rb:24`, `/\.netrc$/i`): **False positive**. This regex is defined inside `SENSITIVE_PATTERNS`, an allow/block filter (`sensitive_path?` / `validate_path`) that explicitly prevents the MCP server from listing or reading `.env`, `.key`, `.pem`, `.ssh/`, `.netrc`, `.pgpass`, and Rails credential files.
- **Permissions & Env Vars**: Requires Ruby `>= 3.3.0`. Reads local Rails project directories configured in `projects.yml` (`~/.config/rails-mcp` or `%APPDATA%\rails-mcp`) or via `RAILS_MCP_PROJECT_PATH` / `--single-project`. Runs `bin/rails` inside configured projects for route/schema/model introspection. No network calls required in STDIO mode.
