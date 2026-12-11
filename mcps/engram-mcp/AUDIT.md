# Security & Quality Audit — Engram MCP Server

- **Upstream**: `Gentleman-Programming/engram` (`.`)
- **Pinned Commit**: `2b5772c73db00d5c6292fdbf69a76c48af7a9214` (`v3.7.2`)
- **License**: `MIT`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-11`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Core MCP & CLI source (`internal/mcp`, 61 files; `cmd/engram`, 149 files): `critical: 0`, `high: 0`, `medium: 0`, `info: 0`
- Full upstream repository (`1,207` files, `27,588,528` bytes): `critical: 14`, `high: 11`, `medium: 22` (all critical/high findings reside in `.github/ISSUE_TEMPLATE/*.yml`, `.github/scripts/comment_guard.py`, `CONTRIBUTING.md`/`SECURITY.md`, or branding images)

## AI Line-by-Line Inspection

### Inspected Files
- `go.mod`, `LICENSE`, `README.md`, `CHANGELOG.md`, `docs/INSTALLATION.md`, `docs/AGENT-SETUP.md`, `setup.sh`
- `cmd/engram/main.go`, `internal/mcp/mcp.go`
- `.github/ISSUE_TEMPLATE/*.yml`, `.github/scripts/comment_guard.py` (preflight triage)

### Preflight Findings Disposition
- **Critical (`rce-pipe-shell` / `rce-powershell-encoded` x14 in `.github/`)**: `.github/ISSUE_TEMPLATE/*.yml` warn contributors against pasting `irm … | iex` or `curl … | sh` scam snippets, and `.github/scripts/comment_guard.py` contains unit-test strings for Engram's GitHub comment spam-detection workflow. None exist in the Go runtime or MCP server.
- **High (`npm-lifecycle-hook` in `plugin/obsidian/package.json`)**: Defines `preinstall: npx lockfile-lint ...`, part of an optional Obsidian plugin, unused by the Go `engram mcp` binary.
- **High (`sensitive-credential-path` in `CONTRIBUTING.md`, `SECURITY.md`)**: Documents `.npmrc` supply-chain hardening policy.

### Permissions, Env Vars & Caveats
- Operates local-first over stdio (`engram mcp`) storing memories in `~/.engram/engram.db` (overridable via absolute `ENGRAM_DATA_DIR`).
- Enforces project-scoped write checks (`project_transition_conflict` guard) and warns against persisting absolute filesystem paths in shared memories.
- Optional cloud sync (`engram cloud ...`) is disabled by default and requires explicit user enrollment.
