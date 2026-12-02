# SSH MCP Server Setup

`@fangjunjie/ssh-mcp-server` (v1.11.0) bridges AI assistants to remote servers over SSH and SFTP while keeping SSH credentials local.

## Configuration (`npx` Pinned Version)

```json
{
  "mcpServers": {
    "ssh-mcp-server": {
      "command": "npx",
      "args": [
        "-y",
        "@fangjunjie/ssh-mcp-server@1.11.0",
        "--host", "YOUR_SSH_HOST",
        "--port", "22",
        "--username", "YOUR_SSH_USERNAME",
        "--privateKey", "~/.ssh/id_rsa",
        "--whitelist", "^ls,^cat,^df,^uptime",
        "--allowed-remote-paths", "/var/log,/srv/app"
      ],
      "env": {
        "SSH_MCP_PASSPHRASE": "YOUR_KEY_PASSPHRASE"
      }
    }
  }
}
```

## Security Recommendations
- Always configure `--whitelist` (or `--blacklist`) and `--allowed-remote-paths` to restrict remote command execution and SFTP access.
- You can pass `--host myalias` to reuse existing `~/.ssh/config` host definitions, or `--http-token` / `SSH_MCP_HTTP_TOKEN` when enabling `--mcp-transport http`.
