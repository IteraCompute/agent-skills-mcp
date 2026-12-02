# Security & Quality Audit — Doubt-Driven Development

- **Upstream**: `addyosmani/agent-skills` (`skills/doubt-driven-development`)
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`
- **License**: `MIT`
- **Category**: `critical-thinking-verification`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`34,956` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`  
**Inspected Files:** `SKILL.md` (245 lines), `references/shared/orchestration-patterns.md` (370 lines).  

### Security & Quality Assessment
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content Review:** Defines a bounded 5-step adversarial review loop (`CLAIM -> EXTRACT -> DOUBT -> RECONCILE -> STOP`) and a reference catalog of subagent/Agent Teams orchestration patterns. Security posture is strong: explicitly forbids invoking external CLIs (`gemini`, `codex`) without user authorization, mandates read-only sandbox flags and stdin piping instead of shell interpolation to neutralize prompt injection in reviewed artifacts.
- **Permissions / Env Vars:** None required by default. Optional cross-model escalation invokes local `gemini` or `codex` CLIs only after binary verification and explicit user consent.
- **Caveats:** References parent-repo `agents/` personas (`code-reviewer`, `security-auditor`, `test-engineer`) and sibling skills, falling back cleanly to generic subagents when absent.
