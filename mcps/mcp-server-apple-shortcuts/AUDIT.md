# Security & Quality Audit — Apple Shortcuts MCP Server

- **Upstream**: `recursechat/mcp-server-apple-shortcuts` (`.`)
- **Pinned Commit**: `910a56d4965c1a39d4afb9890f21580f02f3f71d`
- **License**: `Apache-2.0`
- **Category**: `desktop-os-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`34,487` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 3`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`\n- **Pinned Commit**: `910a56d4965c1a39d4afb9890f21580f02f3f71d`\n- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `tsconfig.json`\n- **Preflight Findings**:\n  - 1 high (`npm-lifecycle-hook`): `package.json` defines `"prepare": "npm run build"`, which is a standard TypeScript build hook and benign.\n  - 3 medium (`shell-exec-call`): `src/index.ts:13,47,84` import and call `execSync` for `shortcuts list` and `shortcuts run`. While `list_shortcuts` uses a fixed command, `run_shortcut` (lines 79-84) builds `` `shortcuts run "${args.name}" -i "${args.input}"` `` via string interpolation and executes it through a shell.\n- **Security Review**: No hidden prompt injection, credential harvesting, or external network beacons. Genuine stdio MCP server (`mcp-server-apple-shortcuts@1.0.1`).\n- **Required Permissions / Env**: No API keys required; macOS only with Shortcuts CLI (`shortcuts`) and macOS automation permissions.\n- **Caveats**: Unsanitized `args.name` and `args.input` in `execSync` create a local shell-injection surface if untrusted/prompt-injected content drives `run_shortcut`; enable user confirmation before running shortcuts and only use with trusted inputs.
