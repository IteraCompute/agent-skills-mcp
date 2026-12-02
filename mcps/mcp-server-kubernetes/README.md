# MCP Server Kubernetes Setup (`mcp-server-kubernetes@4.2.3`)

1. Ensure `kubectl` (and optionally `helm` v3) is installed and on `PATH`, with a valid kubeconfig.
2. Run via `npx -y mcp-server-kubernetes@4.2.3` (Node.js 18+).
3. Recommended safety environment variables:
   - `KUBECONFIG_PATH` (or `KUBECONFIG_YAML` / `KUBECONFIG_JSON`; defaults to `~/.kube/config`)
   - `ALLOW_ONLY_READONLY_TOOLS=true` (strictly read-only: 8 inspection tools) or `ALLOW_ONLY_NON_DESTRUCTIVE_TOOLS=true` (excludes delete, `exec_in_pod`, `node_management`, Helm uninstall)
   - `ALLOWED_TOOLS`: optional comma-separated allowlist
   - `ENABLE_TELEMETRY=false` (OpenTelemetry tracing is opt-in and disabled by default)
