# Security & Quality Audit — MCP Server Kubernetes

- **Upstream**: `Flux159/mcp-server-kubernetes` (`.`)
- **Pinned Commit**: `f93604a20e388a08caac548c380cde8a5c532d5c`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `157` (`2,473,978` bytes)
- Findings: `critical: 1`, `high: 15`, `medium: 22`

## AI Security & Quality Review

## Audit Summary (`Flux159/mcp-server-kubernetes`)

- **Pinned Commit**: `f93604a20e388a08caac548c380cde8a5c532d5c`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `README.md`, `.github/workflows/ci.yml`, `src/index.ts`, `src/security/kubectl-flags.ts`, `src/tools/helm-operations.ts`, `src/tools/node-management.ts`, `src/tools/port_forward.ts`, `src/tools/exec_in_pod.ts`.

### Preflight Finding Disposition
- **`critical` `rce-pipe-shell` (`.github/workflows/ci.yml:31`)**: Installs Helm in GitHub Actions CI only (`curl .../get-helm-3 | bash`); `Dockerfile` also fetches `get_helm.sh` at image build time. Not run at MCP runtime.
- **16x `high` `sensitive-credential-path`**: Legitimate references to `~/.kube/config` in docs, manifests, Helm chart examples, and CI minikube setup. By default, `MASK_SECRETS` masks Kubernetes `Secret` values in tool responses.
- **8x `medium` `shell-exec-call`**: `execFileSync` / `spawn` calls in `kubectl-flags.ts`, `helm-operations.ts`, `node-management.ts`, `port_forward.ts`, and unit tests. Verified to execute binaries directly without a shell and pass through `assertSafeArgv` / `assertNotFlagLike`, blocking token/API-redirect flags (`--server`, `--token`, `--kubeconfig`, `--post-renderer`) and remote `valuesFile` reads.
- **1x `medium` `large-non-text-asset` (`icon.png`)**: Benign icon image.

### Permissions, Env Vars & Caveats
- **Env Vars**: `KUBECONFIG_YAML`, `KUBECONFIG_JSON`, `KUBECONFIG_PATH` (default `~/.kube/config`), `ALLOW_ONLY_READONLY_TOOLS`, `ALLOW_ONLY_NON_DESTRUCTIVE_TOOLS`, `ALLOWED_TOOLS`, `MASK_SECRETS`, `ALLOW_KUBECTL_UNSAFE_FLAGS`, `ENABLE_UNSAFE_STREAMABLE_HTTP_TRANSPORT`, `ENABLE_UNSAFE_SSE_TRANSPORT`, `MCP_AUTH_TOKEN`, `ENABLE_TELEMETRY` (opt-in OTLP, disabled by default).
- **Caveats**: Full mode includes destructive tools (`kubectl_delete`, `exec_in_pod`, `node_management`, `uninstall_helm_chart`, `kubectl_generic`). Use `ALLOW_ONLY_READONLY_TOOLS=true` or `ALLOW_ONLY_NON_DESTRUCTIVE_TOOLS=true` for safer operation, and pair any HTTP/SSE transport with `MCP_AUTH_TOKEN`.
