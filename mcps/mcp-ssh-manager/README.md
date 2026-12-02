# mcp-ssh-manager Setup

Requires Node.js >= 18 (`rsync` optional for `ssh_sync`, `sshpass` optional for password-based sync).

## Install & Configure
```bash
npm install -g mcp-ssh-manager@4.4.5
ssh-manager server add
```

Or run directly via `npx -y mcp-ssh-manager@4.4.5`.

## Environment Variables
- `SSH_CONFIG_PATH`: Path to a TOML server inventory file (defaults to `~/.codex/ssh-config.toml`).
- `SSH_ENV_PATH`: Path to a `.env` file defining `SSH_SERVER_<NAME>_HOST`, `_USER`, `_KEYPATH`, and optional `MODE=readonly|restricted`.

Enable per-server human approval via `ssh-manager control` before connecting production servers.
