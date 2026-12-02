# Security & Quality Audit — MCP Git Ingest

- **Upstream**: `adhikasp/mcp-git-ingest` (`.`)
- **Pinned Commit**: `f57343ff29f7166ac296887d56aa8f837a54025e`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `9` (`20,198` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `f57343ff29f7166ac296887d56aa8f837a54025e`
- **Inspected Files**: `pyproject.toml`, `README.md`, `Dockerfile`, `smithery.yaml`, `src/mcp_git_ingest/main.py`, `src/mcp_git_ingest/__init__.py`, `tests/test_security.py`.
- **Preflight Findings Disposition**:
  - `HIGH sensitive-credential-path` (`README.md:28`): **False positive**. The line documents the v0.1.1 security fix where `resolve_repo_file` rejects symlink escapes such as `README.md -> ~/.ssh/id_ed25519`. Verified in `src/mcp_git_ingest/main.py` and `tests/test_security.py`.
- **Required Permissions & Env Vars**:
  - Network access to clone Git repositories (`https://`, `ssh://`, `git://`, or scp-style).
  - Optional env vars: `MCP_GIT_INGEST_ALLOWED_HOSTS` (comma-separated host allowlist, e.g. `github.com,gitlab.com`), `MCP_GIT_INGEST_MAX_FILE_BYTES` (default `524288`).
- **Caveats**:
  1. In `src/mcp_git_ingest/main.py`, `git_read_important_files` calls `validate_repo_url(repo_url)` before cloning, **but `git_directory_structure` calls `clone_repo(repo_url)` directly without invoking `validate_repo_url`**, so callers should only pass trusted remote Git URLs to `git_directory_structure`.
  2. `clone_repo` caches clones in a deterministic temp directory without pulling updates or deleting on success.
  3. `README.md` refers to `github_directory_structure` / `github_read_important_files`, whereas the registered MCP tool names are `git_directory_structure` / `git_read_important_files`. `Dockerfile` targets `python:3.8-slim` despite `requires-python = ">=3.10"` in `pyproject.toml`.
