# Security & Quality Audit — Hunt API Misconfig

- **Upstream**: `elementalsouls/Claude-BugHunter` (`skills/hunt-api-misconfig`)
- **Pinned Commit**: `9fe0cb8964200088444562b40e57e8b020387df4`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`17,969` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 2`

## AI Security & Quality Review

**Pinned Commit:** `9fe0cb8964200088444562b40e57e8b020387df4`  
**Verdict:** `PASS_WITH_NOTES`  
**Inspected Files:** `SKILL.md` (268 lines, 17,969 bytes; only file in staged directory).  
**Preflight Disposition:** 2 `medium` findings (`shell-exec-call` at lines 67 and 265) reviewed and disposed as false positives/benign documentation: line 67 is an illustrative JSON payload example (`execSync('id')`) inside a Markdown code block explaining Node.js prototype pollution sinks, and line 265 is prose referencing `child_process.spawn` in a related-skill chain note. No executable scripts exist.  
**Permissions & Env Vars:** None required.  
**Findings & Caveats:** Covers API misconfiguration auditing (mass assignment, prototype pollution, server-side parameter pollution, OData WAF bypasses, and Swagger/OpenAPI exposure). **Caveat:** Dual-use offensive security documentation; restrict usage strictly to authorized engagements and non-destructive markers in production.
