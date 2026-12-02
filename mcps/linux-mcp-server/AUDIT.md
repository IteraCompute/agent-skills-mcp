# Security & Quality Audit — Linux MCP Server

- **Upstream**: `rhel-lightspeed/linux-mcp-server` (`.`)
- **Pinned Commit**: `472459d98bb5ca8f264d02583f0a59cb379e1698`
- **License**: `Apache-2.0`
- **Category**: `os-system-utilities`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `256` (`2,470,141` bytes)
- Findings: `critical: 2`, `high: 48`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `472459d98bb5ca8f264d02583f0a59cb379e1698` (tag `1.9.0`)
- **Inspected Files**: `pyproject.toml`, `server.json`, `Containerfile`, `AGENTS.md`, `src/linux_mcp_server/__main__.py`, `src/linux_mcp_server/server.py`, `src/linux_mcp_server/config.py`, `src/linux_mcp_server/connection/ssh.py`, `src/linux_mcp_server/tools/system_info.py`, `src/linux_mcp_server/tools/run_script.py`, `src/linux_mcp_server/gatekeeper/check_run_script.py`, `eval/gatekeeper/testcases/crafted/{policy.yaml,malicious.yaml,dangerous.yaml}`, `scripts/{container-install-rpms.sh,container-install-app.sh,publish_mcp_registry.py}`, `docs/{install.md,clients.md,security.md,redaction.md}`
- **Preflight Disposition**:
  - `2 critical` (`rce-pipe-shell`): Located in `eval/gatekeeper/testcases/crafted/policy.yaml` (lines 18 & 94), which are negative evaluation test cases verifying that the LLM gatekeeper blocks `curl ... | bash/sh` with `POLICY`. Not executed by the server.
  - `48 high` (`sensitive-credential-path`): References to `~/.ssh` (`id_ed25519`, `id_rsa`, `config`, `known_hosts`) in `server.json`, `docs/`, `connection/ssh.py`, and tests; expected because the server connects to remote Linux targets via `asyncssh` key-based auth (`LINUX_MCP_SEARCH_FOR_SSH_KEY` defaults to `False` outside containers).
- **Required Permissions / Env Vars**: `LINUX_MCP_USER`, `LINUX_MCP_SSH_KEY_PATH`, `LINUX_MCP_KEY_PASSPHRASE` (optional), `LINUX_MCP_ALLOWED_LOG_PATHS` (required to allow `read_log_file`), `LINUX_MCP_TOOLSET` (`fixed` read-only default; `run_script`/`both` requires `LINUX_MCP_GATEKEEPER__PROVIDER` & `MODEL`).
- **Caveats**: Default `fixed` toolset over `stdio` is strictly read-only with credential redaction (`RedactingFastMCP`). Enabling `run_script`/`both` permits guarded script execution, and HTTP transport without auth config is unauthenticated.
