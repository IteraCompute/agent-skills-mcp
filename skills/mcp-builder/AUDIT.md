# Security & Quality Audit — MCP Server Builder

- **Upstream**: `anthropics/skills` (`skills/mcp-builder`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `11` (`163,446` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/mcp-builder`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `reference/mcp_best_practices.md`, `reference/evaluation.md`, `reference/node_mcp_server.md`, `reference/node_mcp_server_v2.md`, `reference/python_mcp_server.md`, `scripts/connections.py`, `scripts/evaluation.py`, `scripts/requirements.txt` (11 files total; Apache-2.0).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: `scripts/evaluation.py` invokes the Anthropic API (`ANTHROPIC_API_KEY` via `anthropic` SDK) and connects to user-specified `stdio`/`sse`/`http` MCP targets for QA evaluation; `SKILL.md` references official MCP SDK docs (`modelcontextprotocol.io`, `raw.githubusercontent.com/modelcontextprotocol/*`).
- **Caveats**: Skill (not an MCP server itself). Evaluation harness only runs explicitly when invoked by the user against a target MCP server and XML evaluation file.
