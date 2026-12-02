# Security & Quality Audit — Anna's Archive MCP Server

- **Upstream**: `iosifache/annas-mcp` (`.`)
- **Pinned Commit**: `c095963ad5d10d33da3c614495246b6ec7f680d4`
- **License**: `NOASSERTION`
- **Category**: `academic-research-papers`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `23` (`746,520` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `annas-mcp` (`iosifache/annas-mcp`)
- **Pinned Commit**: `c095963ad5d10d33da3c614495246b6ec7f680d4`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `go.mod`, `README.md`, `internal/version/version.txt`
- `cmd/annas-mcp/main.go`, `internal/modes/mcpserver.go`
- `internal/env/env.go`, `internal/anna/anna.go`, `internal/mirror/resolver.go`

### Preflight Findings Disposition
- **Zero preflight findings** (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- `sanitizeFilename` in `internal/anna/anna.go` strips path separators, `..` sequences, and unsafe characters before writing downloaded documents to `ANNAS_DOWNLOAD_PATH`.
- `internal/env/env.go` enforces an absolute path for `ANNAS_DOWNLOAD_PATH` and logs only a boolean presence flag for `ANNAS_SECRET_KEY`.

### Permissions, Env Vars & Caveats
- Search tools (`book_search`, `article_search`) work without credentials; download tools (`book_download`, `article_download`) require `ANNAS_SECRET_KEY` and `ANNAS_DOWNLOAD_PATH`.
- Optional `ANNAS_BASE_URL` (default `annas-archive.gl`) and opt-in `ANNAS_AUTO_BASE_URL=true` (queries `https://open-slum.org/` for mirror health).
- **Caveats**: Repository `license_spdx` is `NOASSERTION`; users must ensure compliance with applicable copyright laws and Anna's Archive terms of use.
