# Security & Quality Audit — Create Formal Verification Skill

- **Upstream**: `backnotprop/pstack` (`skills/create-formal-verification-skill`)
- **Pinned Commit**: `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`5,814` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `4b327b30c6506be11d75cecd7a8dcad12f6e7185` (`backnotprop/pstack`, `skills/create-formal-verification-skill`)
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`
- **Preflight Disposition:** 0 findings (`critical: 0, high: 0, medium: 0, info: 0`). Manual review confirms clean instructional Markdown and `allow_implicit_invocation: false` policy, with no embedded scripts, secrets, or unpinned remote downloads.
- **Permissions / Env Vars:** None required by the skill itself; generated project-local verification skills invoke whichever local formal verification tool (e.g., TLA+, SMT verifier) the repo developers install.
- **Caveats:** References sibling `pstack` skills `/statechart` (for TLA+ visualization) and `/maintain-formal-verification-skill`, which are optional when used standalone.
