# Security & Quality Audit — MCP Server Bash SDK

- **Upstream**: `muthuishere/mcp-server-bash-sdk` (`.`)
- **Pinned Commit**: `059ec6ca45cd11f31cc0cd3a2fa233a0c8743341`
- **License**: `MIT`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `71` (`511,989` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `mcp-server-bash-sdk`

- **Pinned Commit**: `059ec6ca45cd11f31cc0cd3a2fa233a0c8743341`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `mcpserver_core.sh`, `mcpserver_http.sh`, `moviemcpserver.sh`, `assets/movieserver_config.json`, `assets/movieserver_tools.json`, `examples/fileserver.sh`, `examples/gitserver.sh`, `examples/weatherserver.sh`, `examples/README.md`, `README.md`

### Preflight Findings Disposition
- **High (`sensitive-credential-path`) at `examples/README.md:223` & `examples/fileserver.sh:6`**: Both lines reference `~/.ssh/id_rsa` strictly in explanatory security comments warning why path-traversal confinement (`resolve_within_root` via `pwd -P` and bounded symlink resolution) is enforced. Neither script reads `~/.ssh` or any host credentials.

### Functionality & Permissions
- Genuine runnable MCP server SDK and example servers (`moviemcpserver.sh`, `examples/gitserver.sh`, `examples/weatherserver.sh`, `examples/fileserver.sh`) supporting `stdio` and local `Streamable HTTP` (`--http`, loopback-only with `Origin` and header/body parity validation).
- **Dependencies & Env Vars**: Requires Bash `>=3.2` and `jq` (plus `socat` or `nc` for `--http`). Optional env vars: `MCP_LOG_STDERR`, `MCP_HTTP_PORT`, `MCP_HTTP_BIND`, `MCP_ALLOWED_ORIGINS`.
- **Caveats**: Targets MCP specification `2026-07-28` exclusively (stateless, no `initialize` handshake) and rejects older protocol revisions with `-32022`.
