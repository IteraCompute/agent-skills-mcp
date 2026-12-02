# Security & Quality Audit — DB MCP Server

- **Upstream**: `FreePeak/db-mcp-server` (`.`)
- **Pinned Commit**: `0e0e16ba64691ce0dfd923c23c1681b08ac8f810`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `328` (`2,348,542` bytes)
- Findings: `critical: 2`, `high: 2`, `medium: 2`

## AI Security & Quality Review

## Security Audit: db-mcp-server

- **Pinned Commit**: `0e0e16ba64691ce0dfd923c23c1681b08ac8f810`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `bin/install.js`, `bin/run.js`, `Makefile`, `Dockerfile`, `test.Dockerfile`, `docker-wrapper.sh`, `repomix-output.txt`, `cmd/server/main.go`, `cmd/server/update.go`, `internal/selfupdate/selfupdate.go`, `README.md`

### Preflight Findings Disposition
- `package.json` (`npm-lifecycle-hook`, high): `postinstall` runs `node bin/install.js`, which downloads the platform binary from GitHub Releases pinned to `v1.15.2` and strictly verifies its SHA-256 digest against `SHA256SUMS` before replacing the file. Accepted with note; users preferring no `postinstall` hook can build directly from Go source (`make build`) or run via Docker.
- `Makefile:195` (`sensitive-credential-path`, high): writes `$NPM_TOKEN` to `.npmrc` only inside the maintainer `npm-publish` target; not executed by end users.
- `repomix-output.txt:789` (`rce-pipe-shell`, critical): static repomix snapshot of `.github/workflows/*.yml` installing `golangci-lint` in CI.
- `test.Dockerfile:7` (`rce-pipe-shell`, critical): test container setup script (`curl | bash` for NodeSource/uv); the production `Dockerfile` builds cleanly from `golang:1.26-alpine` and runs as unprivileged user `app`.
- `bin/run.js` (`shell-exec-call`, medium): uses `spawnSync` directly against the installed binary without `shell: true`.

### Permissions, Env Vars & Caveats
- Requires database credentials configured via `config.json` (recommended via `password_env`) or `DB_CONFIG`.
- Streamable HTTP mode requires `DB_MCP_API_KEY`, `DB_MCP_API_KEY_FILE`, `DB_MCP_AGENT_KEYS_FILE`, or `DB_MCP_OIDC_ISSUER`.
- Caveat: `read_only` mode is best-effort defense in depth; always connect using least-privilege database accounts.
