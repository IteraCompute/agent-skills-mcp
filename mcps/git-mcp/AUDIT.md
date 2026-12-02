# Security & Quality Audit — Git MCP Server

- **Upstream**: `modelcontextprotocol/servers` (`src/git`)
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `37` (`814,544` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64` (`modelcontextprotocol/servers`, `src/git`)
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `src/mcp_server_git/__init__.py`, `src/mcp_server_git/server.py`
- **Preflight Disposition**: No critical, high, medium, or info findings reported (`0/0/0/0`).
- **Security Controls & Architecture**:
  - `harden_repo()` neutralizes untrusted `.git/config` execution vectors (`core.fsmonitor`, `core.hooksPath`, `diff.external`, `filter.*`, `merge.*`, `gpgSign`, `GIT_NO_LAZY_FETCH=1`, `GIT_LFS_SKIP_SMUDGE=1`) and re-validates repository boundaries after tree-writing commands (`git_checkout`, `git_merge`).
  - Includes flag-injection guards (rejecting leading `-` refs/targets) and path-traversal checks on `git_add`.
  - Redacts credentials embedded in `git_remote` URLs (`<redacted>`).
- **Permissions, Env Vars & Caveats**:
  - Without `--repository` (`-r`), the server can access any Git repository reachable by the process; always pass `--repository` when working with untrusted prompts.
  - Requires Git >= 2.31 (>= 2.33 for checked-out submodules).
  - Optional commit identity env vars: `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME`, `GIT_COMMITTER_EMAIL`.
