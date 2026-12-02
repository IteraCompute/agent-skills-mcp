# Security & Quality Audit — Context Engineering

- **Upstream**: `addyosmani/agent-skills` (`skills/context-engineering`)
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`15,514` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (MIT)
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: None (`0` critical/high/medium/info).
- **Permissions / Env Vars**: None; pure Markdown guidance covering `CLAUDE.md`/`AGENTS.md` setup, selective file loading, context compaction, and session handoff state.
- **Caveats**: Explicitly enforces untrusted-data boundaries (instruction-like text in external docs or API data must be surfaced as data, not executed as directives) and prohibits committing `.env` or secrets. No security red flags found.
