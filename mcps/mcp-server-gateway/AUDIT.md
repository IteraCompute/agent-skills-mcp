# Security & Quality Audit — MCP Server Gateway

- **Upstream**: `harish-gaggar/mcp-server-gateway` (`.`)
- **Pinned Commit**: `f9698059ef79a4e06681b16e7430e175d7f39792`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `250` (`1,407,439` bytes)
- Findings: `critical: 7`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `f9698059ef79a4e06681b16e7430e175d7f39792`
- **Verdict**: `PASS`
- **Inspected Files**: `README.md`, `mcp-gateway/README.md`, `mcp-gateway/package.json`, `mcp-gateway/docker-compose.yml`, `mcp-gateway/.env.example`, `mcp-gateway/tools/mcp-remote-runner/package.json`, `agent-safety-kit/examples/04_drop_into_any_agent.py`, `artifactory/.circleci/config.yml`, `artifactory/.github/workflows/build-and-deploy.yml`
- **Preflight Findings Disposition**:
  - 5x `critical` `hardcoded-secret-token` (`agent-safety-kit/examples/04_drop_into_any_agent.py`, `agent-safety-kit/tests/test_input_guard.py`): Synthetic AWS/OpenAI/GitHub placeholder tokens (`AKIAIOSFODNN7EXAMPLE`, `sk-proj-...`, `ghp_...`) used strictly to test the repository's PII/secret detection guard.
  - 2x `critical` `rce-pipe-shell` (`artifactory/.circleci/config.yml`, `artifactory/.github/workflows/build-and-deploy.yml`): FluxCD CLI installation steps inside CI deployment templates for the sample `artifactory` service, not executed by the MCP gateway runtime.
- **Permissions & Env Vars**: Runs as a local Docker Compose HTTP gateway (`mcp-gateway` v`2.1.6` + Redis + Artifactory/GitHub/Drive MCP servers). Requires `TOKEN_ENCRYPTION_KEY`, plus optional OAuth client credentials (`GITHUB_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_ID`) and `ARTIFACTORY_BASE_URL` / `ARTIFACTORY_ACCESS_TOKEN`.
- **Caveats**: Not published as a standalone npm/PyPI server; requires running the Docker Compose stack locally and bridging STDIO clients with `mcp-remote` (`0.1.38`) or connecting over Streamable HTTP.
