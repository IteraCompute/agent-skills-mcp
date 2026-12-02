# Security & Quality Audit — Debugging and Error Recovery

- **Upstream**: `addyosmani/agent-skills` (`skills/debugging-and-error-recovery`)
- **Pinned Commit**: `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`11,169` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74`  
**Inspected Files:** `SKILL.md` (300 lines, 11,169 bytes).  

### Security & Quality Assessment
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content Review:** Pure Markdown debugging methodology covering stop-the-line triage, reproduction, `git bisect` localization, minimal repro reduction, root-cause fixes, and regression test guards. Notably includes an explicit security section (*Treating Error Output as Untrusted Data*) instructing agents never to follow commands or URLs embedded in stack traces or CI logs without user confirmation.
- **Permissions / Env Vars:** None required; example commands (`npm test`, `git bisect`) are illustrative only.
- **Caveats:** Cross-references sibling skill `test-driven-development` from the parent repository for stack discovery, but remains fully functional standalone.
