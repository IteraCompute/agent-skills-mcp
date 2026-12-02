# Security & Quality Audit — Hunt (Root-Cause Debugging)

- **Upstream**: `tw93/Waza` (`plugins/waza/skills/hunt`)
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

**Verdict:** PASS  
**Pinned Commit:** `b944ba7b815f0c6fec21049e42e7d16efb2da565` (`tw93/Waza`, MIT license)  

### Inspected Files
- `SKILL.md` (150 lines)
- `references/failure-patterns.md` (206 lines)
- Additional markdown references: `durable-context.md`, `ime-unicode.md`, `logging-techniques.md`, `rendering-debug.md` (6 markdown files total, 44,418 bytes; no scripts)

### Preflight & Security Disposition
- Preflight reported 0 critical/high/medium/info findings.
- Manual inspection confirmed disciplined debugging rules requiring root-cause proof before code edits, detached git worktree isolation for bisecting dirty trees, scope-blast sibling sweeps, and red-green regression tests. No hidden instructions, credential access, or external beacons.

### Permissions, Environment Variables & Caveats
- **Permissions / Env Vars:** None required (prompt/reference-only skill; relies on standard git/dev tools under explicit user authorization when fixing bugs).
