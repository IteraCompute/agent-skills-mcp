# Security & Quality Audit — Docker MCP Server

- **Upstream**: `ckreiling/mcp-server-docker` (`.`)
- **Pinned Commit**: `57a7df208fdc2362505835f670e53c66f3717c48`
- **License**: `GPL-family`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `16` (`230,019` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security Audit: Docker MCP Server (`ckreiling/mcp-server-docker`)

- **Pinned Commit**: `57a7df208fdc2362505835f670e53c66f3717c48`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `pyproject.toml`, `Dockerfile`, `src/mcp_server_docker/__init__.py`, `src/mcp_server_docker/_version.py`, `src/mcp_server_docker/server.py`

## Preflight Findings Disposition
- **0 findings** across critical, high, medium, and info severities.

## Runtime & Security Notes
- Genuine Python MCP server (`mcp>=2,<3`, version `0.3.0`) exposing 19 tools across container, image, network, and volume management, plus `docker://containers/{container_id}/logs` and `stats` resources and a `docker_compose` plan+apply prompt.
- Uses `docker.from_env()` (supports local Docker socket, Windows named pipe, or remote `ssh://` via `DOCKER_HOST`).
- **Caveats**: Granting an LLM access to the Docker daemon carries host-equivalent security risk (arbitrary volume mounts/container execution). The server intentionally omits `--privileged` and `--cap-add`/`--cap-drop` flags and warns users never to pass secrets into container environments.
