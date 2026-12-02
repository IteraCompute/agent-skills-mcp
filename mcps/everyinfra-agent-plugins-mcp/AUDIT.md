# Security & Quality Audit — EveryInfra MCP Server

- **Upstream**: `everyinfra/everyinfra-agent-plugins` (`.`)
- **Pinned Commit**: `22dfbb4d9719fad3496e2861d0fb74f1e011db2f`
- **License**: `Apache-2.0`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `229` (`8,287,033` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `22dfbb4d9719fad3496e2861d0fb74f1e011db2f`
- **Inspected Files**: `server.json`, `README.md`, `llms-install.md`, `plugins/everyinfra/plugin.json`, `plugins/everyinfra/mcp.json`, `plugins/everyinfra/.mcp.json`, `plugins/everyinfra/skills/everyinfra/SKILL.md`, `plugins/everyinfra/skills/everydata/SKILL.md`, `plugins/everyinfra/skills/everysolve/SKILL.md`, `examples/proxy-plus-data-api/measure_page_weight.mjs`
- **Preflight Findings Disposition**:
  - `medium` (`shell-exec-call`) at `examples/proxy-plus-data-api/measure_page_weight.mjs:5`: Standalone DevTools utility script that spawns local Chrome to measure page byte weight; not part of the MCP server or plugin runtime.
- **MCP Verification**: Genuine remote Streamable HTTP MCP server (`io.github.xiaoxihexiaoyu/everyinfra` v1.1.2 in `server.json`) hosted at `https://api.everyinfra.com/mcp` (and `https://api-cn.everyinfra.com/mcp` for mainland China), bundled with 11 host-compatible skills.
- **Permissions / Env Vars / Caveats**: Tool discovery works without auth, while data scraping, web search, AI chat, and CAPTCHA solving require an `EVERYINFRA_API_KEY` (`Authorization: Bearer ...`) and incur usage-based charges. Because the MCP server runs remotely on EveryInfra's proprietary infrastructure, the backend server source code is not included in this repository.
