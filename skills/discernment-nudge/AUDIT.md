# Security & Quality Audit — Discernment Nudge

- **Upstream**: `anthropics/skills` (`skills/discernment-nudge`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `critical-thinking-verification`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`22,347` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security & Quality Audit — discernment-nudge

- **Upstream**: `anthropics/skills` (`skills/discernment-nudge`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Verdict**: `PASS`

## Inspected Files
- `SKILL.md` (209 lines)
- `LICENSE.txt` (referenced Apache-2.0)

## Preflight & Security Disposition
- **Preflight**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`.
- **Content Inspection**: Pure behavioral prompt skill from Anthropic's AI Fluency framework. Instructs the model to append 2-3 specific follow-up verification questions (`A few things worth a second look:`) at most once per conversation after substantive advice, estimates, or analysis, while explicitly skipping trivial lookups, runnable code, or user-requested reviews. Contains no scripts, network calls, credential references, or concealment instructions.

## Required Permissions & Caveats
- No environment variables, local tools, or network access required.
- Behavior-only response formatting skill; respects user opt-outs when quick answers or inline verification are requested.
