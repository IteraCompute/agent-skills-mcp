# Security & Quality Audit — Plane MCP Server

- **Upstream**: `makeplane/plane-mcp-server` (`.`)
- **Pinned Commit**: `78abc8e8e40e7db850513ce2fd9713d0726db2d2`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `116` (`1,005,982` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 0`

## AI Security & Quality Review

## Security Audit: plane-mcp-server (`PASS`)

- **Pinned Commit:** `78abc8e8e40e7db850513ce2fd9713d0726db2d2`
- **Verdict:** `PASS`
- **Inspected Files:** `pyproject.toml`, `Dockerfile`, `README.md`, `plane_mcp/__main__.py`, `plane_mcp/server.py`, `plane_mcp/attachments.py`, `plane_mcp/aws_secrets.py`, `tests/test_aws_secrets.py`, `tests/tools/test_attachments.py`.
- **Preflight Findings Disposition:**
  - `[HIGH] raw-public-ip-url` at `tests/tools/test_attachments.py:141,291,516` (`169.254.169.254`): False positive. Unit tests verifying that `plane_mcp/attachments.py` rejects cloud metadata, private, 6to4, NAT64, and redirect SSRF targets.
  - `[HIGH] raw-public-ip-url` at `tests/test_aws_secrets.py:384` (`169.254.170.23`): False positive. Unit test setting `AWS_CONTAINER_CREDENTIALS_FULL_URI` to validate ECS Pod Identity detection.
- **Required Permissions & Env Vars:** Stdio mode requires `PLANE_API_KEY` and `PLANE_WORKSPACE_SLUG` (plus optional `PLANE_BASE_URL` for self-hosted Plane).
- **Caveats:** As documented in `README.md`, when `HTTP_PROXY`/`HTTPS_PROXY` is set, attachment URL fetching delegates DNS resolution and SSRF filtering to the configured proxy.
