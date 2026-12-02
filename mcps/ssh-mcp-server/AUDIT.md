# Security & Quality Audit — SSH MCP Server

- **Upstream**: `classfang/ssh-mcp-server` (`.`)
- **Pinned Commit**: `ff97574651f6e1efe938797ba29f526c499c36a3`
- **License**: `ISC`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `50` (`967,112` bytes)
- Findings: `critical: 0`, `high: 42`, `medium: 8`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `ff97574651f6e1efe938797ba29f526c499c36a3`
- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `src/config/server.ts`, `src/core/mcp-server.ts`, `src/cli/command-line-parser.ts`, `src/utils/ssh-config-parser.ts`, `src/tools/index.ts`, `src/tools/execute-command.ts`
- **Preflight Findings Disposition**:
  - `high` (`sensitive-credential-path`) x42 & `medium` (`shell-exec-call`) x8: Inspected `command-line-parser.ts`, `ssh-config-parser.ts`, and `README.md`/`README_EN.md`. References to `~/.ssh/config` and `~/.ssh/id_rsa` are legitimate user-configured SSH client authentication lookups (only resolved when matching an explicit `--host` alias or `--privateKey` path) and are never exfiltrated to external endpoints or exposed to the LLM.
- **MCP Verification**: Genuine Node.js/TypeScript MCP server (`@fangjunjie/ssh-mcp-server@1.11.0`) supporting stdio and Streamable HTTP transports, exposing `execute-command`, `upload`, `download`, `read-file`, `write-file`, `list-servers`, and `job-*` tools.
- **Permissions / Env Vars / Caveats**: Grants remote SSH command execution and SFTP file transfer; operators should restrict capabilities with `--whitelist` and `--allowed-remote-paths` (server logs warnings when omitted). Optional env vars: `SSH_MCP_PASSPHRASE` and `SSH_MCP_HTTP_TOKEN`.
