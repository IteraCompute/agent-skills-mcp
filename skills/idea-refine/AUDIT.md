# Security & Quality Audit — Idea Refine

- **Upstream**: `addyosmani/agent-skills` (`skills/idea-refine`)
- **Pinned Commit**: `57d90c8b288b6d87787e6451f24af6e095ef4488`
- **License**: `MIT`
- **Category**: `architecture-planning`
- **Audit Date**: `2026-12-04`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`41,172` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `57d90c8b288b6d87787e6451f24af6e095ef4488`  
**Inspected Files:** `SKILL.md` (195 lines), `scripts/idea-refine.sh` (15 lines), `refinement-criteria.md` (113 lines), `frameworks.md` (99 lines), `examples.md` (238 lines), `LICENSE`.

### Security & Quality Assessment
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content Review:** Structured 3-phase ideation workflow (Understand & Expand via HMW + 5-8 variation lenses, Evaluate & Converge via User Value / Feasibility / Differentiation & hidden assumptions, Sharpen & Ship via an MVP one-pager with explicit "Not Doing" trade-offs). Supporting Markdown files (`frameworks.md`, `refinement-criteria.md`, `examples.md`) cover SCAMPER, HMW, First Principles, JTBD, Pre-mortem, and Analogous Inspiration.
- **Script Review:** `scripts/idea-refine.sh` only checks/creates the local `docs/ideas` directory and prints JSON status (`{"status": "ready", "directory": "docs/ideas"}`) with no network calls, env reads, or external dependencies.
- **Permissions / Env Vars:** None required; optionally writes `docs/ideas/[idea-name].md` only after explicit user confirmation.
