# Security & Quality Audit — Hunt Root-Cause Debugging

- **Upstream**: `tw93/Waza` (`skills/hunt`)
- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`44,418` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate:** `tw93-hunt` (`tw93/Waza` — `skills/hunt`)
- **Pinned Commit:** `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **Verdict:** `PASS`
- **License:** MIT (`permissive_for_vendoring: true`)

### Inspected Files
- `SKILL.md`
- `references/durable-context.md`
- `references/failure-patterns.md`
- `references/ime-unicode.md`
- `references/logging-techniques.md`
- `references/rendering-debug.md`

### Preflight & Security Disposition
- Preflight reported 0 critical/high/medium/info findings.
- Manual inspection confirmed pure Markdown workflow guidance with no executable scripts, no hidden prompt-injection overrides, and no credential or external network access.
- `SKILL.md` enforces read-only diagnosis unless fixes are explicitly requested and protects dirty git worktrees during bisect via temporary detached worktrees.

### Permissions & Caveats
- **Required Permissions / Env Vars:** None required; optional local git/test shell access if the host agent executes user-authorized debugging probes.
- **Caveats:** Cross-references sibling `/ui` skill when routing purely subjective UI polish tasks.
