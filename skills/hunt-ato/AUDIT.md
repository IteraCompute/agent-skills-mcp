# Security & Quality Audit — Hunt ATO

- **Upstream**: `elementalsouls/Claude-BugHunter` (`skills/hunt-ato`)
- **Pinned Commit**: `9fe0cb8964200088444562b40e57e8b020387df4`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`13,581` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Pinned Commit:** `9fe0cb8964200088444562b40e57e8b020387df4`  
**Verdict:** `PASS_WITH_NOTES`  
**Inspected Files:** `SKILL.md` (140 lines, 13,581 bytes; only file in staged directory).  
**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings.  
**Permissions & Env Vars:** None required. Illustrative commands reference standard tools (`curl`, `ffuf`, `hashcat`, `dig`, `python3` PyJWT) against placeholder domains.  
**Findings & Caveats:** Documents 11 account takeover (ATO) vulnerability paths and validation gates (password-reset host poisoning, Referer token leaks, predictable OTPs, email change without re-auth, JWT flaws, step-up bypasses, and OAuth `redirect_uri` subdomain takeover). Emphasizes testing only with controlled attacker/victim test accounts. **Caveat:** Dual-use offensive security methodology; must only be used on authorized targets.
