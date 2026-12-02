# Security & Quality Audit — ProxmoxMCP-Plus

- **Upstream**: `im-xiangda-li/ProxmoxMCP-Plus` (`.`)
- **Pinned Commit**: `fdf512a00e2835fe81f2019a5ffd36608a846a19`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `282` (`6,997,352` bytes)
- Findings: `critical: 0`, `high: 13`, `medium: 3`

## AI Security & Quality Review

### Audit Summary (`proxmoxmcp-plus`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `fdf512a00e2835fe81f2019a5ffd36608a846a19`
- **Upstream**: `im-xiangda-li/ProxmoxMCP-Plus` (`proxmox-mcp-plus` v0.7.5, MIT license)

#### Inspected Files
- `pyproject.toml`, `server.json`, `smithery.yaml`, `Dockerfile`, `main.py`
- `README.md`, `docs/container-command-execution.md`, `docs/node-command-execution.md`
- `proxmox-config/config.example.json`, `tests/test_server.py`, `tests/test_tool_filtering.py`, `tests/scripts/run_real_e2e.py`

#### Preflight Findings Disposition
- **High (`sensitive-credential-path`, 13 findings)**: References to `~/.ssh/proxmox_key`, `~/.ssh/proxmox_operator`, `~/.ssh/known_hosts`, and `~/.ssh/config` appear only in setup documentation, `config.example.json`, and an E2E connectivity hint helper (`run_real_e2e.py`). No hidden credential harvesting exists.
- **Medium (`large-non-text-asset`, `bulk-env-access`, 3 findings)**: Demo GIF (`docs/assets/proxmoxmcp-demo.gif`) and `env = dict(os.environ)` inside pytest subprocess test harnesses (`test_server.py`, `test_tool_filtering.py`).

#### Permissions, Environment & Caveats
- Requires `PROXMOX_HOST`, `PROXMOX_USER`, `PROXMOX_TOKEN_NAME`, `PROXMOX_TOKEN_VALUE` (or `PROXMOX_MCP_CONFIG`).
- Optional container/node SSH command execution (`execute_container_command`, `execute_node_command`) is guarded by `command_policy` (`deny_all` by default) and `allow_node_commands: false` by default; scope Proxmox API tokens and SSH keys minimally if enabled.
