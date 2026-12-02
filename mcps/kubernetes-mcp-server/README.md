# Kubernetes MCP Server Setup

Run the native Go Kubernetes & OpenShift MCP server via `npx` (or `uvx kubernetes-mcp-server` / native release binary):

```json
{
  "mcpServers": {
    "kubernetes": {
      "command": "npx",
      "args": ["-y", "kubernetes-mcp-server@latest"],
      "env": {
        "KUBECONFIG": "/path/to/.kube/config"
      }
    }
  }
}
```

## Security Best Practices
- Source files carry a `0.0.0` build placeholder; replace `@latest` with a pinned release tag from [GitHub Releases](https://github.com/containers/kubernetes-mcp-server/releases) for production.
- Use `--config /path/to/config.toml` with `read_only = true` and `[[denied_resources]]` for `Secret` objects, and restrict cluster access via a dedicated Kubernetes ServiceAccount RBAC role.
