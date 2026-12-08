# Security & Quality Audit — Jantt MCP

- **Upstream**: `AhmadHassan-BTed/Jantt` (`packages/mcp`)
- **Pinned Commit**: `91b7857bd7fcbe3083a47a2026dbaea45927fec5`
- **Package Version**: `1.1.0` (`@jantt/mcp`)
- **License**: `MIT`
- **Category**: `project-scheduling-roadmaps`
- **Audit Date**: `2026-12-08`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned (`packages/mcp`): `6` (`49,145` bytes) — Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`
- Monorepo scan: `606` files — `critical: 0` (12 `high` hits are benign `.npmrc` filename references in docs/Dockerfile; 6 `medium` hits are `cli/` test spawns).

## AI Security & Quality Review

- **Inspected Files**:
  - `LICENSE` (MIT), `package.json`, `packages/mcp/package.json`, `packages/core/package.json`
  - `packages/mcp/README.md`, `packages/mcp/bin/jantt-mcp.js`, `packages/mcp/src/index.ts` (623 lines)
- **Security & Architecture Review**:
  - Implements a clean, self-contained newline-delimited JSON-RPC 2.0 MCP server over stdio (`node:readline`, `node:module`), supporting MCP protocol versions `2025-06-18`, `2025-03-26`, and `2024-11-05`.
  - Enforces a 20 MB input bound (`MAX_PLAN_CHARS`) and strict schema/date/cycle validation.
  - Zero filesystem reads/writes, zero network requests, zero `child_process` calls, and zero install lifecycle hooks (`dependencies`: `@jantt/core@^1.1.0` -> `fflate@^0.8.3`).
- **Caveats**:
  - Requires Node.js `^20.19.0 || >=22.12.0`. Tools operate purely in-memory on JSON strings passed by the client and return updated plans without writing files to disk.
