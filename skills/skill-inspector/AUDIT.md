# Security & Quality Audit — Skill Inspector

- **Upstream**: `NVIDIA/SkillSpector` (`skills/skill-inspector`)
- **Pinned Commit**: `6fbea4d5f2500435ae0cd66ee9ca794d89afe927`
- **License**: `Apache-2.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`12,234` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Pinned Commit:** `6fbea4d5f2500435ae0cd66ee9ca794d89afe927`  
**Verdict:** `PASS`  
**Inspected Files:** `SKILL.md` (213 lines, 12,234 bytes; only file in staged directory).  
**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings.  
**Permissions & Env Vars:** None required by the skill itself; optionally invokes the user-installed `skillspector` CLI (`--no-llm --format json`) when present, with explicit guardrails against silently installing tools or enabling paid LLM providers (`SKILLSPECTOR_PROVIDER`).  
**Findings & Caveats:** Clean, well-scoped defensive workflow for auditing untrusted AI agent skills via deterministic static scans plus read-only semantic source review and pinned git/tarball verification. Explicitly forbids executing target skill scripts. No security or quality issues detected.
