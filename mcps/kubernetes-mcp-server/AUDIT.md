# Security & Quality Audit — Kubernetes MCP Server

- **Upstream**: `containers/kubernetes-mcp-server` (`.`)
- **Pinned Commit**: `bbfe342cd2f9269ed740f3f5528b18bf3c3c5bde`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1240` (`9,416,942` bytes)
- Findings: `critical: 17`, `high: 7`, `medium: 2`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `bbfe342cd2f9269ed740f3f5528b18bf3c3c5bde`

### Inspected Files
- `go.mod`, `Makefile`, `server.json`, `manifest.json`, `README.md`
- `npm/kubernetes-mcp-server/bin/index.js`, `python/pyproject.toml`, `python/kubernetes_mcp_server/kubernetes_mcp_server.py`
- `pkg/version/version.go`, `pkg/mcp/tekton_test.go`, `pkg/mcplog/log_test.go`
- `evals/tasks/core/statefulset-lifecycle/verify.sh`, `evals/tasks/tekton/helpers/diagnosis-scenario.sh`
- `docs/getting-started-claude-code.md`, `docs/releases.md`

### Disposition of Preflight Findings
- `.gitignore`, `AGENTS.md`, `server.json`, `.github/workflows/mcpchecker.yaml`, `docs/*` (`sensitive-credential-path`): Standard references to `~/.kube/config` / `KUBECONFIG` and `.npmrc`.
- `Makefile:88` (`rce-pipe-shell`): Dev `golangci-lint` installer target; not part of the runtime binary.
- `evals/tasks/core/statefulset-lifecycle/verify.sh:18` (`prompt-injection-silent-exfil`): Shell comment documenting fail-closed test verification.
- `evals/tasks/tekton/helpers/diagnosis-scenario.sh:74` & `pkg/mcp/tekton_test.go:217,269,428` (`prompt-injection-override`): Eval and unit test fixtures marking untrusted workload strings (`untrusted_workload_data`) to test resilience against prompt injection.
- `pkg/mcplog/log_test.go:59-163` (`hardcoded-secret-token`): Unit tests with synthetic `// notsecret` strings verifying `Sanitize()` redacts AWS, GitHub, GitLab, GCP, OpenAI, Anthropic, JWT, SSH, and DB secrets from MCP log notifications.
- `npm/kubernetes-mcp-server/bin/index.js:3` (`shell-exec-call`): Thin Node launcher spawning the packaged native Go binary.

### Permissions, Environment Variables & Caveats
- Accesses Kubernetes/OpenShift clusters via `KUBECONFIG` (defaults to `~/.kube/config` or in-cluster config).
- Caveat 1: Default configuration permits mutating cluster CRUD, pod exec, Helm install/uninstall, and Tekton actions; set `read_only = true` in TOML config and bind a least-privilege ServiceAccount RBAC role for production.
- Caveat 2: Source manifests (`server.json`, `manifest.json`, `python/pyproject.toml`, `pkg/version/version.go`) contain placeholder `"0.0.0"` because release versions are injected from git tags at publish time; `README.md` uses `kubernetes-mcp-server@latest` (pin a published SemVer release tag in production).
